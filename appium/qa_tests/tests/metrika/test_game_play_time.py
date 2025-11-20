import re
import time

import allure
import pytest

from data.flags import SKIP_GUARD
from data.games import FRONTEND_SERVICE_REDIR_DATA, GAME_1212_APP_ID
from data.langs_domains import DEFAULT_LANGS_WITH_RTL, DEFAULT_LANGS
from data.services_config_data import DISTRIB_SERVICES, MAIN_SERVICES, ServiceNames
from data.testdata import METRIKA_TIME_TARGETS, SKIP_SPLASH_SCREEN_WAIT
from mapping.metrika.game_play_time_mapping import (
    test_metrika_time_in_game_mapping,
    test_metrika_more_than_mapping,
    test_metrika_heartbeat_mapping,
    test_metrika_total_game_time_more_than_mapping,
    test_metrika_search_query_game_page_mapping,
    test_metrika_play_time_event_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage
from utilities.common.utils import error_with_attach
from utilities.metrika.request_and_metrika import (
    wait_metrika_request_sent,
    get_metrika_logs,
    get_requests_by_post_data,
    get_only_specific_events_from_metrika_logs,
    convert_logs_data,
    get_one_specific_post_data_event,
    wait_for_metrika_script_loaded,
    extract_param_from_hash,
)
from utilities.metrika.utils import get_request_and_check_site_info


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_time_in_game_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
@pytest.mark.slow
def test_metrika_time_in_game(driver, config, platform, opened_game_skip_guard_default_lang):
    logs = get_metrika_logs(driver)
    for target in METRIKA_TIME_TARGETS:
        wait_metrika_request_sent(driver, target, logs=logs)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_heartbeat_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_heartbeat(driver, lang, config, platform):
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, game_id=272932, metrika_debug=True))
    wait_metrika_request_sent(driver, in_post_data='play_heartbeat')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_more_than_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_more_than(driver, config, lang, platform, opened_1212_game_with_guard):
    wait_metrika_request_sent(driver, 'more_than')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.severity(severity_level='NORMAL')
@allure.description(test_metrika_total_game_time_more_than_mapping)
@pytest.mark.slow
def test_metrika_total_game_time_more_than(driver, config):
    time_marks = ['0.25', '0.5']
    expected_pattern = 'metrika/tag_turbo.js'
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
                metrika_debug=True,
                params=SKIP_SPLASH_SCREEN_WAIT | SKIP_GUARD,
            )
        )
        GamePage(driver)
    wait_for_metrika_script_loaded(driver, expected_pattern)
    for time_mark in time_marks:
        pattern = f'total_game_time_more_than_{time_mark}'
        get_request_and_check_site_info(driver, in_url=pattern)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_metrika_search_query_game_page_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.slow
def test_metrika_search_query_game_page(driver, config, lang, final_search_for_adv_error):
    expected_log = 'search_query=привет'
    expected_type = 'play_heartbeat'
    with allure.step('Открытие каталога'):
        driver.get(config.start_url(lang=lang))
        catalogue_page = CataloguePage(driver)
    catalogue_page.search_games('привет')
    catalogue_page.open_random_game()
    catalogue_page.switch_to_window(-1)
    with allure.step('Инициализация страницы игры'):
        game_page = GamePage(driver)
    extract_param_from_hash(driver, 'search_query')
    # тут гард оставлен, так как открываем рандомную игру из каталога
    game_page.close_guard_dialogue()
    request_logs = get_requests_by_post_data(driver, in_post_data=expected_type)
    filtered_logs = get_only_specific_events_from_metrika_logs(
        driver,
        post_data_logs=request_logs,
        in_post_data=expected_type,
    )
    with allure.step(f'Проверяем наличие лога "{expected_log}" в отфильтрованных по play_heartbeat событиях'):
        assert any(expected_log in log for log in filtered_logs), f'Не найдено ни одного события "{expected_log}"'


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description('Наличие полей из redir-data в полях play_heartbeat')
@allure.severity(severity_level='NORMAL')
def test_metrika_check_redir_data_in_playheartbeat(driver, config, open_random_game_from_catalogue):
    event_for_check = 'play_heartbeat'
    redir_data = extract_param_from_hash(driver, 'redir-data')
    with allure.step('Проверяем, что в урле есть redir-data'):
        assert redir_data, (
            f'В урле отсутствует redir-data или у него нет полей(параметров). Проверьте урл на наличие redir-data '
            f'вручную. Текущий урл - "{driver.current_url}"'
        )
    with allure.step(f'Вынимаем из логов "{event_for_check}"'):
        filtered_log = get_one_specific_post_data_event(driver, in_post_data=event_for_check)
        converted_log = convert_logs_data(filtered_log)
    with allure.step(f'Проверяем, что поля из redir-data в урле есть в среди полей в логе события "{event_for_check}"'):
        missing_props = [
            key
            for key in redir_data.keys()
            if key not in converted_log and key not in FRONTEND_SERVICE_REDIR_DATA
            # В этот список будут сложены все ключи, которые были в урле в redir-data, но при этом они
            # не прокинулись в play_heartbeat
        ]
        empty_values = {
            key: value
            for key, value in redir_data.items()
            if value is None or value == ''
            # В этот словарь будут сложены все ключи и значения, если значения оказались пустыми.
            # Формат словаря выбран для наглядности
        }
    with allure.step(f'Проверяем, что в "{event_for_check}" есть все поля из redir-data'):
        assert (
            not missing_props
        ), f'В "{event_for_check}" не найдены некоторые поля, пропущенные поля - "{missing_props}"'
    with allure.step('Проверяем, что в redir-data нет пустых значений'):
        assert not empty_values, f'В redir-data нашлись пустые значения у этих полей - "{empty_values}"'
    with allure.step(f'Проверяем, что http_ref нет среди полей лога "{event_for_check}"'):
        assert (
            'http_ref' not in converted_log.keys()
        ), f'http_ref найден среди полей "{event_for_check}", его там не должно быть'


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
@allure.description(test_metrika_play_time_event_mapping)
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
def test_metrika_play_time_event(driver, config, opened_game_skip_guard_default_lang):
    expected_request = 'api/external/catalogue/v3/play-time'
    wait_time = 10
    wait_between_tabs = 2
    with allure.step(f'"Играем" {wait_time} секунд'):
        opened_game_skip_guard_default_lang.wait_for_game_to_load()
        opened_game_skip_guard_default_lang.game_frame.click()
        time.sleep(wait_time)
    with allure.step('Переход на другую вкладку и возвращение на вкладку с игрой'):
        opened_game_skip_guard_default_lang.open_and_switch_to_empty_window()
        opened_game_skip_guard_default_lang.switch_to_window(0)
        time.sleep(wait_between_tabs)  # additional stability wait after comeback
    with allure.step(f'Получение и проверка ответа "{expected_request}" c числовым значением'):
        play_time = opened_game_skip_guard_default_lang.get_last_play_time_response(expected_request)
        assert play_time > 0, f'Последний ответ {expected_request} должен содержать play_time больше нуля'
    with allure.step('Открытие другой игры'):
        driver.get(config.start_url(game_id=GAME_1212_APP_ID, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
        game_page.wait_for_game_to_load()
    with allure.step(f'"Играем" {wait_time} секунд'):
        time.sleep(wait_time)
    game_page.open_and_switch_to_empty_window()
    with allure.step('Возвращение обратно на страницу игры'):
        game_page.switch_to_window(0)
        time.sleep(wait_between_tabs)  # additional stability wait after comeback
    with allure.step(f'Получение и проверка ответа "{expected_request}" c числовым значением'):
        last_play_time = game_page.get_last_play_time_response(expected_request)
        assert last_play_time >= play_time, (
            f'Последний ответ {expected_request} в новой игре ("{last_play_time}") должен '
            f'содержать play_time не меньше предыдущего ответа ("{play_time}")'
        )


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Проверка полей в логах play_heartbeat')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_metrika_check_play_heartbeat_fields(driver, config, lang):
    pattern = 'type=play_heartbeat'
    platform = 'desktop'
    fields_to_check = [
        'app_id',
        'block',
        'block_index',
        'card',
        'sum_time',
        'col',
        'page',
        'wrapper',
        'request_id',
        'extra_bits',
        'bundle',
        'device_type',
        'guard',
        'HTTP_REFERER',
    ]
    with allure.step(f'Открываем игру и вынимаем из логов событие "{pattern}"'):
        driver.get(config.start_url(lang=lang, metrika_debug=True))
        catalogue_page = CataloguePage(driver)
        catalogue_page.open_random_game()
        catalogue_page.switch_to_window(-1)
    with allure.step(f'Ожидание лога с паттерном {pattern}'):
        request_logs = get_requests_by_post_data(driver, in_post_data=pattern)
        filtered_logs = get_only_specific_events_from_metrika_logs(
            driver, post_data_logs=request_logs, in_post_data=pattern
        )
        assert filtered_logs, f'Лог {pattern} не был найден в запросах.'
    with allure.step(f'Проверка, что в найденном логе есть поля {fields_to_check} и они не пустые'):
        for field in fields_to_check:
            if field == 'device_type':
                match = re.search(rf'/{field}={platform}', filtered_logs[0])
            else:
                match = re.search(rf'/{field}=[^/]+', filtered_logs[0])
            assert match, error_with_attach(f'Поле "{field}" отсутствует в логе или оно пустое', filtered_logs)
