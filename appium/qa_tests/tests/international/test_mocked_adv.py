import time
from datetime import datetime

import allure
import pytest

from data.flags import SKIP_GUARD
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from utilities.common.utils import wait_for_rest_of_time
from utilities.metrika.request_and_metrika import get_specific_console_log, get_ad_seq_id_adv
from data.services_config_data import DEFAULT_SERVICE_LIST, MAIN_SERVICES
from data.adv_data import (
    GOOGLE_GPT_MOCK_PARAM,
    UTM_ADV,
    UTM_GOOGLE,
)
from mapping.international.mocked_adv_mapping import (
    test_no_sticky_adv_while_fullscreen_regime_is_active_mapping,
    test_adv_sticky_refresh_without_activity_mapping,
    test_second_interstitial_is_visible_with_utm_mapping,
    test_no_first_interstitial_with_utm_mapping,
)
from pages.game_pages import GamePage
from pages.sticky_banner_desktop_pages import StickyBannerDesktop


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.slow
@allure.severity(severity_level='NORMAL')
@allure.description(test_no_sticky_adv_while_fullscreen_regime_is_active_mapping)
def test_no_sticky_adv_while_fullscreen_regime_is_active(driver, config, final_search_for_adv_error):
    with allure.step('Переходим на страницу игры со sticky-рекламой с Google моками и фейкгео'):
        url_to_go = config.start_url(
            lang=driver.service_config.default_int_lang,
            url=config.GAME_BATTLE_ROYALE,
            params=GOOGLE_GPT_MOCK_PARAM | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    game_page.click_fullscreen_button()
    game_page.check_no_sticky_is_displayed()
    game_page.click_fullscreen_button()
    sticky = StickyBannerDesktop(driver)
    sticky.wait_for_sticky_banners_loaded(google_ad=True, mock=True)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.severity(severity_level='NORMAL')
@allure.description(test_adv_sticky_refresh_without_activity_mapping)
def test_adv_sticky_refresh_without_activity(driver, config, final_search_for_adv_error):
    game_id = 363315
    expected_event = f'type=adv_show/app_id={game_id}/tag=sticky'
    wait_timeout = 35
    params = {'flags': '{"adv_sticky_banner_refresh_interval":30000}'}
    params.update(GOOGLE_GPT_MOCK_PARAM)
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                game_id=game_id,
                params=params | SKIP_GUARD,
                metrika_debug=True,
            )
        )
        game_page = GamePage(driver)
    sticky = StickyBannerDesktop(driver)
    sticky.wait_for_sticky_banners_loaded(google_ad=True, mock=True)
    first_ad_seq_id_value = get_ad_seq_id_adv(driver, in_post_data=expected_event)
    game_page.open_and_switch_to_empty_window()
    with allure.step('Ждем и переключаемся обратно'):
        time.sleep(wait_timeout)
        game_page.switch_to_window(0)
    sticky.wait_for_sticky_banners_loaded(google_ad=True, mock=True)
    second_ad_seq_id_value = get_ad_seq_id_adv(driver, in_post_data=expected_event)
    with allure.step('Сравниваем, что события не одинаковые'):
        assert (
            second_ad_seq_id_value != first_ad_seq_id_value
        ), f'Ожидали, что значение {second_ad_seq_id_value} будет отличное от {first_ad_seq_id_value}. Но они одинаковые'


@pytest.mark.applicable_services(*MAIN_SERVICES)  # UTM достаточно смотреть на Яндекс и Playhop
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_no_first_interstitial_with_utm_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('params', [UTM_ADV, UTM_GOOGLE])
def test_no_first_interstitial_with_utm(driver, config, final_search_for_adv_error, params, platform):
    error_message = 'Error: Adv was delayed on 60000ms'
    params.update(GOOGLE_GPT_MOCK_PARAM)
    with allure.step('Переходим на страницу игры с рекламой FS'):
        url_to_go = config.start_url(
            url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
            params=params | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            lang=driver.service_config.default_int_lang,
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    game_page.no_fullscreen_adv_is_displayed()
    get_specific_console_log(driver, expected_log=error_message)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # adv_delay смотрим только на Яндекс и Playhop
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_second_interstitial_is_visible_with_utm_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_second_interstitial_is_visible_with_utm(driver, config, platform, final_search_for_adv_error):
    lang = driver.service_config.default_int_lang
    utm_timeout = 20
    params = {'flags': '{"adv_delay": 20000}'}
    params.update(GOOGLE_GPT_MOCK_PARAM)
    error_message = 'Error: Adv was delayed on 20000ms'
    with allure.step('Переходим на страницу игры с рекламой FS'):
        url_to_go = config.start_url(url=config.AD_CHECK_GAME_URL_OM_NOM_RUN, params=params | SKIP_GUARD, lang=lang)
        driver.get(url_to_go)
        start_time = datetime.now().timestamp()
        game_page = GamePage(driver)
    game_page.no_fullscreen_adv_is_displayed()
    get_specific_console_log(driver, expected_log=error_message)
    with allure.step('Ожидаем следующий вызов рекламы'):
        wait_for_rest_of_time(full_time=utm_timeout, start_time=start_time)
    game_page.trigger_interstitial_ad()
    game_page.wait_and_check_modal_ad(google_ad=True)
