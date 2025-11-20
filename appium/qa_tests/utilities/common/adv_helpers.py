import json

import allure
import re

from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait

from data.services_config_data import ServiceNames
from data.adv_data import BLOCK_CHANGER_FLAGS, ADV_UNIVERSAL_BLOCKS, InternationalAdvTypes
from utilities.common.utils import error_with_attach
from utilities.metrika.request_and_metrika import (
    get_only_specific_events_from_metrika_logs,
    get_requests_by_post_data,
    get_metrika_values_from_post_data_log,
)


@allure.step('Проверка открытия сайта рекламодателя')
def assert_adv_is_opened(driver, config, page):
    time_to_wait_page_loaded = 15
    # реклама может открыться в той же вкладке, но может и в новой, это зависит от настройки блока рекламы
    page.switch_to_window(-1)
    # устанавливаем максимальное время ожидания загрузки страницы на 15 секунд
    driver.set_page_load_timeout(time_to_wait_page_loaded)
    try:
        # проверяем в первые 15 секунд, что перешли на сайт рекламодателя
        page.wait_url_does_not_include(config.MAIN_URL, timeout=time_to_wait_page_loaded)
    except TimeoutException:
        # если сайт не успел загрузиться, то дополнительно проверяем страницу после остановки рендеринга
        page.wait_url_does_not_include(config.MAIN_URL)
        page.wait_url_does_not_include('about:blank', timeout=1)


@allure.step('Проверка наличия блока {expected_adv_block_id} в логах рекламы')
def check_adv_logs_have_expected_adv_block_id(driver, expected_log_type, expected_adv_block_id):
    """
    Метод для проверки того, что логи определенного рекламного типа (фильтруются по expected_log_type)
    содержат определенную строку (expected_adv_block_id) в поле adv_block_id.
    Проверка является нерегистрочувствительной.
    Метод ничего не возвращает, assert упадет в случае несовлюблюдения условий

    Аргументы:
    driver -- инстанс вебдрайвера
    expected_log_type -- строка для фильтрации логов метрики
    expected_adv_block_id -- строка для поиска значения внутри adv_block_id

    Как работает метод:
    1. Собирает все логи, дальше фильтрует по нужному типу лога
    2. Отфильтрованных логов может быть несколько (пример для десктопа type=adv_show/tag=sticky)
    3. В каждом отфильтрованном логе забираем adv_block_id= до следующего знака "="
        записываем значения в raw_adv_block_ids
    4. Дальше из raw_adv_block_ids для каждого id блока находим индекс последнего "/" и удаляем все что после него
    5. Сохраняем это в found_adv_block_ids
    """

    with allure.step(f'Получаем лог "{expected_log_type}"'):
        get_logs = get_requests_by_post_data(driver, in_post_data=expected_log_type)
        filtered_logs = get_only_specific_events_from_metrika_logs(
            driver, post_data_logs=get_logs, in_post_data=expected_log_type
        )

    with allure.step(f'Проверка, что в найденном логе значение adv_block_id содержит "{expected_adv_block_id}"'):
        found_adv_block_ids = []
        raw_adv_block_ids = re.findall('adv_block_id=([^=]+)', str(filtered_logs))
        for raw_adv_block_id in raw_adv_block_ids:
            last_slash_index = raw_adv_block_id.rfind('/')
            found_adv_block_id = raw_adv_block_id[:last_slash_index]
            found_adv_block_ids.append(found_adv_block_id)
        assert expected_adv_block_id.lower() in str(found_adv_block_ids).lower(), error_with_attach(
            f'В значении adv_block_id ожидаем "{expected_adv_block_id}" (нерегистрочувствительная проверка). '
            f'\nНашли следующие значения: {found_adv_block_ids}. ',
            filtered_logs,
        )


@allure.step('Сбор "rn" значений sticky логов')
def get_rn_sticky_values_from_logs(driver, logs: list, log_separator: str) -> list:
    """
    Значения логов 'rn' позволяют отличить логи на дубликаты.
    Данный метод собирает все стики логи и выбирает из них только значения 'rn' ключа.

    Аргументы:
    driver -- инстанс вебдрайвера
    logs -- изначальный список собранных логов
    log_separator - разделитель для определения ивентов в логе (чаще всего - открытая ссылка)
    Возвращает: список со строковыми значениями rn
    """
    sticky_logs = get_requests_by_post_data(driver, logs=logs, in_post_data='tag=sticky')
    # в одном логе метрики может быть сразу несколько событий, так что отделяем только стики логи
    only_adv_logs = get_only_specific_events_from_metrika_logs(
        driver, post_data_logs=sticky_logs, in_post_data='tag=sticky', expected_split=f'/*{log_separator}'
    )
    rn_values = []
    for log in only_adv_logs:
        rn_values.extend(get_metrika_values_from_post_data_log(log, expected_field_name='rn'))
    return rn_values


def get_expected_sticky_refresh_interval(service_name: ServiceNames) -> int:
    """
    Метод возвращает время рефреша sticky (в секундах) в зависимости от сервиса.
    """
    match service_name:
        case ServiceNames.YANDEX:
            time_to_refresh = 100
        case _:
            time_to_refresh = 40

    return time_to_refresh


@allure.step('Готовность загрузки googletag и его метода pubads')
def wait_for_googletag_ready(driver, timeout=15):
    return WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script(
            "return (typeof window.googletag !== 'undefined' && typeof window.googletag.pubads === 'function');"
            # Для чего это вообще сделано: когда страница (каталог или игры) грузится, объект googletag на странице
            # может достаточно долго инициализироваться. Эта строка помогает понять, что объект вообще существует.
            # И если существует, то у этого объекта есть метод pubads
        )
    )


@allure.step('Вытаскиваем page_url из pubads')
def get_pubads_page_url(driver):
    """Метод, который вытаскивает передаваемый гуглу урл в рекламных запросах. Урл берется из поля page_url в данных
    функции pubads. Используется в тесте для проверки, что мы действительно передаем гуглу просто домен,
    без лишних поддиректорий и других уровней типа pull-xxxxx"""

    return driver.execute_script("return window.googletag.pubads().get('page_url');")


@allure.step('Получение флага подмены рекламных блоков на вечные')
def get_flag_for_test_adv_blocks(*adv_types: InternationalAdvTypes) -> dict:
    """
    Принимает значения InternationalAdvTypes
    Возвращает флаг подмены блоков
    """
    flag_value = {
        BLOCK_CHANGER_FLAGS[adv_type]: ADV_UNIVERSAL_BLOCKS[adv_type]
        for adv_type in adv_types
        if adv_type in BLOCK_CHANGER_FLAGS and adv_type in ADV_UNIVERSAL_BLOCKS
    }
    params = {'flags': json.dumps(flag_value), 'disableDomainCheck': 'true'}
    return params
