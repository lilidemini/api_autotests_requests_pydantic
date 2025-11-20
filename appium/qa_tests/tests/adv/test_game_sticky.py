import json

import allure
import pytest

from data.flags import SKIP_GUARD
from data.adv_data import STICKY_LANDSCAPE_BELOW_COORD, STICKY_LANDSCAPE_ABOVE_COORD, STICKY_LANDSCAPE_RIGHT_COORD
from data.games import GAME_HEDGIES_APP_ID, SECOND_GAME_TO_DELETE, GAME_1212_APP_ID
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import MAIN_SERVICES, ServiceNames
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.sticky_banner_locators import StickyBannerLocators
from mapping.adv.game_sticky_mapping import (
    test_sticky_adv_is_clickable_and_redirect_to_new_tab_mapping,
    test_no_sticky_adv_while_fullscreen_regime_is_active_mapping,
    test_mobile_landscape_yandex_stcky_is_visible_and_clickable_mapping,
    test_mobile_yandex_stcky_is_visible_and_clickable_mapping,
    test_sdk_sticky_show_hide_mapping,
    test_mobile_no_stcky_below_border_screen_resolution_landscape_mapping,
    test_mobile_stcky_on_border_screen_resolution_landscape_mapping,
    test_promo_stcky_click_mapping,
)
from pages.game_pages import GamePage
from pages.sticky_banner_desktop_pages import StickyBannerDesktop
from pages.sticky_banner_mobile_pages import StickyBannerMobile
from utilities.common.adv_helpers import assert_adv_is_opened
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import get_rsya_adv_mocks_dict, get_expected_lang


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
@allure.description(test_no_sticky_adv_while_fullscreen_regime_is_active_mapping)
def test_no_sticky_adv_while_fullscreen_regime_is_active(driver, config, final_search_for_adv_error):
    with allure.step(
        'Переходим на страницу игры со sticky-рекламой (с вечным баннером - при падении проверять без него)'
    ):
        driver.get(
            config.start_url(
                url=config.GAME_BATTLE_ROYALE,
                params={**get_rsya_adv_mocks_dict(), **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT},
            )
        )
        game_page = GamePage(driver)
    game_page.click_fullscreen_button()
    game_page.check_no_sticky_is_displayed()
    with allure.step(
        'Проверяем, что при выходе из полноэкранного режима отображается реклама sticky и она кликабельна'
    ):
        game_page.click_fullscreen_button()
        sticky = StickyBannerDesktop(driver)
        sticky.wait_for_sticky_banners_loaded()


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_sticky_adv_is_clickable_and_redirect_to_new_tab_mapping)
def test_sticky_adv_is_clickable_and_redirect_to_new_tab(
    driver, config, lang, opened_game_with_all_adv_types, final_search_for_adv_error
):
    # гард оставлен специально для тестирования стики десктоп
    # этот тест специально оставлен для проверки рекламы на реальных блоках
    opened_game_with_all_adv_types.close_guard_dialogue()
    opened_game_with_all_adv_types.wait_and_check_modal_ad()
    sticky = StickyBannerDesktop(driver)
    sticky.wait_for_sticky_banners_loaded()
    sticky.check_sticky_not_empty()
    opened_game_with_all_adv_types.click_element_offset(sticky.sticky_banners, x_offset=40, y_offset=40)
    assert_adv_is_opened(driver, config, opened_game_with_all_adv_types)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
@allure.description('Отрисовка стики на разных десктоп разрешениях: отсутствие на 800x600, показ на 1366x768')
def test_sticky_banners_desktop_screen_resolution(
    driver,
    lang,
    config,
    final_search_for_adv_error,
):
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang=lang,
                url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
                params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT | get_rsya_adv_mocks_dict(),
            )
        )
        game_page = GamePage(driver)
    game_page.wait_and_check_modal_ad()
    StickyBannerDesktop(driver)
    driver.set_window_size(800, 600)
    driver.refresh()
    game_page = GamePage(driver)
    game_page.element_invisible(StickyBannerLocators.STICKY_BANNER)
    driver.set_window_size(*driver.service_config.screen_resolution)
    driver.refresh()
    GamePage(driver)
    sticky = StickyBannerDesktop(driver)
    sticky.wait_for_sticky_banners_loaded()


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@allure.description(test_mobile_no_stcky_below_border_screen_resolution_landscape_mapping)
def test_mobile_no_stcky_below_border_screen_resolution_landscape(driver, config, final_search_for_adv_error):
    with allure.step('Открытие страницы с игрой'):
        driver.get(
            config.start_url(
                game_id=GAME_HEDGIES_APP_ID,
                params={**get_rsya_adv_mocks_dict(), **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT},
            )
        )
        game_page = GamePage(driver)
    with allure.step('Проверяем что стики не отображаются'):
        game_page.element_invisible(StickyBannerLocators.STICKY_BANNER_LANDSCAPE)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@allure.description(test_mobile_stcky_on_border_screen_resolution_landscape_mapping)
def test_mobile_stcky_on_border_screen_resolution_landscape(driver, config, final_search_for_adv_error):
    with allure.step('Открытие страницы с игрой'):
        driver.get(
            config.start_url(
                game_id=SECOND_GAME_TO_DELETE,
                params={**get_rsya_adv_mocks_dict(), **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT},
            )
        )
    with allure.step('Проверяем что стики отображаются'):
        sticky = StickyBannerMobile(driver)
        sticky.wait_for_sticky_banners_loaded()


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_mobile_yandex_stcky_is_visible_and_clickable_mapping)
@pytest.mark.parametrize('device_type, expected_height', [('mobile_mini', 50), ('mobile', 100)])
@allure.severity(severity_level='CRITICAL')
def test_mobile_yandex_stcky_is_visible_and_clickable(
    driver,
    config,
    lang,
    opened_game_with_rw_and_without_fs_ads,
    final_search_for_adv_error,
    device_type,
    expected_height,
):
    # гард оставлен специально для тестирования стики тачи портрет РСЯ
    # этот тест специально оставлен для проверки рекламы на реальных блоках
    opened_game_with_rw_and_without_fs_ads.close_guard_dialogue()
    game_page = GamePage(driver)
    sticky = StickyBannerMobile(driver)
    sticky.wait_for_sticky_banners_loaded()
    game_page.check_container_height_stcky(expected_heights=[expected_height])
    with allure.step('Кликаем в стики'):
        sticky.click_element_offset(sticky.sticky_banners, x_offset=45, y_offset=45)
    assert_adv_is_opened(driver, config, page=game_page)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_mobile_landscape_yandex_stcky_is_visible_and_clickable_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.slow
@pytest.mark.parametrize(
    'game_id, stcky_position',
    [
        (192671, STICKY_LANDSCAPE_BELOW_COORD),
        (103860, STICKY_LANDSCAPE_ABOVE_COORD),
        (GAME_1212_APP_ID, STICKY_LANDSCAPE_RIGHT_COORD),
    ],
    ids=['stcky_below', 'stcky_above', 'stcky_right'],
)
def test_mobile_landscape_yandex_stcky_is_visible_and_clickable(
    driver, config, game_id, stcky_position, final_search_for_adv_error
):
    with allure.step('Переходим на страницу игры'):
        driver.get(config.start_url(lang=get_expected_lang(driver), game_id=game_id))
        game_page = GamePage(driver)
    # гард оставлен специально для тестирования стики тачи лендскейп РСЯ
    # этот тест специально оставлен для проверки рекламы на реальных блоках
    game_page.close_guard_dialogue()
    with allure.step('Проверяем, что на странице нет вертикального скролла'):
        assert not game_page.has_vertical_scroll(), 'На странице не должно быть вертикального скролла, но он есть'
    sticky = StickyBannerMobile(driver)
    sticky.wait_for_sticky_banners_loaded()
    sticky.check_sticky_banners_position(sticky.sticky_banners, *stcky_position, max_allow_distance=5)
    with allure.step('Кликаем в стики'):
        sticky.click_element_offset(sticky.sticky_banners, x_offset=45, y_offset=45)
    assert_adv_is_opened(driver, config, page=game_page)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@allure.description(test_sdk_sticky_show_hide_mapping)
@allure.severity(severity_level='CRITICAL')
def test_sdk_sticky_show_hide(driver, config):
    params = SKIP_SPLASH_SCREEN_WAIT | get_rsya_adv_mocks_dict() | SKIP_GUARD
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(game_id=GAME_HEDGIES_APP_ID, params=params))
        game_page = GamePage(driver)
        game_page.wait_for_game_to_load()
    sticky = StickyBannerDesktop(driver)
    sticky.wait_for_sticky_banners_loaded()
    game_page.init_sdk_on_game_page()
    assert game_page.execute_sdk_script('return ysdk.adv.getBannerAdvStatus()')[
        'stickyAdvIsShowing'
    ], 'ysdk.adv.getBannerAdvStatus() должен возвращать stickyAdvIsShowing:true для видимого стики баннера'

    game_page.execute_sdk_script('ysdk.adv.hideBannerAdv()')
    with allure.step('Проверка скрытия sticky рекламы через SDK'):
        game_page.element_invisible(StickyBannerLocators.STICKY_BANNER)
        assert not game_page.execute_sdk_script('return ysdk.adv.getBannerAdvStatus()')[
            'stickyAdvIsShowing'
        ], 'ysdk.adv.getBannerAdvStatus() должен возвращать stickyAdvIsShowing:false для скрытого стики баннера'

    game_page.execute_sdk_script('ysdk.adv.showBannerAdv()')
    sticky.wait_for_sticky_banners_loaded()
    assert game_page.execute_sdk_script('return ysdk.adv.getBannerAdvStatus()')[
        'stickyAdvIsShowing'
    ], 'ysdk.adv.getBannerAdvStatus() должен возвращать stickyAdvIsShowing:true для видимого стики баннера'


@pytest.mark.parametrize(
    'platform, game_id, orientation, locator',
    [
        ('desktop', '96967', '', StickyBannerLocators.STICKY_BANNER_PROMO_VERTICAL),
        ('mobile', '96751', 'landscape', StickyBannerLocators.STICKY_BANNER_PROMO_VERTICAL),
        ('mobile', '96912', 'landscape', StickyBannerLocators.STICKY_BANNER_PROMO_HORIZONTAL_LANDSCAPE),
        ('mobile', '99195', 'landscape', StickyBannerLocators.STICKY_BANNER_PROMO_HORIZONTAL_LANDSCAPE),
        ('mobile', '96751', 'portrait', StickyBannerLocators.STICKY_BANNER_PROMO_HORIZONTAL_PORTRAIT),
        ('mobile', '96912', 'portrait', StickyBannerLocators.STICKY_BANNER_PROMO_HORIZONTAL_PORTRAIT),
        ('mobile', '96912', 'portrait', StickyBannerLocators.STICKY_BANNER_PROMO_HORIZONTAL_PORTRAIT),
    ],
    ids=[
        'desktop',
        'mobile_landscape_right',
        'mobile_landscape_top',
        'mobile_landscape_down',
        'mobile_portrait_down',
        'mobile_portrait_top',
        'mobile_mini_portrait_down_low',
    ],
)
@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_promo_stcky_click_mapping)
def test_promo_stcky_click(driver, config, platform, game_id, orientation, locator):
    flags_params = {'adv_types_disabled': 4, 'splash_screen_time_limit': 1}
    if driver.is_mobile:  # убрать при раскатке на тачи
        flags_params.update({'adv_sticky.promo.enabled': True})
    params = {'contextAdvMock': '{"emptyTimes":100,"renderTimeMs":100}', 'flags': json.dumps(flags_params)}
    # флаги нужны для показа промо и чтобы не мешался фуллскрин
    expected_url = config.TOP_GAMES_TAG if driver.games_service == ServiceNames.YANDEX else config.MAIN_URL
    # в случае запусков с флагами "очищаем" эталонный URL
    expected_url = ServiceURLBuilder(config, url=expected_url).remove_all_query_params().build()

    with allure.step('Переходим на страницу игры с рекламой FS и sticky'):
        driver.get(config.start_url(game_id=game_id, params={**params, **SKIP_GUARD}))
        game_page = GamePage(driver)
    with allure.step('Проверяем что блок с промо показывается и кликаем на него'):
        game_page.wait_for_game_to_load()
        game_page.click_retry(locator, timeout=10)
    game_page.wait_new_tab_opened_with_expected_url(expected_url)
