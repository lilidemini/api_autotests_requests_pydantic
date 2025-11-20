import json
from urllib.parse import urlparse, urlunparse

import allure
import httpx
import pytest
from selenium.webdriver.remote.webelement import WebElement

from locators.external_elements_locators import BreadcrumbsElementLocators
from data.langs_domains import MAIN_DOMAIN_LANG_PAIRS, KUBR_LANG
from data.user_agents.bots import BOTS_USER_AGENT
from pages.base_pages import BasePage
from utilities.common.utils import error_with_attach


@allure.step('Запрос и получение статус-кода для url {url}')
def get_status_code_for_url_with_dot(url):
    """Данный метод написан для одного единственного кейса в этом модуле - test_redirect_with_dot_after_tld.
    Реализация через httpx на момент написания кода - единственная альтернатива requests и urllib, так как эти либы
    перед дерганием урла нормализуют его (убирают лишние символы и другие невалидности)"""

    response = httpx.get(url, verify=False)
    status_code = response.status_code
    return status_code


@allure.step('Добавление точки после домена верхнего уровня (TLD)')
def add_dot_after_domain(url):
    """Этот метод написан для одного конкретного теста и будет нужен только в этом модуле. Он парсит урл
    (urlparse разбивает урл на компоненты), добавляет к домену точку, затем собирает урл по частям (urlunparse собирает
    компоненты урла в уже цельный урл). В urlunparse требуется передать кортеж components, который состоит из 7 частей,
    и все они, как следствие, обязательны для указания (но в нашем случае большинство из них будут пустыми)"""

    parsed_url = urlparse(url)
    domain_with_dot = parsed_url.netloc + '.'
    return urlunparse(
        (parsed_url.scheme, domain_with_dot, parsed_url.path, parsed_url.params, parsed_url.query, parsed_url.fragment)
    )


@allure.step('Проверка наличия непустого alt у img элементов карточек игр')
def check_images_for_empty_alt(images: list[WebElement]):
    errors = []
    for img in images:
        if not img.get_attribute('alt'):
            errors.append(img.get_attribute('outerHTML'))
    assert not errors, error_with_attach('Атрибут alt у картинок игр не должен быть пустой', errors)


@allure.step('Проверка параметра страницы пагинации в canonical URL')
def check_canonical_url_pagination(is_page_expected: bool, page_num: int | str, canonical: str) -> None:
    is_page_expected = is_page_expected and page_num and int(page_num) > 1
    if is_page_expected:
        assert canonical.endswith(
            f'page={page_num}'
        ), f'canonical url должен содержать параметр страницы пагинации {page_num} для googlebot: "{canonical}"'
    else:
        assert not canonical.endswith(
            f'page={page_num}'
        ), f'canonical url не должен содержать параметр страницы пагинации для yandexbot: "{canonical}"'
        assert (
            f'page={page_num}' not in canonical
        ), f'canonical url не должен содержать параметр страницы пагинации для yandexbot: "{canonical}"'


def collect_title_alt_pairs(
    cards: list, title_locator: tuple, img_locator: tuple, page: BasePage
) -> list[tuple[str, str]]:
    pairs = []
    for card in cards:
        title_element = page.get_present_element(title_locator, parent_element=card)
        title = title_element.get_attribute('title')
        if not title:
            title = title_element.get_attribute('textContent')
        img_alt = page.get_present_element(img_locator, parent_element=card).get_attribute('alt')
        pairs.append((title, img_alt))
    return pairs


def form_expected_url_to_redirect(config, lang: str) -> str:
    """
    Метод для замены домена. Для доменов be, kk, uz результат будет следующий:
    [be] 'https://games.yandex.com/games/' -> 'https://games.yandex.by/games/'
    [kk] 'https://games.yandex.com/games/' -> 'https://games.yandex.kz/games/'
    [uz] 'https://games.yandex.com/games/' -> 'https://games.yandex.uz/games/'
    Для получения домена ищем по значению в словаре MAIN_DOMAIN_LANG_PAIRS нужный ключ
    """
    domain = ''
    for key, value in MAIN_DOMAIN_LANG_PAIRS.items():
        if value == lang:
            domain = key
            break
    return config.start_url(url=config.MAIN_URL_COM, custom_tld=domain, straight=True)


def skip_yandexbot_for_not_kubr_lang(
    current_language, current_bot, reason='YANDEXBOT используем только для языков ru, kk, uk, be'
):
    """
    Метод скипает проверки на YANDEXBOT для всех НЕ КУБР-языков
    """
    supported_languages = KUBR_LANG
    if current_bot == BOTS_USER_AGENT['YANDEXBOT'] and current_language not in supported_languages:
        pytest.skip(reason=reason)


@allure.step('Проверяем значение атрибута loading')
def check_for_loading_app_page(page, expected_loading_attr, locator_img):
    img_element = page.get_present_element(locator_img, 10)
    loading_attr = img_element.get_attribute('loading')
    with allure.step(f'Проверяем, что атрибут loading={expected_loading_attr}'):
        assert (
            loading_attr == expected_loading_attr
        ), f'Значение атрибута loading должно быть {expected_loading_attr}, а не "{loading_attr}"'


@allure.step('Вытягиваем url из SiteNavigationElements')
def get_site_navigation_elements_urls(driver):
    json_data = get_seo_script_json(driver)
    url_list = []
    for item in json_data:
        if 'hasPart' in item:
            for element in item['hasPart']:
                if element.get('@type') == 'SiteNavigationElement':
                    url_list.append(element['url'])
    return url_list


@allure.step('Получаем содержимое seo скрипта в формате json')
def get_seo_script_json(driver):
    base_page = BasePage(driver)
    script_element = base_page.get_present_element(BreadcrumbsElementLocators.SEO_SCRIPT_ELEMENT)
    script_content = script_element.get_attribute('innerHTML')
    return json.loads(script_content)
