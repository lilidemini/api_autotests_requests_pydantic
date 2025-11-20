import allure
import pytest

from data.clid_gclid import TEST_gCLID
from data.flags import SKIP_GUARD
from data.services_config_data import DEFAULT_SERVICE_LIST, MAIN_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from mapping.clid.gclid_mapping import (
    test_catalog_with_gclid_mapping,
    test_catalog_logs_ad_with_gclid_then_without_gclid_mapping,
    test_catalog_without_gclid_then_app_with_gclid_mapping,
    test_game_logs_with_gclid_then_without_gclid_mapping,
    test_apps_with_different_gclids_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage
from utilities.catalogue.utils import get_catalogue_adv_locator
from utilities.common.local_storage import LocalStorage
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import error_with_attach
from utilities.metrika.request_and_metrika import (
    get_specific_request,
    wait_metrika_request_sent,
    get_only_specific_events_from_metrika_logs,
)
from utilities.partners_ids.gclid_helper import (
    set_custom_gclid_date_from_now,
    get_gclid_object,
    check_gclid_value_is_equal,
    check_gclid_value_is_not_equal,
    get_setup_time,
    check_gclid_is_expected_and_fresh,
    check_gclid_wasnt_dropped_from_page,
)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Открытие каталога без gclid')
@allure.severity(severity_level='NORMAL')
def test_catalog_without_gclid(driver, config):
    driver.get(config.start_url())
    CataloguePage(driver)
    gclid_object = get_gclid_object(driver)
    assert gclid_object is None, 'Нашли объект yandexGames_gclid в local storage'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_catalog_with_gclid_mapping)
@allure.severity(severity_level='CRITICAL')
def test_catalog_with_gclid(driver, config):
    expected_part = 'gclid='
    base_url = ServiceURLBuilder(config).remove_all_query_params().build()
    driver.get(config.start_url(params={'gclid': TEST_gCLID}))
    catalogue_page = CataloguePage(driver)
    with allure.step(f'Проверяем, что {expected_part} не отображается в урле каталога'):
        catalogue_page.wait_url_does_not_include(expected_part, timeout=5)
        assert base_url in driver.current_url, f'Не открыта основная страница каталога: {driver.current_url}'
    check_gclid_is_expected_and_fresh(driver, expected_gclid_value=TEST_gCLID)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_catalog_without_gclid_then_app_with_gclid_mapping)
@allure.severity(severity_level='NORMAL')
def test_catalog_without_gclid_then_app_with_gclid(driver, config):
    driver.get(config.start_url(url=config.MAIN_URL))
    CataloguePage(driver)
    gclid_object = get_gclid_object(driver)
    assert gclid_object is None, 'Нашли объект yandexGames_gclid в local storage'

    driver.get(config.start_url(url=config.GAME_URL_1212, params={'gclid': TEST_gCLID}))
    GamePage(driver)
    check_gclid_is_expected_and_fresh(driver, expected_gclid_value=TEST_gCLID)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Открытие каталога сначала с gclid, а потом без gclid')
@allure.severity(severity_level='NORMAL')
def test_catalog_with_gclid_then_app_without_gclid(driver, config):
    driver.get(config.start_url(params={'gclid': TEST_gCLID}))
    CataloguePage(driver)
    gclid_object = get_gclid_object(driver)
    gclid_setup_time = get_setup_time(gclid_object)
    check_gclid_is_expected_and_fresh(driver, expected_gclid_value=TEST_gCLID)

    driver.get(config.start_url(url=config.GAME_URL_1212))
    GamePage(driver).wait_for_game_to_load()
    gclid_object = get_gclid_object(driver)
    check_gclid_value_is_equal(gclid_object, TEST_gCLID)
    assert gclid_setup_time == get_setup_time(gclid_object), f'Параметр setupTime равен {gclid_setup_time}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Открытие каталога с одним gclid, а потом игры с другим gclid')
@allure.severity(severity_level='NORMAL')
def test_catalog_with_gclid_then_app_with_gclid(driver, config):
    driver.get(config.start_url(params={'gclid': TEST_gCLID}))
    CataloguePage(driver)
    check_gclid_is_expected_and_fresh(driver, expected_gclid_value=TEST_gCLID)

    new_gclid_value = 1
    driver.get(config.start_url(url=config.GAME_URL_1212, params={'gclid': new_gclid_value}))
    GamePage(driver).wait_for_game_to_load()
    check_gclid_is_expected_and_fresh(driver, expected_gclid_value=str(new_gclid_value))


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Открытие игры без gclid, а потом с gclid')
@allure.severity(severity_level='NORMAL')
def test_app_without_gclid_then_app_with_gclid(driver, config):
    driver.get(config.start_url(url=config.GAME_URL_1212))
    GamePage(driver)
    gclid_object = get_gclid_object(driver)
    assert gclid_object is None, f'Ожидали отсутствие gclid, но получили: {gclid_object}'

    driver.get(config.start_url(url=config.GAME_URL_1212, params={'gclid': TEST_gCLID}))
    GamePage(driver).wait_for_game_to_load()
    gclid_obj = get_gclid_object(driver)
    check_gclid_value_is_equal(gclid_obj, TEST_gCLID)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_apps_with_different_gclids_mapping)
@allure.severity(severity_level='NORMAL')
def test_apps_with_different_gclids(driver, config):
    expected_part = 'gclid='
    base_game_url = ServiceURLBuilder(config, url=config.GAME_URL_1212).remove_all_query_params().build()

    driver.get(config.start_url(url=config.GAME_URL_1212, params={'gclid': TEST_gCLID}))
    game_page = GamePage(driver)
    with allure.step(f'Проверяем, что {expected_part} не отображается в урле игры'):
        game_page.wait_url_does_not_include(expected_part, timeout=5)
        assert base_game_url in driver.current_url, f'Не открыта ожидаемая страница игры 1212: {driver.current_url}'

    gclid_object = get_gclid_object(driver)
    gclid_setup_time = get_setup_time(gclid_object)
    check_gclid_is_expected_and_fresh(driver, expected_gclid_value=TEST_gCLID)

    for gclid_value in range(1, 3):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'gclid': gclid_value}))
        GamePage(driver).wait_for_game_to_load()
        gclid_object = get_gclid_object(driver)
        check_gclid_value_is_not_equal(gclid_object, TEST_gCLID)
        assert gclid_setup_time != get_setup_time(gclid_object), f'Параметр setupTime равен {gclid_setup_time}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Открытие каталога с gclid, потом пробуем открыть страницы с пустым значением gclid')
@allure.severity(severity_level='NORMAL')
def test_catalog_with_gclid_then_cannot_drop_gclid_from_pages(driver, config):
    driver.get(config.start_url(params={'gclid': TEST_gCLID}))
    CataloguePage(driver)
    gclid_object = get_gclid_object(driver)
    gclid_setup_time = get_setup_time(gclid_object)
    check_gclid_value_is_equal(gclid_object, TEST_gCLID)

    driver.get(config.start_url())
    CataloguePage(driver)
    gclid_object = get_gclid_object(driver)
    check_gclid_value_is_equal(gclid_object, TEST_gCLID)

    driver.get(config.start_url(params={'gclid': ''}))
    CataloguePage(driver)
    check_gclid_wasnt_dropped_from_page(
        driver, initial_gclid_value=TEST_gCLID, initial_gclid_setup_time=gclid_setup_time
    )

    driver.get(config.start_url(url=config.GAME_URL_1212, params={'gclid': ''}))
    GamePage(driver)
    check_gclid_wasnt_dropped_from_page(
        driver, initial_gclid_value=TEST_gCLID, initial_gclid_setup_time=gclid_setup_time
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Открытие игры с gclid, потом пробуем открыть каталог с пустым значением gclid')
@allure.severity(severity_level='NORMAL')
def test_app_with_gclid_then_cannot_drop_gclid_from_catalog(driver, config):
    driver.get(config.start_url(url=config.GAME_URL_1212, params={'gclid': TEST_gCLID}))
    GamePage(driver)
    gclid_object = get_gclid_object(driver)
    gclid_setup_time = get_setup_time(gclid_object)
    check_gclid_value_is_equal(gclid_object, TEST_gCLID)

    driver.get(config.start_url(params={'gclid': ''}))
    CataloguePage(driver)
    check_gclid_wasnt_dropped_from_page(
        driver, initial_gclid_value=TEST_gCLID, initial_gclid_setup_time=gclid_setup_time
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Открытие каталога с gclid для активного пользователя')
@allure.severity(severity_level='NORMAL')
def test_catalog_with_gclid_for_active_user(driver, config):
    driver.get(config.start_url(url=config.GAME_URL_1212))
    GamePage(driver)
    driver.get(config.start_url(params={'gclid': TEST_gCLID}))
    CataloguePage(driver)
    gclid_obj = get_gclid_object(driver)
    check_gclid_value_is_equal(gclid_obj, TEST_gCLID)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Открытие игры с gclid для активного пользовател')
@allure.severity(severity_level='NORMAL')
def test_app_with_gclid_for_active_user(driver, config):
    driver.get(config.start_url(url=config.GAME_URL_1212))
    GamePage(driver)
    gclid_object = get_gclid_object(driver)
    assert gclid_object is None, f'Ожидали отсутствие gclid, но получили: {gclid_object}'

    driver.get(config.start_url(url=config.GAME_URL_1212, params={'gclid': TEST_gCLID}))
    GamePage(driver)
    gclid_obj = get_gclid_object(driver)
    check_gclid_value_is_equal(gclid_obj, TEST_gCLID)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Отображение gclid в redir логах')
@allure.severity(severity_level='NORMAL')
def test_gclid_clickdaemon_ads_logs(driver, config):
    """This test must be extended to search gclid only in adv_ logs"""
    driver.get(config.start_url(url=config.GAME_URL_1212, params={'gclid': TEST_gCLID}))
    wait_metrika_request_sent(driver, in_post_data=f'gclid={TEST_gCLID}')


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@allure.description(test_catalog_logs_ad_with_gclid_then_without_gclid_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.slow
def test_catalog_logs_ad_with_gclid_then_without_gclid(driver, config):
    with allure.step('Открытие страницы каталога c gclid параметром'):
        driver.get(config.start_url(params={'gclid': TEST_gCLID}))
        CataloguePage(driver)
    with allure.step('Проверка, что в метрику отправлено событие с type=gclid и значением gclid'):
        log = get_specific_request(driver, in_post_data='type=gclid')
        assert f'gclid={TEST_gCLID}' in log.get('postData', ''), error_with_attach(
            f'Ожидаемое значение "gclid={TEST_gCLID}" не было найдено в логе', log
        )

    with allure.step('Открытие страницы каталога без gclid параметра'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    with allure.step('Скролл к рекламному блоку'):
        catalogue_page.scroll_screen_for_ad_block_visible(ad_block_locator=get_catalogue_adv_locator(driver))
    with allure.step('Проверка, что в метрику отправлено событие adv_try_open со значением gclid'):
        log = get_specific_request(driver, in_post_data='adv_try_open')
        assert f'gclid={TEST_gCLID}' in log.get('postData', ''), error_with_attach(
            f'Ожидаемое значение "gclid={TEST_gCLID}" не было найдено в логе adv_try_open', log
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_game_logs_with_gclid_then_without_gclid_mapping)
@allure.severity(severity_level='CRITICAL')
def test_game_logs_with_gclid_then_without_gclid(driver, config):
    with allure.step('Открытие страницы игры c gclid параметром'):
        driver.get(
            config.start_url(
                url=config.GAME_URL_1212, params={'gclid': TEST_gCLID, **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT}
            )
        )
        GamePage(driver)
    with allure.step('Проверка, что в метрику отправлено событие с type=gclid и значением gclid'):
        log = get_specific_request(driver, in_post_data='type=gclid')
        assert f'gclid={TEST_gCLID}' in log.get('postData', ''), error_with_attach(
            f'Ожидаемое значение "gclid={TEST_gCLID}" не было найдено в логе', log
        )

    with allure.step('Открытие страницы игры без gclid параметра'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        GamePage(driver)
    with allure.step('Проверка, что в метрику отправлено событие adv_try_open со значением gclid'):
        log = get_specific_request(driver, in_post_data='adv_try_open')
        assert f'gclid={TEST_gCLID}' in log.get('postData', ''), error_with_attach(
            f'Ожидаемое значение "gclid={TEST_gCLID}" не было найдено в логе adv_try_open', log
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Gclid перестает отправляться в логах после 90 дней')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.slow
def test_gclid_invalidation_after_90_days_in_ads_logs(driver, config):
    expected_adv_event = 'adv_try_open'
    with allure.step('Открытие страницы каталога c gclid параметром'):
        driver.get(config.start_url(params={'gclid': TEST_gCLID}, metrika_debug=True))
        catalogue_page = CataloguePage(driver)
        local_storage = LocalStorage(driver)
        current_gclid_value = get_gclid_object(driver)

    with allure.step('Меняем дату установки gclid на 60 дней назад и проверяем, что он все еще работает'):
        set_custom_gclid_date_from_now(driver, local_storage, current_gclid_value, expected_timedelta=60)
        with allure.step('Скролл для инициализации рекламного блока'):
            catalogue_page.scroll_down()
        with allure.step(f'Проверка, что в метрику отправлено событие {expected_adv_event} со значением gclid'):
            get_specific_request(driver, in_post_data=f'{expected_adv_event}/gclid={TEST_gCLID}')

    with allure.step('Меняем дату gclid на 90 дней назад и проверяем, что он устарел и не отправляется в логах'):
        set_custom_gclid_date_from_now(driver, local_storage, current_gclid_value, expected_timedelta=90)
        with allure.step('Скролл для инициализации рекламного блока'):
            catalogue_page.scroll_down()
        with allure.step(f'Проверка, что в метрику отправлено событие {expected_adv_event} без gclid'):
            log = get_specific_request(driver, in_post_data=expected_adv_event)
            post_data_log = log.get('postData', str())
            result_post_data = ''.join(
                get_only_specific_events_from_metrika_logs(
                    driver, post_data_logs=[post_data_log], in_post_data=expected_adv_event
                )
            )
            assert f'gclid={TEST_gCLID}' not in result_post_data, error_with_attach(
                f'Значение "gclid={TEST_gCLID}" было найдено в логе {expected_adv_event} после изменения '
                f'gclid setupTime на 90 дней назад (gclid устарел и не должен отправляться)',
                log,
                get_gclid_object(driver),
            )
