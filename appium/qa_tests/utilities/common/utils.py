import ast
import os
import platform
import random
import re
import string
import time
from datetime import datetime
from typing import Any
from urllib.parse import urlparse

import allure
import requests
import tldextract
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from data.adv_data import ETERNAL_ADV_BANNER_PARAM
from data.infra_const import UA_POSTFIX
from data.langs_domains import (
    ALTERNATE_MAIN_DOMAIN,
    ALTERNATE_DOMAINS,
    ALTERNATE_DOMAINS_PLAYHOP,
    MAIN_DOMAIN_LANG_PAIRS,
    LANG_RU,
    KUBR_DOMAINS,
)
from data.services_config_data import ServiceNames, NON_ENG_INT_SERVICES
from data.urls_data import (
    COMMON_IMAGE_URL,
    YANGO_IMAGE_URL,
)
from locators.external_elements_locators import UtilityLocators
from locators.game_page_locators import GamePageMobileDisablingAdsLocators
from locators.international_common_locators import InternationalCommonPageLocators
from locators.left_menu_page_locators import LeftMenuPageLocators
from locators.main_page_locators import MainPageLocators
from pages.base_pages import BasePage
from utilities.common.url_builder import ServiceURLBuilder
from utilities.infra.webdrivers import safe_add_allure_data_text


@allure.step('Принятие GDPR и проверка закрытия')
def accept_google_gdpr(page: BasePage):
    """
    Принимаем GDPR плашку
    """
    page.click_retry(InternationalCommonPageLocators.GOOGLE_GDPR_CONSENT_BUTTON)
    page.element_invisible(InternationalCommonPageLocators.GOOGLE_GDPR_CONSENT_BUTTON, 15)


@allure.step('Установка user-agent')
def set_user_agent(config, driver, user_agent):
    if config.LOCAL:
        driver.execute_cdp_cmd('Network.setUserAgentOverride', user_agent)
    else:
        driver.send('Network.setUserAgentOverride', user_agent)
    driver.add_autotests_user_agent_postfix(UA_POSTFIX)


def get_random_string_with_digits(length):
    result = random.choices(string.digits, k=length)
    return ''.join(result)


def get_random_string_with_letters(length):
    result = random.choices(string.ascii_lowercase + string.ascii_uppercase, k=length)
    return ''.join(result)


def get_random_string_with_letters_digits(length):
    result = random.choices(string.ascii_lowercase + string.ascii_uppercase + string.digits, k=length)
    return ''.join(result)


@allure.step('Генерация случайного game_id')
def get_random_game_id(game_id_type, length):
    if game_id_type == 'digits':
        return get_random_string_with_digits(length=length)
    elif game_id_type == 'letters':
        return get_random_string_with_letters(length=length)
    elif game_id_type == 'mixed':
        return get_random_string_with_letters_digits(length=length)


@allure.step('Получение списка всех элементов шапки страницы')
def get_navbar_elements(driver, header_locator):
    """
    Возвращаем все найденные имена классов у элементов хедера, кроме дочерних SVG элементов
    """
    header_elements = driver.find_elements(*header_locator)
    all_header_elements = [item for element in header_elements for item in element.find_elements(By.XPATH, ".//*")]
    svg_header_child_elements = [
        item for element in header_elements for item in element.find_elements(By.XPATH, './/*[name()="svg"]//*')
    ]
    header_class_names = [
        element.get_attribute("class") for element in all_header_elements if element not in svg_header_child_elements
    ]
    return [x for x in header_class_names if x is not None]


def get_restrictions_404_url_for_locale(config, lang):
    """Метод выбирает урл в зависимости от того, в какой локали проверяемся и на каком портале.
    Для Playhop - логика будет работать только под VPN или на AWS сервере"""
    if lang == 'ru':
        url = config.URL_404_BY_RESTRICTIONS_RU
    else:
        url = config.URL_404_BY_RESTRICTIONS_COM
    return url


def upload_file(element, path):
    """Загрузка файла с построением абсолютного пути"""
    element.send_keys(os.path.abspath(path))


def clear_textarea(page, element):
    """Очищает текст внутри веб-элемента страницы"""
    page.click_through(element)
    for _ in range(len(element.text)):
        element.send_keys(Keys.BACKSPACE)
        element.send_keys(Keys.DELETE)


def get_yandex_internal_certificate_path():
    """Возвращает SSL сертификат YandexInternalRootCA для вызовов API"""
    dirname = os.path.dirname(os.path.realpath(__file__))
    cert_file = os.path.abspath(os.path.join(dirname, '../../data/ca_certs/YandexInternalRootCA.pem'))

    assert os.path.isfile(cert_file), 'Не нашли файл YandexInternalRootCA.pem'
    return cert_file


@allure.step('Проверка background-image url у иконок валюты')
def check_currency_icons(driver):
    """Проверка background-image url у иконок янов и хопов"""
    page = BasePage(driver)

    if driver.games_service == ServiceNames.YANGO:
        expected_background_image_url = YANGO_IMAGE_URL.format(driver.service_config.currency)
    else:
        expected_background_image_url = COMMON_IMAGE_URL.format(driver.service_config.currency)

    currency_icons = page.get_present_elements(
        GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_YAN_ICON_MOBILE
    )
    with allure.step(f'Проверка {len(currency_icons)} background-image url на корректность'):
        for currency_icon in currency_icons:
            background_image_url = re.split('"', currency_icon.value_of_css_property('background-image'))[1]
            assert (
                expected_background_image_url in background_image_url
            ), f'Фактический {background_image_url} не совпал с ожидаемым {expected_background_image_url}'


def locator_compound_builder(locator: tuple, data_to_add) -> tuple:
    """
    :params locator: Локатор, к которому мы будем присоединять другие локаторы
    :params data_to_add: Локатор(ы), который будем присоединять к базовому
    :return: Возвращаем (как результат) локатор
    Пример из test_adv_game.py::test_fullscreen_adv_is_presented
    К локатору MODAL_ADV = (By.CSS_SELECTOR, ".play-modal") добавили несколько локаторов (MODAL_ADV_IS_VISIBLE,
    MODAL_ADV_IS_BLURED, MODAL_ADV_FULLSCREEN), таким образом сохранили гибкость. Если заменим MODAL_ADV_FULLSCREEN на
    другой локатор рекламы, то будем ожидать другой тип рекламы, при этом те же параметры (реклама отображается и фон
    заблюрен)
    """
    resulted_path = locator[1]
    for one_locator in data_to_add:
        if locator[0] == one_locator[0]:
            resulted_path += one_locator[1]
        else:
            raise ValueError(
                f'Locators have different types of selectors: base locator {locator[0]} and '
                f'locator_to_add {one_locator[0]}'
            )
    return locator[0], resulted_path


def insert_data_into_locator(locator: tuple, data_to_add) -> tuple:
    """
    :params locator: Локатор, в который мы будем добавлять данные
    :params data_to_add: Данные для добавления, например, число
    :return: Возвращаем (как результат) локатор
    Пример из test_adv_catalogue.py::test_adv_is_presented_in_catalogue_pages:
    games_section_locator = locator_compound_builder(
                CataloguePageLocators.FEED_GROUP_NUMBERED, block_number
            )
    в локатор //div[@class="adaptive-width"][{}] вставляется число и получаем готовый локатор
    """
    resulted_path = locator[1]
    resulted_path = resulted_path.format(data_to_add)
    return locator[0], resulted_path


@allure.step('Получаем канонические аттрибуты')
def get_expected_canonical_attributes(config, lang, custom_tld) -> dict:
    """
    Метод возвращает список ожидаемых канонических аттрибутов
    """
    match (lang, custom_tld):
        case ('ru', None):
            url = ServiceURLBuilder(config).remove_all_query_params().build()
        case ('ru', 'en'):
            url = ServiceURLBuilder(config, url=config.MAIN_URL_COM).remove_all_query_params().build()
        case ('en', None):
            url = ServiceURLBuilder(config, url=config.MAIN_URL_COM).remove_all_query_params().build()
        case ('en', 'uz'):
            url = ServiceURLBuilder(config).set_tld(custom_tld).remove_all_query_params().build()
        case ('en', 'tk'):
            url = (
                ServiceURLBuilder(config, url=config.MAIN_URL_COM)
                .set_lang_directory(custom_tld)
                .remove_all_query_params()
                .build()
            )
        case _:
            raise ValueError(f'Неизвестные значения lang {lang} и custom_tld {custom_tld}')
    return {
        'data-rh': 'true',
        'href': url,
        'rel': 'canonical',
    }


@allure.step('Получаем канонические урлы для языковых директорий Яндекс Игр')
def get_expected_url_lang_pairs(config, lang, custom_tld) -> dict[str, str]:
    """
    Метод возвращает список пар канонических урлов и соответствующих им языков для языковых директорий
    """
    expected_alternate_urls = {}
    raw_main_url = ServiceURLBuilder(config).remove_all_query_params().build()
    raw_main_com_url = ServiceURLBuilder(config, url=config.MAIN_URL_COM).remove_all_query_params().build()
    for domain in ALTERNATE_DOMAINS:
        if domain not in ALTERNATE_MAIN_DOMAIN:
            # Если домен - это поддомен, то прибавляем его пример: yandex.com/games/af/
            expected_lang = domain
            expected_canonical_url = ServiceURLBuilder(config, url=raw_main_com_url).set_lang_directory(domain).build()
        else:
            # Если домен - это домен верхнего уровня, то сохраняем ссылку используя его, пример: yandex.by/games/
            expected_lang = MAIN_DOMAIN_LANG_PAIRS[domain]
            expected_canonical_url = ServiceURLBuilder(config).remove_all_query_params().set_tld(domain).build()
        expected_alternate_urls[expected_lang] = expected_canonical_url

    if (lang, custom_tld) == ('ru', None):
        xdefault_url = raw_main_url
    elif custom_tld in MAIN_DOMAIN_LANG_PAIRS:
        xdefault_url = ServiceURLBuilder(config, url=raw_main_url).set_tld(custom_tld).build()
    else:
        xdefault_url = raw_main_com_url
    expected_alternate_urls['x-default'] = xdefault_url
    return expected_alternate_urls


@allure.step('Получаем канонические аттрибуты для INT_SERVICES')
def get_expected_canonical_attributes_for_int_services(config) -> dict:
    """
    Метод возвращает список ожидаемых канонических аттрибутов
    """
    return {
        'data-rh': 'true',
        'href': ServiceURLBuilder(config).remove_all_query_params().build(),
        'rel': 'canonical',
    }


@allure.step('Получаем канонические урлы для языковых директорий')
def get_expected_url_lang_pairs_int_services(driver, config) -> dict[str, str]:
    """
    Метод возвращает список пар канонических урлов и соответствующих им языков для языковых директорий
    """

    expected_alternate_urls = {}
    default_int_tld = driver.service_config.main_international_tld
    raw_main_com_url = ServiceURLBuilder(config, url=config.MAIN_URL_COM).remove_all_query_params().build()

    default_int_lang = driver.service_config.default_int_lang
    if driver.games_service in NON_ENG_INT_SERVICES:
        # для не-англоязычных сервисов (de и es) поддерживаем только эти языки
        alternate_domains_list = [default_int_lang]
    else:
        alternate_domains_list = ALTERNATE_DOMAINS_PLAYHOP
    for domain in alternate_domains_list:
        if domain == 'com' and (default_int_tld != 'com' or default_int_lang != 'en'):
            # Для порталов с не-COM доменом или не-английским языком - используем домен 'en'
            domain = MAIN_DOMAIN_LANG_PAIRS[domain]
        # Если домен верхнего уровня дефолтный для портала, то просто записываем главный урл
        expected_canonical_url = (
            raw_main_com_url
            if domain in (default_int_tld, default_int_lang)
            else ServiceURLBuilder(config, url=raw_main_com_url).set_lang_directory(domain).build()
        )
        expected_lang = default_int_lang if domain == default_int_tld else domain
        expected_alternate_urls[expected_lang] = expected_canonical_url
    xdefault_url = ServiceURLBuilder(config, url=raw_main_com_url).set_tld(default_int_tld).build()
    expected_alternate_urls['x-default'] = xdefault_url
    return expected_alternate_urls


def modify_locator_lang(locator, lang):
    if lang == 'en' or '/games/' not in locator[1]:
        return locator
    else:
        by, loc = locator
        if locator[0] == 'xpath' and 'category' in locator[1]:
            lang_locator = (by, loc.replace("@href, '", f"@href, '{lang}"))
        elif 'user' in locator[1]:
            lang_locator = (by, loc.replace('/games/', f'/games/{lang}/'))
        else:
            lang_locator = (by, loc.replace('/games/', f'/games/{lang}'))
        return lang_locator


def get_elem_for_pages(name):
    places = {
        'category': LeftMenuPageLocators.CATEGORIES_LIST,
        'arcade': LeftMenuPageLocators.ARCADE,
        'editors_choice': LeftMenuPageLocators.EDITORS_CHOICE,
        'tag': LeftMenuPageLocators.TAG,
        'header_logo': MainPageLocators.HEADER_LOGO,
        'all_games': MainPageLocators.TO_ALL_GAMES,
    }
    return places.get(name, None)


def clear_input(obj, default_pause=0):
    # пауза между удалением символов может понадобиться для currency тестов (избегание rate limiter error)
    obj.click()
    time.sleep(default_pause)
    for _ in range(len(obj.get_attribute('value'))):  # .clear() is not working here anymore
        obj.send_keys(Keys.BACKSPACE)
        obj.send_keys(Keys.DELETE)
        time.sleep(default_pause)


@allure.step('Проверка редиректа с локали {custom_tld} на ожидаемый домен')
def check_redirect_from_different_domains(driver, page, custom_tld):
    expected_domain = {'ru': '.ru', 'fr': '.com'}
    expected_lang = {'ru': MainPageLocators.HTML_LANG_RU, 'fr': MainPageLocators.HTML_LANG_EN}
    expected_redirect = {'ru': f'/{custom_tld}/', 'fr': f'{custom_tld}'}
    with allure.step(f'Проверяем редирект на {expected_domain[custom_tld]} домен'):
        assert (
            f'{expected_redirect[custom_tld]}' not in driver.current_url
        ), f'Не сработал редирект на {expected_domain[custom_tld]} домен, остался урл {driver.current_url}'
        assert (
            expected_domain[custom_tld] in driver.current_url
        ), f'Не сработал редирект на {expected_domain[custom_tld]} домен, остался урл {driver.current_url}'
        with allure.step(f'Проверка, что страница открылась на {custom_tld} языке'):
            page.get_visible_element(expected_lang[custom_tld])


@allure.step('API: проверка редиректа с ожидаемым статус-кодом {expected_status_code}')
def check_redirect(url, expected_status_code=301, verify=True):
    """Данный метод предназначен для проверки кода редиректа. По дефолту параметр
    verify указан в True. Этот параметр прокидывается в запросы requests (он проверяет валидность
    сертификата сервера, по урлу которого он идет). Значение этого параметра будет определяться методом
    defin_verify, который описан ниже"""

    headers = {'User-Agent': UA_POSTFIX}
    try:
        response = requests.get(url, allow_redirects=False, verify=verify, headers=headers)
        assert response.status_code == expected_status_code, error_with_attach(
            f'Ожидался код {expected_status_code}, но получен {response.status_code}.', response.content
        )
    except (
        requests.exceptions.Timeout,
        requests.exceptions.TooManyRedirects,
        requests.exceptions.RequestException,
    ) as exception:
        allure.attach(str(exception), 'Получили исключение', allure.attachment_type.TEXT)
        raise AssertionError(f'Запрос упал с ошибкой: {exception}')
    return response


def define_verify(config):
    """Данный метод определяет значение параметра verify в запросах requests.
    Если запрос идет не на продакшен или указан custom_url, то он примет значение False.
    Во все остальных случаях - True"""

    return False if config.custom_url or config.ENV != 'production' else True


def error_with_attach(error_msg: str, *data: Any) -> str:
    """
    Хак для добавления в отчет необходимого числа аттачей (от 1 до бесконечности) в случае падения ассерта.
    Метод используется в инструкции assert в качестве сообщения об ошибке.

    Примеры использования:
        ``assert False, error_with_attach('Сообщение для AssertionError', list_of_logs)``

        ``assert False, error_with_attach('Сообщение для AssertionError', 'text_value1', 'text_value2', ['list'])``

    :param error_msg: Сообщение об ошибке, которое будет выведено в AssertionError
    :param data: Аргументы, которые будут прикреплены в отчет Allure для данного шага. Должны быть конвертируемы в str
    :return: Возвращает переданный в метод error_msg (см. примеры использования)
    """
    for idx, atch in enumerate(data):
        atch = atch if isinstance(atch, str) else str(atch)
        safe_add_allure_data_text(data=atch, header=f'assert_data_{idx}')
    return error_msg


def paste_data_using_hotkeys(config, input_element):
    """
    Метод нужен для того, чтобы корректно вставлялись данные из буфера с использованием хоткеев (в зависимости
    от операционной системы)
    """
    os_name = platform.system()
    if config.LOCAL and os_name == 'Darwin':
        input_element.send_keys(Keys.COMMAND + 'V')
    else:
        input_element.send_keys(Keys.CONTROL + 'V')


def wait_for_rest_of_time(full_time, start_time):
    """
    Метод для ожидания остатка времени
    """
    diff = datetime.now().timestamp() - start_time
    if diff < full_time:
        time.sleep(diff)


def hide_yndx_bug_icon(page: BasePage):
    """
    Метод для скрытия жучка и улитки
    """
    page.hide_element_from_page(UtilityLocators.YNDX_BUG_ICON)
    page.hide_element_from_page(UtilityLocators.YNDX_ULITOCHKA_ICON)


def measure_distance(coord: tuple, expected_coord: tuple) -> int:
    """
    Метод, который позволяет вычислить расстояние между двумя точками с помощью формулы.

    Аргументы на вход:
    coord -- фактически полученные координаты элемента (точка 1)
    expected_coord -- ожидаемые координаты элемента (точка 2)

    Возвращает: расстояние (число пикселей) между двумя точками coord и expected_coord.

    """
    return ((coord[0] - expected_coord[0]) ** 2 + (coord[1] - expected_coord[1]) ** 2) ** 0.5


def get_rsya_adv_mocks_dict() -> dict:
    """
    Метод возвращает содержимое переменной окружения $RSYA_ADV_MOCKS для динамического управления типом моков в тестах
    метрик: или "вечный баннер", или обычные моки разработки.
    В CI прогонах значение RSYA_ADV_MOCKS задается через ключ секрета 'rsya_adv_mocks'.
    Метод возвращает словарь (dict) и должен использоваться в params= аргументе создания ссылок config.start_url()
    """
    mock_params = os.environ.get('RSYA_ADV_MOCKS', ETERNAL_ADV_BANNER_PARAM)
    if not isinstance(mock_params, dict):
        mock_params = ast.literal_eval(mock_params)
    return mock_params


def get_domain(url):
    """Метод просто выдергивает домен из всей строки урла и возвращает его. Метод может быть полезен, когда
    нужно сравнивать домен первого уровня с какой-нибудь строкой в других данных.
    Примеры:
    для yandex.ru/games распоковка урла будет (subdomain='', domain='yandex', suffix='ru')
    для yandex.com.tr/games - (subdomain='', domain='yandex', suffix='com.tr')
    для crowdtest.games.yandex.ru/games - (subdomain='сrowdtest.games', domain='yandex', suffix='ru')
    для pull-xxx.crowdtest.games.yandex.ru/games - (subdomain='pull-xxx.crowdtest.games', domain='yandex', suffix='ru')
    """

    extracted_url = tldextract.extract(url)
    return f'{extracted_url.domain}.{extracted_url.suffix}'


def get_page_type_to_open_com_url(config, page_type):
    """Простой метод для удобства параметризации тестов, в которых требуется открытие и каталога, и игры. Реализация
    подразумевает, что открываться будут НЕ ru домены. В будущем, по необходимости, можно сделать универсальным"""

    url = (
        config.start_url(url=config.MAIN_URL_COM)
        if page_type == 'catalogue'
        else config.start_url(url=config.GAME_URL_MINING_EMPIRE_COM)
    )

    return url


def get_expected_lang(driver):
    """
    Метод возвращает только ru язык для Яндекса и дефолтные языки для остальных доменов
    """
    return driver.service_config.default_int_lang if driver.is_int_service else LANG_RU


def set_lang_param(url, lang):
    """
    Принудительно устанавливает или заменяет параметр lang в URL.
    Используется для тестов на манифест, так как неверная ссылка отдаётся из get_manifest_url
    на "en" для yabro. Вместо параметра "?lang=en" мы получаем в ссылке на манифест "?lang=ru".
    Этот метод устраняет проблему. Подробнее про "get":
    https://stackoverflow.com/questions/1116019/when-submitting-a-get-form-the-query-string-is-removed-from-the-action-url
    """

    if 'lang=' in url:
        return re.sub(r'lang=[^&]*', f'lang={lang}', url)
    else:
        separator = '&' if '?' in url else '?'
        return f"{url}{separator}lang={lang}"


def is_kubr_domain(driver):
    return not driver.is_int_service and tldextract.extract(driver.current_url).suffix in KUBR_DOMAINS


# TODO: временный метод для среднего слоя на международке (20 доменов + yandex.com)
def is_middle_layer(driver):
    return ('new_game_navigation' in driver.current_url or not is_kubr_domain(driver)) and not driver.is_mobile


# TODO: временный метод для среднего слоя на международке (20 доменов + yandex.com)
def select_locator_middle_layer(
    driver,
    middle_layer_locator: tuple[str, str],
    usual_locator: tuple[str, str],
) -> tuple[str, str]:
    locator = middle_layer_locator if is_middle_layer(driver) else usual_locator
    return locator


@allure.step('Вытаскиваем название категории из урла')
def get_category_name_from_url(url_to_category):
    '''Здесь происходит парсинг урла и вытаскивание имени категории из урла из path. Например,
    после парсинга yandex.ru/games/categorie/match3 в path будет лежать строка '/games/categorie/match3'.
    В этой строке мы разбиваем её по '/' и берем по индексу последний элемент (то есть, в нашем случае это будет match3)
    '''
    return urlparse(url_to_category).path.split('/')[-1]


def get_platform_type_by_testname(driver):
    if 'mobile_tablet' in driver.test_name:
        platform_type = 'tablet'
    elif 'mobile' in driver.test_name:
        platform_type = 'mobile'
    else:
        platform_type = 'desktop'
    return platform_type


@allure.step('Убираем # из hash-значения')
def remove_symbol_from_hash_value(hash_value):
    return hash_value[1:]
