import time

import allure
import pytest

from data.browser_names import OldBrowserNames
from data.clid_gclid import CLID, CLID_SESSION_LOG, CLID_SERVER_LOG, SET_CLID_DATA
from data.flags import SKIP_GUARD
from data.games import GAME_1212_APP_ID
from data.services_config_data import DEFAULT_SERVICE_LIST
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from mapping.clid.clid_mapping import (
    test_catalog_with_clid_mapping,
    test_catalog_with_clid_then_app_with_clid_mapping,
    test_apps_with_different_clids_mapping,
    test_app_with_clid_then_drop_clid_from_catalog_mapping,
    test_app_with_clid_for_active_user_mapping,
    test_clid_partner_stat_id_event_mapping,
    test_clid_cleaned_from_url_in_catalog_mapping,
    test_clid_cleaned_from_url_in_game_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage
from utilities.common.skip_testing_entity import skip_test_by_env, skip_test_for_specific_old_browsers
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import error_with_attach
from utilities.metrika.request_and_metrika import (
    get_specific_request,
    get_specific_console_log,
    get_console_logs,
    wait_metrika_request_sent,
)
from utilities.partners_ids.clid_methods import (
    get_clid_object,
    check_clid_value_is_equal,
    setup_time,
    is_fresh_setup_time,
)

COMMON_MESSAGE_MSEDGE = 'Не работает логирование на старом Edge - требуется msedgedriver'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка каталога без клида')
@allure.severity(severity_level='CRITICAL')
def test_catalog_without_clid(driver, config):
    base_url = ServiceURLBuilder(config).remove_all_query_params().build()
    with allure.step('Открываем страницу каталога'):
        driver.get(config.start_url())
        CataloguePage(driver)
    clid_object = get_clid_object(driver)
    with allure.step('Проверка каталога без клида'):
        assert clid_object is None, 'Нашли объект yandexGames_clid в local storage'
        assert base_url in driver.current_url, f'Не открыта основная страница каталога: {driver.current_url}'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_catalog_with_clid_mapping)
@allure.severity(severity_level='CRITICAL')
def test_catalog_with_clid(driver, config, check_for_successful_session_prep):
    base_url = ServiceURLBuilder(config).remove_all_query_params().build()
    with allure.step('Открываем страницу каталога с клидом'):
        driver.get(config.start_url(params={'clid': CLID}))
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_balance_loaded()  # для ожидания загрузки страницы (готовности local storage)
    clid_object = get_clid_object(driver)
    check_clid_value_is_equal(clid_object, CLID)
    with allure.step('Проверка каталога с клидом'):
        assert is_fresh_setup_time(clid_object), 'Время перезаписи клида слишком большое, надо проверить setupTime'
        assert base_url in driver.current_url, f'Не открыта основная страница каталога: {driver.current_url}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка записи clid при открытии каталога без clid, затем игры с clid')
@allure.severity(severity_level='CRITICAL')
def test_catalog_without_clid_then_app_with_clid(driver, config):
    if config.INT_SERVICE:
        skip_test_by_env(config, ['games-test', 'prestable'], reason='Не работает на тестинге и престейбле')
    base_url = ServiceURLBuilder(config).remove_all_query_params().build()
    base_game_url = ServiceURLBuilder(config, url=config.GAME_URL_1212).remove_all_query_params().build()

    with allure.step('Открываем страницу каталога'):
        driver.get(config.start_url())
        CataloguePage(driver)
    clid_object = get_clid_object(driver)
    with allure.step('Проверка записи clid при открытии каталога без clid'):
        assert clid_object is None, 'Нашли объект yandexGames_clid в local storage'
        assert base_url in driver.current_url, f'Не открыта основная страница каталога: {driver.current_url}'
        time.sleep(3.5)
    with allure.step('Проверка записи clid в игре с clid'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'clid': CLID}))
        GamePage(driver)
        clid_object = get_clid_object(driver)
        assert (
            clid_object is None
        ), 'Нашли объект yandexGames_clid в local storage после повторного открытия страницы в сессии начатой без клида'
        assert base_game_url in driver.current_url, f'Не открыта ожидаемая страница игры 1212: {driver.current_url}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка записи clid при открытии каталога с clid, затем игры без clid')
@allure.severity(severity_level='CRITICAL')
def test_catalog_with_clid_then_app_without_clid(driver, config, check_for_successful_session_prep):
    with allure.step('Открываем страницу каталога с клидом'):
        driver.get(config.start_url(params={'clid': CLID}))
        CataloguePage(driver)
    clid_object = get_clid_object(driver)
    clid_setup_time = setup_time(clid_object)
    check_clid_value_is_equal(clid_object, CLID)
    with allure.step('Проверка записи clid при открытии каталога с clid'):
        assert is_fresh_setup_time(clid_object), 'Время перезаписи клида слишком большое, надо проверить setupTime'
    with allure.step('Открытие игры без клида'):
        driver.get(config.start_url(url=config.GAME_URL_1212))
        GamePage(driver)
    clid_object = get_clid_object(driver)
    check_clid_value_is_equal(clid_object, CLID)
    with allure.step('Проверка записи clid в игре'):
        assert clid_setup_time == setup_time(clid_object), f'Параметр setupTime не равен {clid_setup_time}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_catalog_with_clid_then_app_with_clid_mapping)
@allure.severity(severity_level='CRITICAL')
def test_catalog_with_clid_then_app_with_clid(driver, config, check_for_successful_session_prep):
    if config.INT_SERVICE:
        skip_test_by_env(config, ['games-test', 'prestable'], reason='Не работает на тестинге и престейбле')

    with allure.step('Открываем страницу каталога с клидом'):
        driver.get(config.start_url(params={'clid': CLID}))
        CataloguePage(driver)
    clid_object = get_clid_object(driver)
    with allure.step('Проверка записи clid при открытии каталога с clid'):
        assert is_fresh_setup_time(clid_object), 'Время перезаписи клида слишком большое, надо проверить setupTime'
    with allure.step('Открытие игры с clid 1'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'clid': 1}))
        GamePage(driver)
    clid_object = get_clid_object(driver)
    check_clid_value_is_equal(clid_object, CLID)
    with allure.step('Проверка записи clid в игре'):
        assert is_fresh_setup_time(clid_object), 'Время перезаписи клида слишком большое, надо проверить setupTime'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Tests open app without clid then app with clid')
@allure.severity(severity_level='CRITICAL')
def test_app_without_clid_then_app_with_clid(driver, config):
    if config.INT_SERVICE:
        skip_test_by_env(config, ['games-test', 'prestable'], reason='Не работает на тестинге и престейбле')

    with allure.step('Открываем страницу с игрой "1212" без параметра clid в URL'):
        driver.get(config.start_url(url=config.GAME_URL_1212))
        GamePage(driver)
    with allure.step('Проверяем, что у пользователя не прописан clid в local storage'):
        assert get_clid_object(driver) is None, 'У пользователя уже прописан параметр clid от партнера'
    time.sleep(3.5)  # Ждём пока данные пользователя прорастут на бэк и юзер станет активным.
    with allure.step('Открываем игру "1212" c параметром clid в URL'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'clid': CLID}))
        GamePage(driver)
    with allure.step('Проверяем, что для пользователься не прописался clid в local storage'):
        assert get_clid_object(driver) is None, 'Пользователю прописался параметр clid'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_apps_with_different_clids_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'game_id, clid_param', [(GAME_1212_APP_ID, 1), (96956, 2)], ids=['same_game', 'different_games']
)
def test_apps_with_different_clids(driver, config, check_for_successful_session_prep, game_id, clid_param):
    if config.INT_SERVICE:
        skip_test_by_env(config, ['games-test', 'prestable'], reason='Не работает на тестинге и престейбле')

    with allure.step(f'Открываем страницу игры с клидом {CLID}'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'clid': CLID}))
        GamePage(driver)
    clid_object = get_clid_object(driver)
    clid_setup_time = setup_time(clid_object)
    check_clid_value_is_equal(clid_object, CLID)
    with allure.step('Проверка записи clid в игре'):
        assert is_fresh_setup_time(clid_object), 'Время перезаписи клида слишком большое, надо проверить setupTime'
        assert (
            config.GAME_URL_1212 in driver.current_url
        ), f'Не открыта ожидаемая страница игры 1212: {driver.current_url}'

    with allure.step(f'Открываем страницу игры {game_id} с clid {clid_param}'):
        driver.get(config.start_url(game_id=game_id, params={'clid': clid_param}))
        GamePage(driver)
    clid_object = get_clid_object(driver)
    check_clid_value_is_equal(clid_object, CLID)
    with allure.step('Проверка записи clid в игре'):
        assert clid_setup_time == setup_time(clid_object), f'Параметр setupTime не равен {clid_setup_time}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Tests open catalog page with clid then drop clid from catalog')
@allure.severity(severity_level='CRITICAL')
def test_catalog_with_clid_then_drop_clid_from_catalog(driver, config, check_for_successful_session_prep):
    with allure.step(f'Открываем страницу каталога с играми и параметром clid={CLID} в URL'):
        driver.get(config.start_url(params={'clid': CLID}))
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_balance_loaded()  # для ожидания загрузки страницы (готовности local storage)
    with allure.step('Проверяем, что параметр clid прописался в local storage'):
        clid_object = get_clid_object(driver)
        clid_setup_time = setup_time(clid_object)
        check_clid_value_is_equal(clid_object, CLID)
    with allure.step(
        'Открываем страницу каталога с играми без параметра clid в URL и проверяем, что значение clid  не изменилось',
    ):
        driver.get(config.start_url())
        CataloguePage(driver)
    clid_object = get_clid_object(driver)
    check_clid_value_is_equal(clid_object, CLID)
    time.sleep(3.5)  # Ждём пока данные пользователя прорастут на бэк и юзер станет активным.
    with allure.step('Открываем страницу с игрой "1212" и пустым параметром clid в url'):
        driver.get(config.start_url(params={'clid': ''}))
        CataloguePage(driver)
    clid_object = get_clid_object(driver)
    check_clid_value_is_equal(clid_object, '')
    with allure.step('Проверка записи clid в игре'):
        assert clid_setup_time != setup_time(clid_object), f'Параметр setupTime равен {clid_setup_time}'
        assert is_fresh_setup_time(clid_object), 'Параметр setupTime не обновился'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Tests open catalog page with clid then drop clid from app')
@allure.severity(severity_level='CRITICAL')
def test_catalog_with_clid_then_drop_clid_from_app(driver, config, check_for_successful_session_prep):
    with allure.step(f'Открываем страницу каталога с играми и параметром clid={CLID} в URL'):
        driver.get(config.start_url(params={'clid': CLID}))
        CataloguePage(driver)
    clid_object = get_clid_object(driver)
    clid_setup_time = setup_time(clid_object)
    check_clid_value_is_equal(clid_object, CLID)
    with allure.step('Открываем страницу с игрой "1212" и пустым параметром clid в url'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'clid': ''}))
        GamePage(driver)
    clid_object = get_clid_object(driver)
    check_clid_value_is_equal(clid_object, '')
    with allure.step('Проверяем параметр setupTime'):
        assert clid_setup_time != setup_time(clid_object), f'Параметр setupTime равен {clid_setup_time}'
        assert is_fresh_setup_time(clid_object), 'Параметр setupTime не обновился'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_app_with_clid_then_drop_clid_from_catalog_mapping)
@allure.severity(severity_level='CRITICAL')
def test_app_with_clid_then_drop_clid_from_catalog(driver, config, check_for_successful_session_prep):
    base_url = ServiceURLBuilder(config).remove_all_query_params().build()

    with allure.step('Открываем страницу игры "1212" c клидом'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'clid': CLID}))
        GamePage(driver)
    with allure.step(f'Проверяем, что clid - {CLID} прописался в Local Storage'):
        clid_object = get_clid_object(driver)
        clid_setup_time = setup_time(clid_object)
        check_clid_value_is_equal(clid_object, CLID)
        assert base_url in driver.current_url, f'URL текущей страницы {driver.current_url} не содержит {base_url}'
    with allure.step('Прокидываем пустой параметр clid в Local Storage'):
        driver.get(config.start_url(params={'clid': ''}))
        CataloguePage(driver)
    clid_object = get_clid_object(driver)
    check_clid_value_is_equal(clid_object, '')
    with allure.step('Проверяем параметр setupTime'):
        assert clid_setup_time != setup_time(clid_object), f'Параметр setupTime равен {clid_setup_time}'
        assert is_fresh_setup_time(clid_object), 'Параметр setupTime не обновился'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Tests open catalog page with clid for active user')
@allure.severity(severity_level='CRITICAL')
def test_catalog_with_clid_for_active_user(driver, config):
    base_url = ServiceURLBuilder(config).remove_all_query_params().build()
    with allure.step(
        'Открываем страницу с игрой 1212 и проверяем, что у данного юзера нет параметра clid (его не привел партнер)'
    ):
        driver.get(config.start_url(url=config.GAME_URL_1212))
        GamePage(driver)
    time.sleep(3.5)  # Ждём пока данные пользователя прорастут на бэк и юзер станет активным.
    with allure.step('Открываем страницу каталога игр с параметром clid в URL'):
        driver.get(config.start_url(params={'clid': CLID}))
        CataloguePage(driver)
    with allure.step(
        'Добавляем в url игры clid и проверяем, что clid не записался в Local Storage для активного юзера',
    ):
        assert get_clid_object(driver) is None, f'Пользователю прописался параметр clid со значением {CLID}'
        assert base_url in driver.current_url, f'URL текущей страницы {driver.current_url} не содержит {base_url}'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_app_with_clid_for_active_user_mapping)
@allure.severity(severity_level='CRITICAL')
def test_app_with_clid_for_active_user(driver, config):
    if config.INT_SERVICE:
        skip_test_by_env(config, ['games-test', 'prestable'], reason='Не работает на тестинге и престейбле')

    with allure.step(
        'Открываем страницу с игрой 1212 и проверяем, что у данного юзера нет параметра clid (его не привел партнер)'
    ):
        driver.get(config.start_url(url=config.GAME_URL_1212))
        GamePage(driver)
        assert get_clid_object(driver) is None, 'У пользователя уже прописан параметр clid от партнера'
    time.sleep(3.5)  # Ждём пока данные пользователя прорастут на бэк и юзер станет активным.
    with allure.step(
        'Добавляем в url игры clid и проверяем, что clid не записался в Local Storage для активного юзера'
    ):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'clid': CLID}))
        GamePage(driver)
        assert get_clid_object(driver) is None, 'параметр сlid прописался в Local Storage для активного юзера'
    with allure.step('Доп. проверка: во время теста не произошел редирект и мы все время были на странице игры'):
        assert config.GAME_URL_1212 in driver.current_url, (
            f'url протестированной страницы {driver.current_url} не содержит url игры {config.GAME_URL_1212}',
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_clid_partner_stat_id_event_mapping)
@allure.severity(severity_level='NORMAL')
def test_clid_partner_stat_id_event(driver, config, check_for_successful_session_prep):
    expected_clid = '61431485'
    with allure.step(f'Открытие страницы каталога с параметром клида "{expected_clid}"'):
        driver.get(
            config.start_url(
                url=config.MAIN_URL, params={'clid': expected_clid, **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT}
            )
        )
        catalogue_page = CataloguePage(driver)
    with allure.step('Открытие страницы с игрой в новой вкладке по клику на карточку игры'):
        catalogue_page.get_game_cards()[0].click()
        driver.switch_to.window(driver.window_handles[1])
        GamePage(driver)
    clid_object = get_clid_object(driver)
    check_clid_value_is_equal(clid_object, expected_clid)
    with allure.step('Получение запроса ads/meta из логов и проверка partner-stat-id в нем'):
        log = get_specific_request(driver, in_url='ads/meta')
        assert f'partner-stat-id={expected_clid}' in log['url'], error_with_attach(
            f'Ожидаемое значение "partner-stat-id={expected_clid}" не было найдено в логе', log
        )


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_clid_cleaned_from_url_in_catalog_mapping)
@allure.severity(severity_level='NORMAL')
def test_clid_cleaned_from_url_in_catalog(driver, config, check_for_successful_session_prep):
    with allure.step(f'Открываем страницу каталога с играми и параметром clid={CLID} в URL'):
        driver.get(config.start_url(params={'clid': CLID}))
        catalogue_page = CataloguePage(driver)
    expected_part = 'clid='
    with allure.step(f'Проверка, что параметра {expected_part} больше нет в урле'):
        catalogue_page.wait_url_does_not_include(expected_part, timeout=5)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_clid_cleaned_from_url_in_game_mapping)
@allure.severity(severity_level='NORMAL')
def test_clid_cleaned_from_url_in_game(driver, config, check_for_successful_session_prep):
    with allure.step('Открываем страницу игры "1212" c клидом'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'clid': CLID}))
        game_page = GamePage(driver)
    expected_part = 'clid='
    with allure.step(f'Проверка, что параметра {expected_part} больше нет в урле'):
        game_page.wait_url_does_not_include(expected_part, timeout=5)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('get_partner_clid', [CLID_SERVER_LOG, CLID_SESSION_LOG])
@allure.description('Проверка события get partner clid  в каталоге')
@allure.severity(severity_level='NORMAL')
def test_clid_get_partner_clid_catalogue(driver, get_partner_clid, config, check_for_successful_session_prep):
    skip_test_for_specific_old_browsers(driver, browser_name=OldBrowserNames.EDGE, message=COMMON_MESSAGE_MSEDGE)
    with allure.step('Открываем страницу каталога с клидом'):
        driver.get(config.start_url(url=config.MAIN_URL, params={'clid': CLID, 'debug-mode': 1}))
        CataloguePage(driver)
    get_specific_console_log(driver, get_partner_clid)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('get_partner_clid', [CLID_SERVER_LOG, CLID_SESSION_LOG])
@allure.description('Проверка события get partner clid в игре')
@allure.severity(severity_level='NORMAL')
def test_clid_get_partner_clid_from_server_game(driver, get_partner_clid, config, check_for_successful_session_prep):
    skip_test_for_specific_old_browsers(driver, browser_name=OldBrowserNames.EDGE, message=COMMON_MESSAGE_MSEDGE)
    with allure.step('Открываем страницу игры с клидом'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'clid': CLID, 'debug-mode': 1}))
        GamePage(driver)
    get_specific_console_log(driver, get_partner_clid)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка событий set partner clid с разными клидами')
@allure.severity(severity_level='NORMAL')
def test_clid_get_partner_with_different_clids(driver, config, check_for_successful_session_prep):
    different_clid = '54321'
    set_different_clid_data = f'set new partner clid: {different_clid}'

    skip_test_for_specific_old_browsers(driver, browser_name=OldBrowserNames.EDGE, message=COMMON_MESSAGE_MSEDGE)
    with allure.step('Открываем страницу игры с одним клидом'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'clid': different_clid, 'debug-mode': 1}))
        GamePage(driver)
    with allure.step('Открываем страницу игры с другим клидом'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'clid': CLID, 'debug-mode': 1}))
        GamePage(driver)
    with allure.step(f'Ожидаем событие {SET_CLID_DATA}'):
        logs = get_console_logs(driver)
        get_specific_console_log(driver, expected_log=set_different_clid_data, logs=logs)
        get_specific_console_log(driver, expected_log=SET_CLID_DATA, logs=logs)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка что в ручке player/data присутствует referrerClid')
@allure.severity(severity_level='NORMAL')
def test_clid_check_player_data_referrer_clid(driver, config):
    clid = 123456
    with allure.step('Переходим на страницу игры с клидом'):
        driver.get(
            config.start_url(url=config.GAME_BUBBLE_HIT, params={'clid': clid, **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT})
        )
        GamePage(driver)
    wait_metrika_request_sent(driver, in_url=f'player/data?app-id=96751&referrerClid={clid}')
