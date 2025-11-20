import time

import allure
import pytest

from data.clid_gclid import CLID
from data.flags import SKIP_GUARD
from data.langs_domains import LANG_EN
from data.locations import USA_WASHINGTON_FAKEGEO
from data.services_config_data import ServiceNames, MAIN_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.adv_locators import RewardedVideoLocators, InterstitialLocators
from mapping.international.proxy_ru_waterfall_adv_mapping import (
    test_ru_only_adv_fullscreen_waterfall_mapping,
    test_ru_only_metrika_rewarded_waterfall_to_promo_mapping,
    test_ru_only_rewarded_waterfall_to_onboarding_with_clid_mapping,
    test_ru_only_rewarded_waterfall_to_rsya_with_clid_mapping,
    test_ru_only_promo_stcky_presented_mapping,
)
from pages.game_pages import GamePage
from pages.promo_pages import PromoOnboarding
from utilities.metrika.request_and_metrika import check_adv_logs_for_additional_data
from utilities.common.utils import locator_compound_builder


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)  # тестируем РСЯ водопад на основных сервисах
@pytest.mark.not_for_headless
@allure.description(test_ru_only_adv_fullscreen_waterfall_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_ru_only_adv_fullscreen_waterfall(
    driver, config, opened_game_with_all_adv_types_rsya_waterfall, final_search_for_adv_error, platform
):

    visible_modal_window_with_fullscreen_adv = locator_compound_builder(
        locator=InterstitialLocators.MODAL_ADV,
        data_to_add=[
            InterstitialLocators.MODAL_ADV_IS_VISIBLE,
            InterstitialLocators.MODAL_ADV_IS_BLURED,
            InterstitialLocators.MODAL_ADV_FULLSCREEN,
        ],
    )
    opened_game_with_all_adv_types_rsya_waterfall.assert_adv_is_presented(visible_modal_window_with_fullscreen_adv)
    with allure.step('Закрываем фулскрин водопад на РСЯ и проверяем, что реклама закрылась'):
        close_locator = (
            RewardedVideoLocators.RV_PCODE_AD_CLOSE
            if driver.is_mobile
            else InterstitialLocators.FULLSCREEN_ADV_CLOSE_BUTTON
        )
        opened_game_with_all_adv_types_rsya_waterfall.find_element_and_click(close_locator)
        opened_game_with_all_adv_types_rsya_waterfall.element_invisible(
            locator=visible_modal_window_with_fullscreen_adv
        )


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip onboarding
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_ru_only_metrika_rewarded_waterfall_to_promo_mapping)
@allure.severity(severity_level='CRITICAL')
def test_ru_only_metrika_rewarded_waterfall_to_promo(driver, config):
    expected_provider = 'provider=promo'
    events = ['adv_show', 'adv_rewarded']
    events_to_check = [(log_type, expected_provider) for log_type in events]

    with allure.step('Открытие игры c RU прокси и фейкгео США'):
        params = {
            'fakegeo': USA_WASHINGTON_FAKEGEO,
            'debug-mode': 6,
            'flags': '{"prebid_rewarded_block":"123", "adv-block":{"rewarded":"R-A-123456"}, "prebid_custom_block":"123"}',
        }
        url_to_go = config.start_url(
            lang='en', url=config.GAME_URL_1212_INGAME_CHECKS, params=params | SKIP_GUARD, metrika_debug=True
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    game_page.click_rewarded_video_1212()
    with allure.step('Ждем отображения Промо и окончания таймера rewarded рекламы'):
        game_page.check_app_context(InterstitialLocators.MODAL_AD_CROSS, 1)
        game_page.element_invisible(RewardedVideoLocators.RV_AD_COUNTER, 1)
    with allure.step('Инициализация промо'):
        driver.switch_to.default_content()
        promo = PromoOnboarding(driver)
    promo.close_rewarded_onboarding()
    time.sleep(2)  # Необходимо жёсткое ожидание для получения необходимых логов
    check_adv_logs_for_additional_data(driver, event_param_list=events_to_check, tag_type='rewarded')


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # Промо только для Яндекса
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.parametrize('clid', [2753277, 2753282])
@allure.severity(severity_level='CRITICAL')
@allure.description(test_ru_only_rewarded_waterfall_to_onboarding_with_clid_mapping)
def test_ru_only_rewarded_waterfall_to_onboarding_with_clid(driver, config, clid):
    params = {'clid': clid, 'fakegeo': USA_WASHINGTON_FAKEGEO}
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang=LANG_EN,
                url=config.GAME_URL_1212_INGAME_CHECKS,
                params=params | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            )
        )
        game_page = GamePage(driver)
    game_page.trigger_rewarded_ad()
    with allure.step('Ожидаем появление rewarded-промо с таймером'):
        promo_rewarded = PromoOnboarding(driver)
        promo_rewarded.get_visible_element(RewardedVideoLocators.RV_AD_COUNTER_UNITED)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
@allure.description(test_ru_only_rewarded_waterfall_to_rsya_with_clid_mapping)
def test_ru_only_rewarded_waterfall_to_rsya_with_clid(driver, config):
    """
    Проверка, аналогичная test_ru_only_rewarded_waterfall_to_onboarding_with_clid), но с любым клидом.
    Поэтому в applicable_services только ServiceNames.YANDEX
    """
    params = {'clid': CLID, 'fakegeo': USA_WASHINGTON_FAKEGEO}
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang=LANG_EN,
                url=config.GAME_URL_1212_INGAME_CHECKS,
                params=params | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            )
        )
        game_page = GamePage(driver)
    game_page.trigger_rewarded_ad()
    with allure.step('Ожидаем появление rewarded рекламы'):
        game_page.get_visible_element(locator=RewardedVideoLocators.RV_PCODE_AD_COUNTER, timeout=20)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.severity(severity_level='NORMAL')
@allure.description(test_ru_only_promo_stcky_presented_mapping)
def test_ru_only_promo_stcky_presented(driver, config):
    params = {'fakegeo': USA_WASHINGTON_FAKEGEO}
    with allure.step('Открытие страницы игры с фейкгео США из RU сети'):
        driver.get(
            config.start_url(
                lang=LANG_EN,
                url=config.GAME_URL_1212_INGAME_CHECKS,
                params=params | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            )
        )
        game_page = GamePage(driver)
    game_page.check_sticky_promo_is_displayed()
    game_page.click_fullscreen_button()
    game_page.check_no_sticky_is_displayed()
