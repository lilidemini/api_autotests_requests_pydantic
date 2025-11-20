import json
import time

import allure
import pytest

from data.flags import SKIP_GUARD, USA_FAKEGEO, NO_INTERNATIONAL_ADV
from data.langs_domains import LANG_EN
from data.services_config_data import ServiceNames, MAIN_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.adv_locators import RewardedVideoLocators
from mapping.international.proxy_ru_waterfall_adv_metrika_mapping import (
    test_ru_only_rewarded_waterfall_to_rsya_mapping,
    test_ru_only_interstitial_waterfall_rsya_metrika_mapping,
    test_ru_only_interstitial_waterfall_prebid_to_rsya_metrika_mapping,
)
from pages.game_pages import GamePage
from utilities.metrika.request_and_metrika import check_adv_logs_for_additional_data


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)  # тестируем РСЯ водопад на основных сервисах
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_ru_only_rewarded_waterfall_to_rsya_mapping)
@allure.severity(severity_level='CRITICAL')
def test_ru_only_rewarded_waterfall_to_rsya(driver, config):
    prodiver_param = 'provider='
    logs_to_find = [
        ('adv_try_open', f'{prodiver_param}prebid_tgo'),
        ('adv_demand', f'{prodiver_param}prebid_tgo'),
        ('adv_waterfall', f'{prodiver_param}yandex'),
        ('adv_waterfall', f'{prodiver_param}prebid_tgo'),
        ('adv_request', f'{prodiver_param}yandex'),
        ('adv_response', f'{prodiver_param}yandex'),
        ('adv_show', f'{prodiver_param}yandex'),
        ('adv_rewarded', f'{prodiver_param}yandex'),
        ('adv_close', f'{prodiver_param}yandex'),
    ]
    rw_counter = RewardedVideoLocators.RV_PCODE_AD_COUNTER
    with allure.step('Открытие игры c RU прокси и фейкгео США'):
        url_to_go = config.start_url(
            lang=LANG_EN,
            url=config.GAME_URL_1212_INGAME_CHECKS,
            params=USA_FAKEGEO | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            metrika_debug=True,
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    game_page.click_rewarded_video_1212()
    with allure.step('Ждем, когда исчезнет таймер у rewarded рекламы'):
        game_page.get_visible_element(rw_counter, 20)
        game_page.element_invisible(rw_counter, 40)
        game_page.element_clickable(RewardedVideoLocators.RV_PCODE_AD_CLOSE, 7).click()
    check_adv_logs_for_additional_data(driver, event_param_list=logs_to_find, tag_type='rewarded')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)  # тестируем РСЯ водопад на основных сервисах
@pytest.mark.not_for_headless
@allure.description(test_ru_only_interstitial_waterfall_rsya_metrika_mapping)
@allure.severity(severity_level='CRITICAL')
def test_ru_only_interstitial_waterfall_rsya_metrika(
    driver, config, opened_game_with_all_adv_types_rsya_waterfall, final_search_for_adv_error
):
    logs_to_find = [
        ('adv_request', 'google_instream'),
        ('adv_try_open', 'google_instream'),
        ('adv_demand', 'prebid_tgo'),
        ('adv_waterfall', 'yandex'),
        ('adv_request', 'yandex'),
        ('adv_response', 'yandex'),
        ('adv_show', 'yandex'),
        ('adv_close', 'yandex'),
    ]
    opened_game_with_all_adv_types_rsya_waterfall.wait_and_check_modal_ad()
    logs_list = check_adv_logs_for_additional_data(driver, event_param_list=logs_to_find, tag_type='interstitial')
    with allure.step('Проверка reason логов предзагрузки рекламы'):
        assert any(
            'reason=preload_waterfall/provider=yandex' in log for log in logs_list[4]
        ), 'Не нашли request-лог предзагрузки рекламы'
        assert any(
            'reason=success/provider=yandex' in log for log in logs_list[5]
        ), 'Не нашли response-лог предзагрузки рекламы'


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_ru_only_interstitial_waterfall_prebid_to_rsya_metrika_mapping)
@allure.severity(severity_level='CRITICAL')
def test_ru_only_interstitial_waterfall_prebid_to_rsya_metrika(driver, config, platform):
    time_between_show = 5
    logs_to_find = [
        ('adv_demand', 'provider=prebid_tgo'),
        ('adv_request', 'provider=prebid_tgo'),
        ('adv_response_empty', 'provider=prebid_tgo'),
    ]
    flags_params = {'flags': json.dumps({'new_adv_interval': time_between_show * 1000})}
    # флаг new_adv_interval добавлен, чтобы получать логи предзагрузки рекламы раньше
    preload_reason = 'reason=preload/provider=prebid_tgo'

    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
                params=USA_FAKEGEO | NO_INTERNATIONAL_ADV | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT | flags_params,
                metrika_debug=True,
            )
        )
        game_page = GamePage(driver)
    game_page.wait_and_check_modal_ad()
    time.sleep(time_between_show)
    _, request_logs, response_logs = check_adv_logs_for_additional_data(
        driver, event_param_list=logs_to_find, tag_type='interstitial'
    )
    with allure.step('Проверка reason в логах предзагрузки рекламы'):
        assert any(
            preload_reason in log for log in request_logs
        ), f'Не нашли request-лог предзагрузки рекламы c {preload_reason}'
        assert any(
            preload_reason in log for log in response_logs
        ), f'Не нашли response-лог предзагрузки рекламы с {preload_reason}'
