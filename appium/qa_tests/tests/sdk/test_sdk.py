import re
import time
import urllib

import allure
import pytest

from data.flags import SKIP_GUARD
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.game_page_locators import GamePageElements
from data.langs_domains import DEFAULT_LANGS
from utilities.metrika.request_and_metrika import get_console_logs, get_specific_console_log
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames, MAIN_SERVICES
from locators.adv_locators import InterstitialLocators
from locators.sdk_locators import SDKLocators
from locators.sticky_banner_locators import StickyBannerLocators
from pages.base_pages import BasePage
from pages.game_pages import GamePage
from utilities.common.utils import error_with_attach
from utilities.game.sdk_methods import prepare_sdk_tests, check_sdk_sticky_showing, check_sdk_sticky_not_showing


def form_url_to_go(config, lang, delay_in_sec=0, skip_guard=False):
    params = {'sdk-initial-delay': f'{delay_in_sec * 1000}'}
    if skip_guard:
        params.update(SKIP_GUARD)
    return config.start_url(lang=lang, url=config.AD_CHECK_GAME_URL_OM_NOM_RUN, params=params)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip no sdk
@pytest.mark.skip(reason='GAMES-36649')
@allure.description('Tests SDK sticky page')
@allure.severity(severity_level='CRITICAL')
def test_sdk_sticky_on_start(driver, config):
    prepare_sdk_tests(driver, config, SDKLocators.STICKY_ADV)
    page = BasePage(driver)
    with allure.step('Проверка отображения стики-баннеров через SDK'):
        page.check_app_context(StickyBannerLocators.STICKY_BANNER_YANDEX, 1)
        page.get_visible_element(StickyBannerLocators.STICKY_BANNER_YANDEX)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip no sdk
@pytest.mark.skip(reason='GAMES-36649')
@allure.description('Tests SDK sticky page')
@allure.severity(severity_level='CRITICAL')
def test_sdk_sticky_show(driver, config):
    prepare_sdk_tests(driver, config, SDKLocators.STICKY_ADV)
    page = BasePage(driver)
    page.check_app_context(SDKLocators.METHODS, 1)
    page.get_visible_element(SDKLocators.STICKY_SHOW).click()
    assert check_sdk_sticky_showing(page), 'Нет ожидаемой стики рекламы'
    with allure.step('Проверка отображения стики-баннеров'):
        page.check_app_context(StickyBannerLocators.STICKY_BANNER_YANDEX, 1)
        page.get_visible_element(StickyBannerLocators.STICKY_BANNER_YANDEX)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip no sdk
@pytest.mark.skip(reason='GAMES-36649')
@allure.description('Tests SDK sticky page')
@allure.severity(severity_level='CRITICAL')
def test_sdk_sticky_hide(driver, config):
    prepare_sdk_tests(driver, config, SDKLocators.STICKY_ADV)
    page = BasePage(driver)
    with allure.step('Проверка скрытия стики-баннеров'):
        page.check_app_context(SDKLocators.METHODS, 1)
        page.get_visible_element(SDKLocators.STICKY_HIDE).click()
    assert check_sdk_sticky_not_showing(page), 'Стики реклама отображается (не должна была)'
    page.check_app_context(StickyBannerLocators.STICKY_BANNER_YANDEX, 1)
    page.element_invisible(StickyBannerLocators.STICKY_BANNER_YANDEX)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip no sdk
@pytest.mark.skip(reason='GAMES-36649')
@allure.description('Tests SDK sticky page')
@allure.severity(severity_level='CRITICAL')
def test_sdk_sticky_show_again(driver, config):
    prepare_sdk_tests(driver, config, SDKLocators.STICKY_ADV)
    page = BasePage(driver)
    page.check_app_context(SDKLocators.METHODS, 1)
    page.get_visible_element(SDKLocators.STICKY_SHOW).click()
    assert check_sdk_sticky_showing(page), 'Нет ожидаемой стики рекламы'
    page.get_visible_element(SDKLocators.STICKY_HIDE).click()
    assert check_sdk_sticky_not_showing(page), 'Стики реклама продолжает отображаться'
    page.get_visible_element(SDKLocators.STICKY_SHOW).click()
    assert check_sdk_sticky_showing(page), 'Нет ожидаемой стики рекламы'
    page.check_app_context(StickyBannerLocators.STICKY_BANNER_YANDEX, 1)
    page.get_visible_element(StickyBannerLocators.STICKY_BANNER_YANDEX)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Инициализация SDK с задержкой')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
def test_delayed_initialization_of_sdk_using_flag(driver, config, lang, final_search_for_adv_error):
    message_sdk_start_init = 'Start initialization'
    message_sdk_finished_init = 'Initialized'
    delay_in_sec = 15

    with allure.step(f'Открытие страницы игры с задержкой инициализации SDK на {delay_in_sec} секунд'):
        driver.get(
            config.start_url(
                lang=lang,
                url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
                params={'sdk-initial-delay': f'{delay_in_sec * 1000}', 'debug-mode': '1'},
            )
        )
        game_page = GamePage(driver)
        time.sleep(delay_in_sec)
    logs = get_console_logs(driver)
    get_specific_console_log(driver, expected_log=message_sdk_start_init, logs=logs)
    get_specific_console_log(driver, expected_log=message_sdk_finished_init, logs=logs)
    game_page.close_guard_dialogue()


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@allure.description('Проверка fullscreen-рекламы после инициализации SDK с задержкой')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
def test_adv_present_after_delayed_initialization(driver, config, lang, final_search_for_adv_error):
    delay_in_sec = 3

    with allure.step(f'Открытие страницы игры с задержкой инициализации SDK на {delay_in_sec} секунды'):
        driver.get(form_url_to_go(config, lang, delay_in_sec=delay_in_sec, skip_guard=True))
        game_page = GamePage(driver)
        time.sleep(delay_in_sec)
    game_page.assert_adv_is_presented(InterstitialLocators.MODAL_ADV_FULLSCREEN)
    game_page.find_element_and_click(InterstitialLocators.FULLSCREEN_ADV_CLOSE_BUTTON)
    with allure.step('Проверка, что отобразилась sticky-реклама'):
        game_page.get_visible_element(locator=StickyBannerLocators.STICKY_BANNER_YANDEX)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка размещения игры на внешнем хосте')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
def test_sdk_path_for_partner(driver, config, lang, final_search_for_adv_error):
    absolute_path = 'https://games.s3.yandex.net/sdk/_/v2..*?.js'
    with allure.step('Открытие страницы игры c внешним хостингом'):
        driver.get(config.start_url(lang=lang, game_id=197352, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
    with allure.step('Проверка пути до SDK'):
        iframe = game_page.get_visible_element(GamePageElements.GAME_FRAME)
        attributes = game_page.get_all_element_attributes(iframe)
        # data-origin-src содержит путь до SDK
        url = urllib.parse.unquote(attributes['data-origin-src'], encoding='utf-8')
        assert re.search(f'sdk={absolute_path}', url), error_with_attach(
            'Не найден полный путь до SDK', f'Найденное значение data-origin-src после декодинга {url}'
        )
        assert 'sdk_origin=sdk.games.s3.yandex.net' in url, 'Не найден признак размещения игры на внешнем хосте'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка размещения игры на внутреннем хосте')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
def test_sdk_path_for_inner_hosting(driver, config, lang, final_search_for_adv_error):
    related_path = '/sdk/_/v2..*?.js'
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang=lang, url=config.AD_CHECK_GAME_URL_OM_NOM_RUN, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT
            )
        )
        game_page = GamePage(driver)
    with allure.step('Проверка пути до SDK'):
        iframe = game_page.get_visible_element(GamePageElements.GAME_FRAME)
        # data-origin-src содержит путь до SDK
        attributes = game_page.get_all_element_attributes(iframe)
        url = urllib.parse.unquote(attributes['data-origin-src'], encoding='utf-8')
        assert re.search(f'sdk={related_path}', url), error_with_attach(
            'Не найден относительный путь до SDK', f'Найденное значение data-origin-src после декодинга {url}'
        )
        assert 'sdk_origin' not in url, 'Обнаружен признак размещения игры на внешнем хосте'
