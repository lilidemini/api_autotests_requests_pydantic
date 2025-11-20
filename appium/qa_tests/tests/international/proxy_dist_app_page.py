import allure
import pytest

from data.games import GAME_V2_SDK, GAME_SDK_LOADER
from data.services_config_data import DEFAULT_SERVICE_LIST, DISTRIB_SERVICES, ServiceNames, NON_GEO_RESTRICTED_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.external_elements_locators import PlayhopExternalElementsLocators
from locators.promo_locators import PromoOnboardingLocators
from mapping.international.proxy_dist_app_page_mapping import (
    test_dist_app_page_no_shortcuts_mapping,
    test_dist_app_no_promo_onboarding_mapping,
)
from pages.dist_app_page import DistAppPage
from utilities.common.url_builder import ServiceURLBuilder
from utilities.metrika.request_and_metrika import wait_metrika_request_sent


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # onboarding only for yandex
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
                custom_tld=driver.service_config.main_international_tld,
            )
        )
        dist_app_page = DistAppPage(driver)
    with allure.step(f'Проверка, что промо нет на странице /{driver.service_config.paths.dist_app}'):
        dist_app_page.wait_element_not_to_appear(PromoOnboardingLocators.PROMO_ONBOARDING, check_time=8)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@allure.description(test_dist_app_page_no_shortcuts_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
def test_dist_app_page_no_shortcuts(driver, config, platform):
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                url=config.DIST_APP_DISTRIBUTION_GAME,
                params={'flags': '{"shortcut_wait_on_game_load_timeout":2}'},
                custom_tld=driver.service_config.main_international_tld,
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


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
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
def test_dist_app_metrika_loading_events(driver, loading_events, config, platform):
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                url=config.DIST_APP_DISTRIBUTION_GAME,
                params=SKIP_SPLASH_SCREEN_WAIT,
                custom_tld=driver.service_config.main_international_tld,
            )
        )
        DistAppPage(driver)
    with allure.step(f'Ожидание отправки метрики {loading_events}'):
        wait_metrika_request_sent(driver, in_post_data=f'type={loading_events}')


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES, *DISTRIB_SERVICES)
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
def test_eu_only_dist_app_metrika_sdk(driver, config, game_id, sdk_type, platform):
    with allure.step(f'Открываем игру с {sdk_type}'):
        driver.get(
            ServiceURLBuilder(config)
            .set_tld(driver.service_config.main_international_tld)
            .set_game_path(game_id, is_dist_app=True)
            .add_query_params(params=SKIP_SPLASH_SCREEN_WAIT)
            .build()
        )
        DistAppPage(driver)
    with allure.step(f'Ожидание отправки метрики "type={sdk_type}"'):
        wait_metrika_request_sent(driver, in_post_data=f'type={sdk_type}')
