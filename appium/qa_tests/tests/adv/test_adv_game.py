from datetime import datetime

import allure
import pytest

from data.flags import SKIP_GUARD
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from pages.promo_pages import PromoOnboarding
from data.langs_domains import LANG_RU, LANG_EN
from data.locations import USA_WASHINGTON_FAKEGEO
from utilities.metrika.request_and_metrika import get_specific_console_log
from data.services_config_data import ServiceNames, MAIN_SERVICES
from locators.adv_locators import InterstitialLocators
from locators.external_elements_locators import ExternalElementsLocators
from locators.sticky_banner_locators import StickyBannerLocators
from locators.promo_locators import PromoOnboardingLocators
from mapping.adv.adv_game_mapping import (
    test_no_interstitial_and_sticky_adv_for_account_without_ads_mapping,
    test_second_interstitial_is_visible_with_utm_mapping,
    test_interstitial_waterfall_with_clid_mapping,
)
from pages.game_pages import GamePage
from utilities.common.utils import locator_compound_builder, wait_for_rest_of_time, get_rsya_adv_mocks_dict
from data.adv_data import (
    UTM_PARENT_API,
    UTM_PLAYGAMA,
    COC_COC_CLID,
)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # disable_ads login только для яндекс
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', [LANG_RU])
@pytest.mark.parametrize(
    'platform, game_id, orientation, locator',
    [
        ('desktop', '153785', '', StickyBannerLocators.STICKY_BANNER),
        ('mobile', '96751', 'landscape', StickyBannerLocators.STICKY_BANNER_LANDSCAPE),
        ('mobile', '96912', 'landscape', StickyBannerLocators.STICKY_BANNER_LANDSCAPE),
        ('mobile', '99195', 'landscape', StickyBannerLocators.STICKY_BANNER_LANDSCAPE),
        ('mobile', '96751', 'portrait', StickyBannerLocators.STICKY_BANNER_PORTRAIT),
        ('mobile', '96912', 'portrait', StickyBannerLocators.STICKY_BANNER_PORTRAIT),
    ],
    ids=[
        'desktop',
        'mobile_landscape_right',
        'mobile_landscape_top',
        'mobile_landscape_down',
        'mobile_portrait_down',
        'mobile_portrait_top',
    ],
)
@allure.description(test_no_interstitial_and_sticky_adv_for_account_without_ads_mapping)
def test_no_interstitial_and_sticky_adv_for_account_without_ads(
    driver, config, lang, orientation, game_id, platform, locator, login_and_disable_ads
):
    with allure.step('Переходим на страницу игры с рекламой FS и sticky'):
        driver.get(
            config.start_url(
                lang=lang, game_id=game_id, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT | get_rsya_adv_mocks_dict()
            )
        )
        game_page = GamePage(driver)
    game_page.check_no_sticky_is_displayed()
    game_page.check_no_sticky_disable_adv_button()
    game_page.element_invisible(locator=locator)
    with allure.step('Проверяем, что не отображается fullscreen-реклама'):
        visible_modal_window_with_fullscreen_adv = locator_compound_builder(
            locator=InterstitialLocators.MODAL_ADV,
            data_to_add=[InterstitialLocators.MODAL_ADV_IS_VISIBLE, InterstitialLocators.MODAL_ADV_FULLSCREEN],
        )
        game_page.element_invisible(visible_modal_window_with_fullscreen_adv)
    with allure.step('Ждем, что игра загрузилась без лишних кликов, спиннер - как индикатор загруженной игры'):
        game_page.element_invisible(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_SPINNER, timeout=15)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_second_interstitial_is_visible_with_utm_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
def test_second_interstitial_is_visible_with_utm(driver, config, platform, final_search_for_adv_error):
    utm_timeout = 20
    params = {'flags': '{"adv_delay": 20000}'}
    error_message = 'Error: Adv was delayed on 20000ms'
    with allure.step('Переходим на страницу игры с рекламой FS'):
        url_to_go = config.start_url(
            url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
            params={**params, **SKIP_GUARD, **get_rsya_adv_mocks_dict()},
            lang=LANG_RU,
        )
        driver.get(url_to_go)
        start_time = datetime.now().timestamp()
        game_page = GamePage(driver)
    game_page.no_fullscreen_adv_is_displayed()
    get_specific_console_log(driver, expected_log=error_message)
    wait_for_rest_of_time(full_time=utm_timeout, start_time=start_time)
    game_page.trigger_interstitial_ad()
    with allure.step('Проверяем, что не отобразилось промо'):
        game_page.element_invisible(PromoOnboardingLocators.PROMO_ONBOARDING)
    game_page.close_any_fullscreen_ad()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description('Отсутствие рекламы для utm-меток и клида')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'platform, game_id, orientation, locator, params',
    [
        ('desktop', '153785', '', StickyBannerLocators.STICKY_BANNER, COC_COC_CLID),
        ('mobile', '96751', 'landscape', StickyBannerLocators.STICKY_BANNER_LANDSCAPE, UTM_PLAYGAMA),
        ('mobile', '99195', 'landscape', StickyBannerLocators.STICKY_BANNER_LANDSCAPE, COC_COC_CLID),
        ('mobile', '96751', 'portrait', StickyBannerLocators.STICKY_BANNER_PORTRAIT, UTM_PARENT_API),
        ('mobile', '96912', 'portrait', StickyBannerLocators.STICKY_BANNER_PORTRAIT, COC_COC_CLID),
    ],
    ids=[
        'desktop',
        'mobile_landscape_right',
        'mobile_landscape_down',
        'mobile_portrait_down',
        'mobile_portrait_top',
    ],
)
def test_no_adv_with_partner_utm(driver, config, orientation, game_id, platform, locator, params):
    with allure.step('Переходим на страницу игры с рекламой FS и sticky'):
        driver.get(config.start_url(game_id=game_id, params=params | SKIP_GUARD | get_rsya_adv_mocks_dict()))
        game_page = GamePage(driver)
    game_page.check_no_sticky_is_displayed()
    game_page.check_no_sticky_disable_adv_button()
    game_page.element_invisible(locator=locator)
    with allure.step('Проверяем, что не отображается fullscreen-реклама'):
        visible_modal_window_with_fullscreen_adv = locator_compound_builder(
            locator=InterstitialLocators.MODAL_ADV,
            data_to_add=[InterstitialLocators.MODAL_ADV_IS_VISIBLE, InterstitialLocators.MODAL_ADV_FULLSCREEN],
        )
        game_page.element_invisible(visible_modal_window_with_fullscreen_adv)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # только для Яндекса
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.parametrize('clid', ['2753277', '2753282', '123456'])
@allure.severity(severity_level='CRITICAL')
@allure.description(test_interstitial_waterfall_with_clid_mapping)
def test_interstitial_waterfall_with_clid(driver, config, clid):
    params = {'clid': clid, 'fakegeo': USA_WASHINGTON_FAKEGEO}
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang=LANG_EN,
                url=config.GAME_URL_1212_INGAME_CHECKS,
                params={**params, **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT, **get_rsya_adv_mocks_dict()},
            )
        )
        game_page = GamePage(driver)
    game_page.trigger_interstitial_ad()
    if clid == '123456':
        game_page.assert_adv_is_presented(locator=InterstitialLocators.MODAL_ADV_FULLSCREEN)
    else:
        game_page.no_fullscreen_adv_is_displayed()
        with allure.step('Проверка, что отобразился онбординг'):
            PromoOnboarding(driver)
