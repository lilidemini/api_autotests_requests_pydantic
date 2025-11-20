import time

import allure
import pytest

from data.flags import SKIP_GUARD, NO_ADV_PARAMS
from data.games import GAME_HEDGIES_APP_ID, GAME_1212_APP_ID
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from pages.sticky_banner_mobile_pages import StickyBannerMobile
from data.locations import USA_WASHINGTON_FAKEGEO
from data.services_config_data import MAIN_SERVICES, DEFAULT_SERVICE_LIST
from mapping.metrika.game_adv_sticky_mapping import (
    test_metrika_adv_logs_for_sticky_refresh_mapping,
    test_metrika_adv_sticky_mapping,
    test_sticky_retry_request_when_sticky_not_found_mapping,
    test_yandex_adv_stcky_refresh_mapping,
    test_sticky_adv_refresh_after_new_tab_mapping,
    test_metrika_adv_promo_sticky_mapping,
)
from pages.game_pages import GamePage
from pages.sticky_banner_desktop_pages import StickyBannerDesktop
from utilities.common.adv_helpers import get_rn_sticky_values_from_logs, get_expected_sticky_refresh_interval
from utilities.metrika.request_and_metrika import (
    get_metrika_logs,
    check_multiple_logs_by_regex,
    get_ad_seq_id_adv,
    get_expected_event_counts,
)
from utilities.common.utils import (
    error_with_attach,
    get_rsya_adv_mocks_dict,
)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_metrika_adv_sticky_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_adv_sticky(driver, config):
    events = ['adv_request', 'adv_response']
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                url=config.GAME_BUBBLE_HIT, params=get_rsya_adv_mocks_dict() | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT
            )
        )
        GamePage(driver)
    with allure.step('Проверка, что sticky отобразился'):
        StickyBannerDesktop(driver)
    check_multiple_logs_by_regex(driver, pattern='type={}/app_id=96751/tag=sticky', events_to_check=events)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_metrika_adv_logs_for_sticky_refresh_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_adv_logs_for_sticky_refresh(driver, config):
    wait_time = get_expected_sticky_refresh_interval(driver.games_service)
    adv_type = ['adv_request', 'adv_try_open', 'adv_demand', 'adv_response', 'adv_show']
    expected_log = 'type={}/app_id=153785/tag=sticky'
    expected_url = config.AD_CHECK_GAME_URL_OM_NOM_RUN
    with allure.step('Открытие страницы игры и загрузка страницы'):
        driver.get(
            config.start_url(url=expected_url, params=get_rsya_adv_mocks_dict() | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT)
        )
        game_page = GamePage(driver)
    game_page.wait_and_check_modal_ad()
    with allure.step('Проверка, что sticky отобразился'):
        StickyBannerDesktop(driver)

    logs = get_metrika_logs(driver)
    check_multiple_logs_by_regex(driver, pattern=expected_log, events_to_check=adv_type, logs=logs)

    rn_values = get_rn_sticky_values_from_logs(driver, logs=logs, log_separator=expected_url)
    with allure.step(f'Ожидание рефреша стики - ждем минимум {wait_time} сек'):
        time.sleep(wait_time)  # ждем бОльшую часть времени, остальное дожидаемся в ретраях ниже

    logs_after_refresh = get_metrika_logs(driver)  # в новый набор логов не попадают все собранные ранее логи
    check_multiple_logs_by_regex(driver, pattern=expected_log, events_to_check=adv_type, logs=logs_after_refresh)

    rn_values_new = get_rn_sticky_values_from_logs(driver, logs=logs_after_refresh, log_separator=expected_url)
    with allure.step('Обновляем набор "rn" значений из новых sticky логов'):
        rn_values.extend(rn_values_new)
    with allure.step('Проверяем все собранные rn значения из sticky логов на дубликаты'):
        assert len(set(rn_values)) == len(rn_values), error_with_attach(
            'Значения rn в стики логах дублируются! Проверьте руками логирование на дубли событий', rn_values
        )


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_sticky_retry_request_when_sticky_not_found_mapping)
@allure.severity(severity_level='NORMAL')
def test_sticky_retry_request_when_sticky_not_found(driver, config):
    driver.set_window_size(1600, 695)
    events_to_check = [
        ('adv_try_open', 1),
        ('adv_demand', 2),
        ('adv_request', 4),
        ('adv_response_empty', 3),
        ('adv_close', 1),
    ]
    pattern = '/app_id=180027/tag=sticky'
    with allure.step('Открытие страницы игры'):
        url_to_go = config.start_url(
            url=config.GAME_BATTLE_ROYALE,
            lang=driver.service_config.default_int_lang,
            params={
                'fakegeo': USA_WASHINGTON_FAKEGEO,
                'gptAdvMock': '{"emptyTimes": 100, "responseTimeMs": 100}',
                'debug-mode': 1,
                **SKIP_GUARD,
                **SKIP_SPLASH_SCREEN_WAIT,
            },
        )
        driver.get(url_to_go)
        GamePage(driver)
    logs = get_metrika_logs(driver)
    with allure.step('Проверяем логи стики рекламы на ожидаемое количество'):
        for log_type, expected_count in events_to_check:
            get_expected_event_counts(
                driver, log_type=log_type, expected_count=expected_count, pattern=pattern, logs=logs
            )


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.severity(severity_level='NORMAL')
@allure.description(test_sticky_adv_refresh_after_new_tab_mapping)
def test_sticky_adv_refresh_after_new_tab(driver, config, final_search_for_adv_error):
    wait_timeout = 35
    expected_event = 'type=adv_show/app_id=180027/tag=sticky'
    params = {'flags': '{"adv_sticky_banner_refresh_interval":30000}'}
    params.update(get_rsya_adv_mocks_dict())
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(url=config.GAME_BATTLE_ROYALE, params=params | SKIP_GUARD))
        game_page = GamePage(driver)
    with allure.step('Проверяем, что отобразилась sticky-реклама'):
        StickyBannerDesktop(driver)
    first_ad_seq_id_value = get_ad_seq_id_adv(driver, in_post_data=expected_event)
    with allure.step('Переключаемся на новую пустую вкладку и обратно на страницу игры'):
        game_page.open_and_switch_to_empty_window()
        time.sleep(wait_timeout)
        game_page.switch_to_window(0)
    with allure.step('Проверяем что стики отображаются и получаем новые события с ad_seq_id'):
        StickyBannerDesktop(driver)
        second_ad_seq_id_value = get_ad_seq_id_adv(driver, in_post_data=expected_event)
        assert (
            second_ad_seq_id_value != first_ad_seq_id_value
        ), f'Ожидали, что значение {second_ad_seq_id_value} будет отличное от {first_ad_seq_id_value}. Но они одинаковые'


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
@allure.description(test_yandex_adv_stcky_refresh_mapping)
@pytest.mark.parametrize(
    'platform, game_id, class_name',
    [
        ('desktop', GAME_HEDGIES_APP_ID, StickyBannerDesktop),
        ('mobile_portrait', GAME_1212_APP_ID, StickyBannerMobile),
        ('mobile_landscape', 192671, StickyBannerMobile),
        ('mobile_landscape', 103860, StickyBannerMobile),
        ('mobile_landscape', GAME_1212_APP_ID, StickyBannerMobile),
    ],
    ids=[
        'desktop_stcky',
        'mobile_portrait_stcky',
        'mobile_landscape_below_stcky',
        'mobile_landscape_above_stcky',
        'mobile_landscape_right_stcky',
    ],
)
def test_yandex_adv_stcky_refresh(driver, config, platform, game_id, class_name, final_search_for_adv_error):
    wait_timeout = 35
    expected_event = f'type=adv_show/app_id={game_id}/tag=sticky'
    params = {'flags': '{"adv_sticky_banner_refresh_interval":30000}'}
    # основной тест на проверку рефреша стики, проверять только без моков
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(game_id=game_id, params=params | SKIP_GUARD))
        GamePage(driver)
    with allure.step('Проверяем, что отобразилась sticky-реклама'):
        sticky_banners = class_name(driver)
        sticky_banners.wait_for_sticky_banners_loaded()
    first_ad_seq_id_value = get_ad_seq_id_adv(driver, in_post_data=expected_event)
    with allure.step(f'Ждем в игре {wait_timeout} секунд'):
        time.sleep(wait_timeout)
    with allure.step('Проверяем что стики отображаются после рефреша'):
        sticky_banners.wait_for_sticky_banners_loaded()
    with allure.step('Получаем новые события с ad_seq_id'):
        second_ad_seq_id_value = get_ad_seq_id_adv(driver, in_post_data=expected_event)
        assert (
            second_ad_seq_id_value != first_ad_seq_id_value
        ), f'Ожидали, что значение {second_ad_seq_id_value} будет отличное от {first_ad_seq_id_value}. Но они одинаковые'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.description(test_metrika_adv_promo_sticky_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_adv_promo_sticky(driver, config):
    pattern = 'type={}/app_id=96751/tag=sticky/.*?/provider=promo/adv_block_id=sticky_promo/'
    events_to_check = ['adv_demand', 'adv_request', 'adv_response', 'adv_show']

    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(url=config.GAME_BUBBLE_HIT, params=NO_ADV_PARAMS))
        GamePage(driver)
    with allure.step('Проверка, что sticky отобразился'):
        StickyBannerDesktop(driver)
        check_multiple_logs_by_regex(driver, pattern=pattern, events_to_check=events_to_check)
