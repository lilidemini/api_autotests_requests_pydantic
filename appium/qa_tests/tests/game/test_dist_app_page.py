import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.games import GAME_V2_SDK, GAME_SDK_LOADER
from data.services_config_data import DEFAULT_SERVICE_LIST, DISTRIB_SERVICES, ServiceNames, MAIN_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.dist_app_page_locators import DistAppPageLocators
from locators.external_elements_locators import PlayhopExternalElementsLocators
from locators.promo_locators import PromoOnboardingLocators
from locators.sticky_banner_locators import StickyBannerLocators
from mapping.game.dist_app_page_mapping import (
    test_dist_app_page_popup_purchase_mapping,
    test_dist_app_page_ads_mapping,
    test_dist_app_page_display_mapping,
    test_dist_app_no_promo_onboarding_mapping,
    test_dist_app_page_no_shortcuts_mapping,
    test_dist_app_page_check_fullscreen_mode_mapping,
)
from mapping.game.dist_app_page_mapping import test_dist_app_promo_sticky_not_visible_mapping
from pages.currency.balance_modal_element_game_page import BalanceModalElementGamePage
from pages.dist_app_page import DistAppPage
from utilities.common.url_builder import ServiceURLBuilder
from utilities.game.utils import check_fullscreen
from utilities.metrika.request_and_metrika import wait_metrika_request_sent


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.description(test_dist_app_page_display_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
def test_dist_app_page_display(driver, config, platform):
    with allure.step(f'Открываем страницу /{driver.service_config.paths.dist_app}'):
        driver.get(config.start_url(url=config.DIST_APP_WITHOUT_AD_CHECK_GAME))
        dist_app_page = DistAppPage(driver)
    soft = SoftAsserts()
    dist_app_page.soft_check_elements_dist_app_page(soft)
    soft.assert_all()
    dist_app_page.check_disabled_title()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_dist_app_page_check_fullscreen_mode_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
def test_dist_app_page_check_fullscreen_mode(driver, config, platform):
    with allure.step(f'Открываем страницу /{driver.service_config.paths.dist_app}'):
        driver.get(config.start_url(url=config.DIST_APP_WITHOUT_AD_CHECK_GAME))
        dist_app_page = DistAppPage(driver)
    with allure.step('Клик на кнопку фуллскрина'):
        dist_app_page.get_visible_element(DistAppPageLocators.HEADER_FULLSCREEN).click()
    driver.switch_to.default_content()
    check_fullscreen(driver, is_fullscreen=True)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_dist_app_page_ads_mapping)
@pytest.mark.parametrize('platform, pcode', [('desktop', False), ('mobile', True)])
@allure.severity(severity_level='CRITICAL')
def test_dist_app_page_ads(driver, config, platform, pcode):
    with allure.step(f'Открываем страницу /{driver.service_config.paths.dist_app}'):
        driver.get(config.start_url(url=config.DIST_APP_AD_CHECK_GAME))
        dist_app_page = DistAppPage(driver)
    dist_app_page.wait_and_check_modal_ad()
    with allure.step('Проверяем показ стики'):
        is_sticky_presented = dist_app_page.is_sticky_presented()
        assert is_sticky_presented, 'Стики реклама не появилась на странице'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.description(test_dist_app_page_popup_purchase_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
def test_dist_app_page_popup_purchase(driver, config, platform):
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(url=config.DIST_APP_WITHOUT_AD_CHECK_GAME))
        dist_app_page = DistAppPage(driver)
    with allure.step('Клик в иконку портальной валюты'):
        dist_app_page.element_clickable(DistAppPageLocators.HEADER_BALANCE).click()
    with allure.step('Проверка отображения попапа окна покупок'):
        balance_modal = BalanceModalElementGamePage(driver)
        soft = SoftAsserts()
        balance_modal.soft_check_balance_modal_popup(soft_assert=soft)
        soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # promo only for Yandex
@pytest.mark.not_for_headless
@allure.description(test_dist_app_no_promo_onboarding_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
def test_dist_app_no_promo_onboarding(driver, config, platform):
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                url=config.DIST_APP_DISTRIBUTION_GAME,
                params={
                    'flags': '{"adv-block":{"fullscreen":"none","rewarded":"none","fullscreen_landscape":"none"},'
                    '"splash_screen_time_limit":1}',
                },
            )
        )
        dist_app_page = DistAppPage(driver)
    with allure.step(f'Проверка, что промо нет на странице /{driver.service_config.paths.dist_app}'):
        dist_app_page.wait_element_not_to_appear(PromoOnboardingLocators.PROMO_ONBOARDING, check_time=8)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_dist_app_page_no_shortcuts_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
def test_dist_app_page_no_shortcuts(driver, config, platform):
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                url=config.DIST_APP_DISTRIBUTION_GAME, params={'flags': '{"shortcut_wait_on_game_load_timeout":2}'}
            )
        )
        dist_app_page = DistAppPage(driver)
    dist_app_page.close_ad_or_continue()
    with allure.step(
        f'Проверка, что попап выноса шорткатов не показывается на странице /{driver.service_config.paths.dist_app}'
    ):
        shortcut_popup = (
            PlayhopExternalElementsLocators.SHORTCUT_ANDROID_POPUP
            if platform == 'mobile'
            else PlayhopExternalElementsLocators.SHORTCUT_DESKTOP_POPUP
        )
        dist_app_page.wait_element_not_to_appear(shortcut_popup, check_time=5)


@pytest.mark.applicable_services(*DISTRIB_SERVICES)
@pytest.mark.parametrize(
    'loading_events',
    [
        'loading_api_iframe_added',
        'loading_api_iframe_resources_loaded',
        'loading_api_script_init',
        'loading_api_game_init',
    ],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка отправки событий loading_api SDK в играх на странице /dist-app')
@allure.severity(severity_level='CRITICAL')
def test_dist_app_gametok_metrika_loading_events(driver, loading_events, config, platform):
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(url=config.DIST_APP_DISTRIBUTION_GAME, params=SKIP_SPLASH_SCREEN_WAIT))
        DistAppPage(
            driver
        )  # TODO: После GAMESAUTOMATION-1088 можно будет объединить тест с test_metrika_loading_events
    with allure.step(f'Ожидание отправки метрики {loading_events}'):
        wait_metrika_request_sent(driver, in_post_data=f'type={loading_events}')


@pytest.mark.applicable_services(*DISTRIB_SERVICES)
@allure.description('Проверка отправки событий SDK в играх на странице /dist-app')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'game_id, sdk_type',
    [
        (GAME_V2_SDK, 'sdk_v2'),
        (GAME_SDK_LOADER, 'sdk_loader'),
    ],
    ids=[
        'game_sdk_v2',
        'game_sdk_loader',
    ],
)
def test_dist_app_gametok_metrika_sdk(driver, config, game_id, sdk_type, platform):
    with allure.step(f'Открываем игру с {sdk_type}'):
        driver.get(
            ServiceURLBuilder(config)
            .set_game_path(game_id, is_dist_app=True)
            .add_query_params(params=SKIP_SPLASH_SCREEN_WAIT)
            .build()
        )
        DistAppPage(driver)  # TODO: После GAMESAUTOMATION-1088 можно будет объединить тест с test_metrika_sdk
    with allure.step(f'Ожидание отправки метрики "type={sdk_type}"'):
        wait_metrika_request_sent(driver, in_post_data=f'type={sdk_type}')


@pytest.mark.applicable_services(*DISTRIB_SERVICES)
@allure.description('Проверка элементов на урезанной странице dist-app')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_reduced_dist_app_check_elements(driver, config, platform):
    with allure.step('Открываем игру'):
        driver.get(config.start_url(url=config.DIST_APP_DISTRIBUTION_GAME, params=SKIP_SPLASH_SCREEN_WAIT))
    with allure.step('Проверяем отсутствие элементов'):
        dist_app = DistAppPage(driver)
        soft = SoftAsserts()
        dist_app.soft_check_reduced_dist_app_page(soft_assert=soft)
        soft.assert_all()


@pytest.mark.applicable_services(*MAIN_SERVICES, *DISTRIB_SERVICES)
@allure.description(test_dist_app_promo_sticky_not_visible_mapping)
def test_dist_app_promo_sticky_not_visible(driver, config):
    with allure.step('Переходим на страницу /dist-app'):
        driver.get(
            config.start_url(
                url=config.DIST_APP_DISTRIBUTION_GAME,
                params={'contextAdvMock': '{"emptyTimes":100,"renderTimeMs":100}', **SKIP_SPLASH_SCREEN_WAIT},
            )
        )
        dist_app = DistAppPage(driver)
    with allure.step('Проверяем, что стики c промо схлопываются на странице /dist-app'):
        dist_app.wait_element_not_to_appear(StickyBannerLocators.STICKY_BANNER_PROMO_VERTICAL)
