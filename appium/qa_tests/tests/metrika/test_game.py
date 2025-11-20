import json
import time

import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.flags import SKIP_GUARD
from data.games import (
    GAME_1212_APP_ID,
    GAME_V2_SDK,
    GAME_SDK_LOADER,
    GAME_HEDGIES_APP_ID,
)
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import ServiceNames, MAIN_SERVICES
from data.testdata import APP_LOADED_METRIKA_EVENTS, SKIP_SPLASH_SCREEN_WAIT
from locators.app_page_locators import AppPageLocators
from locators.game_page_locators import SimilarGamesLocators
from mapping.metrika.game_mapping import (
    test_1212_tags_send_metrika_mapping,
    test_metrika_loading_events_mapping,
    test_metrika_play_page_event_mapping,
    test_metrika_game_started_event_mapping,
    test_metrika_sdk_stats_mapping,
)
from pages.game_pages import (
    GamePage,
    GamesSimilarGames,
)
from utilities.common.url_builder import ServiceURLBuilder
from utilities.metrika.request_and_metrika import (
    wait_metrika_request_sent,
    get_metrika_logs,
    get_specific_request,
    check_multiple_logs_by_regex,
    get_one_specific_post_data_event,
)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_1212_tags_send_metrika_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
def test_1212_tags_send_metrika(driver, config, opened_game_skip_guard_default_lang):
    opened_game_skip_guard_default_lang.click_header_game_title_button()
    with allure.step('Получение списка тегов на странице инфо'):
        opened_game_skip_guard_default_lang.scroll_to_see(AppPageLocators.GAME_PAGE_TAG)
        tag = opened_game_skip_guard_default_lang.get_visible_elements(AppPageLocators.GAME_PAGE_TAG)
    with allure.step('Сбор логов в список'):
        for i in range(len(tag)):
            test_logs = []  # определяю переменную (список), куда будут занесены логи в рамках данного теста
            tag[i].click()
            driver.switch_to.window(driver.window_handles[1])  # фокус на этой вкладке, чтобы мы могли её закрыть
            driver.close()  # закрытие вкладки, открывшейся после нажатия на тэг
            driver.switch_to.window(
                driver.window_handles[0]
            )  # возвращаем фокус на первую вкладку, чтобы смотреть там метрику
    test_logs = get_metrika_logs(driver, logs=test_logs)  # заполняю список полученными логами в первой вкладке
    wait_metrika_request_sent(driver, logs=test_logs, in_post_data="tag")  # ищу нужный нам лог в списке test_logs


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_game_started_event_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_game_started_event(driver, config):
    metrika_event = f'type=game_started/app_id={GAME_1212_APP_ID}'
    with allure.step('Открытие страницы с игрой'):
        driver.get(config.start_url(game_id=GAME_1212_APP_ID, params=SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)
    game_page.open_and_switch_to_empty_window()
    with allure.step('Возвращение на вкладку с игрой'):
        game_page.switch_to_window(0)
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_loading_events_mapping)
@pytest.mark.parametrize('is_dist_app_page', [True, False])
@allure.severity(severity_level='NORMAL')
def test_metrika_loading_events(driver, config, is_dist_app_page):
    loading_events = [
        'loading_api_iframe_added',
        'loading_api_iframe_resources_loaded',
        'loading_api_script_init',
        'loading_api_game_init',
    ]
    url = config.DIST_APP_DISTRIBUTION_GAME if is_dist_app_page else config.AD_CHECK_GAME_URL_OM_NOM_RUN
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(url=url, params=SKIP_SPLASH_SCREEN_WAIT))
        GamePage(driver)
    check_multiple_logs_by_regex(driver, pattern='type={}', events_to_check=loading_events)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
@allure.description('Проверка отправки событий gh_healthTracker загрузки игр')
def test_metrika_app_loaded_events(driver, lang, config, opened_game):
    metrika_event = 'gh_app_close'
    if lang == 'ru' or driver.games_service == ServiceNames.PLAYHOP:  # в RU и Playhop site-info в postData
        extract_key = 'postData'
    else:
        extract_key = 'url'

    with allure.step('Загрузка логов метрик после открытия игры'):
        logs = get_metrika_logs(driver)
        app_loaded_requests = [
            get_specific_request(driver, logs=logs, in_post_data=req, in_url=req) for req in APP_LOADED_METRIKA_EVENTS
        ]
    with allure.step('Переход на главную каталога из игры'):
        driver.get(config.start_url())
    with allure.step(f'Поиск метрики "{metrika_event}" в логах'):
        app_loaded_requests.append(get_specific_request(driver, in_post_data=metrika_event, in_url=metrika_event))
    with allure.step('Проверка совпадения значений gameSessionId'):
        game_session_ids = set()
        for request in app_loaded_requests:
            site_info = request[extract_key].split('site-info=')[1]
            site_info_as_dict = json.loads(site_info)
            game_session_ids.add(site_info_as_dict['gameSessionUID'])
        assert (
            len(game_session_ids) == 1
        ), 'На событиях healthTracker внутри одной сессии появились разные gameSessionId!'


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_play_page_event_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_play_page_event(driver, config):
    metrika_event = '{"borrowParams":{"playPage'
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(game_id=96751, params=SKIP_SPLASH_SCREEN_WAIT | SKIP_GUARD, metrika_debug=True))
    logs = get_metrika_logs(driver)  # collect initial logs
    with allure.step('Инициализация страницы игры'):
        GamePage(driver)
    wait_metrika_request_sent(driver, logs=logs, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description('Отправка метрики type={sdk_type}')
@pytest.mark.parametrize('is_dist_app_page', [True, False])
@pytest.mark.slow
@allure.severity(severity_level='NORMAL')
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
def test_metrika_sdk(driver, config, game_id, sdk_type, is_dist_app_page):
    with allure.step(f'Открываем игру с {sdk_type}'):
        driver.get(ServiceURLBuilder(config).set_game_path(game_id, is_dist_app=is_dist_app_page).build())
        game_page = GamePage(driver)
    if not is_dist_app_page:
        # гард оставлен специально для того чтобы случайно не пропустили скрытие без диста-апа
        game_page.close_guard_dialogue()
    wait_metrika_request_sent(driver, in_post_data=f'type={sdk_type}')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Проверка отправки события play_similar_games c action=close')
@allure.severity(severity_level='CRITICAL')
def test_similar_games_close_button_metrika(driver, config, lang, opened_game_skip_guard):
    expected_game_id = GAME_HEDGIES_APP_ID
    metrika_event = '{"play_similar_games":{"action":"closed","appId":"%s"}}' % expected_game_id

    opened_game_skip_guard.wait_for_game_to_load()
    with allure.step('Закрываем плашку с похожими'):
        similar_games_obj = GamesSimilarGames(driver)
        close_button = similar_games_obj.element_clickable(SimilarGamesLocators.SIMILAR_GAMES_CLOSE_BUTTON)
        close_button.click()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_sdk_stats_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
@pytest.mark.slow
def test_metrika_sdk_stats(driver, config, opened_game_skip_guard_default_lang):
    metrika_event = 'type=sdk-stats'
    time.sleep(60)
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description('Отправка метрик type=dau, type=clid, type=visit')
@allure.severity(severity_level='CRITICAL')
def test_metrika_game_visited_clickdaemon_events(driver, config):
    metrika_events_wout_http_referer = ['type=dau', 'type=clid']
    log_with_empty_http_referer = 'type=visit'
    http_referer_attr = 'HTTP_REFERER='
    with allure.step('Открываем страницу игры по прямой ссылке (без внешних переходов)'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'clid': '12345'}))
        GamePage(driver)
    logs = get_metrika_logs(driver)
    with allure.step(f'Проверяем, что в логах "{log_with_empty_http_referer}" пустое значение {http_referer_attr}'):
        soft = SoftAsserts()
        visit_log = get_one_specific_post_data_event(driver, in_post_data=log_with_empty_http_referer, logs=logs)
        soft.assert_in(
            f'/{http_referer_attr}/',
            visit_log,
            message=f'Не нашли пустое значение {http_referer_attr} в {log_with_empty_http_referer} логе: {visit_log}',
        )
    with allure.step(f'Проверяем, что в логах "{metrika_events_wout_http_referer}" нет {http_referer_attr}'):
        for event in metrika_events_wout_http_referer:
            event_log = get_one_specific_post_data_event(driver, in_post_data=event, logs=logs)
            soft.assert_not_in(
                http_referer_attr, event_log, message=f'Нашли {http_referer_attr} в {event} логе: {event_log}'
            )
        soft.assert_all()
