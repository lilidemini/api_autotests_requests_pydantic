import allure
import pytest

from data.services_config_data import DEFAULT_SERVICE_LIST
from utilities.common.skip_testing_entity import skip_test_by_env
from utilities.partners_ids.clid_methods import get_clid_object, check_clid_value_is_equal
from utilities.partners_ids.affiliate_methods import (
    is_partner_cookie_set,
    is_affiliate_source_cookie_set,
    check_admitad_cookie_value_is_equal,
    calculate_expiry_days,
    is_affiliate_publisher_cookie_set,
)

from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage
from data.clid_gclid import CLID
from data.admitad import (
    ADMITAD_CLID,
    PARTNER_COOKIE,
    TEST_PARTNER_UID,
    AFFILIATE_SOURCE_COOKIE,
    AFFILIATE_PUBLISHER_COOKIE_VALUE,
    AFFILIATE_PUBLISHER_COOKIE,
)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Базовая проверка прокидывания admitad кук в cookies')
def test_catalog_with_partner_uid(driver, config):
    with allure.step('Открываем страницу каталога с параметром admitad_uid'):
        driver.get(config.start_url(params={'admitad_uid': TEST_PARTNER_UID}))
        CataloguePage(driver)
    assert is_partner_cookie_set(driver), f'Не найдена кука {PARTNER_COOKIE} в куках браузера'
    assert is_affiliate_source_cookie_set(driver), f'Не найдена кука {AFFILIATE_SOURCE_COOKIE} в куках браузера'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Игнорирование клида ри наличии admitad-куки')
def test_catalog_with_partner_uid_then_clid(driver, config):
    with allure.step('Открываем страницу каталога с параметром admitad_uid'):
        driver.get(config.start_url(params={'admitad_uid': TEST_PARTNER_UID}))
        CataloguePage(driver)
    with allure.step('Затем открываем страницу каталога с параметром clid'):
        driver.get(config.start_url(params={'clid': CLID}))
        clid_object = get_clid_object(driver)
    assert is_partner_cookie_set(driver), f'Не найдена кука {PARTNER_COOKIE} в куках браузера'
    assert is_affiliate_source_cookie_set(driver), f'Не найдена кука {AFFILIATE_SOURCE_COOKIE} в куках браузера'
    check_clid_value_is_equal(clid_object, None)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Игнорирование клида адмитада при наличии адмитад-куки')
def test_catalog_with_partner_uid_then_admitad_clid(driver, config):
    with allure.step('Открываем страницу каталога с параметром admitad_uid'):
        driver.get(config.start_url(params={'admitad_uid': TEST_PARTNER_UID}))
        CataloguePage(driver)
    with allure.step('Затем открываем страницу каталога с параметром clid'):
        driver.get(config.start_url(params={'clid': ADMITAD_CLID}))
        clid_object = get_clid_object(driver)
    assert is_partner_cookie_set(driver), f'Не найдена кука {PARTNER_COOKIE} в куках браузера'
    assert is_affiliate_source_cookie_set(driver), f'Не найдена кука {AFFILIATE_SOURCE_COOKIE} в куках браузера'
    check_clid_value_is_equal(clid_object, None)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Игнорирование адмитад-куки при наличии клида в ls')
def test_catalog_with_clid_then_partner_uid(driver, config):
    with allure.step(f'Открываем страницу каталога с параметром clid={CLID}'):
        driver.get(config.start_url(params={'clid': CLID}))
        CataloguePage(driver)
    with allure.step('Затем открываем страницу каталога с параметром admitad_uid'):
        driver.get(config.start_url(params={'admitad_uid': TEST_PARTNER_UID}))
        clid_object = get_clid_object(driver)
    assert not is_partner_cookie_set(driver), f'Найдена кука {PARTNER_COOKIE}, но мы её не ждем'
    assert not is_affiliate_source_cookie_set(driver), f'Найдена кука {AFFILIATE_SOURCE_COOKIE}, но мы её не ждем'
    check_clid_value_is_equal(clid_object, CLID)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Прописывание адмитад-куки и адиматд-клида одновременно')
def test_catalog_with_clid_and_partner_uid_together(driver, config):
    with allure.step('Открываем страницу каталога с параметром admitad_uid и clid одновременно'):
        driver.get(config.start_url(params={'admitad_uid': TEST_PARTNER_UID, 'clid': ADMITAD_CLID}))
        CataloguePage(driver)
    with allure.step(f'Проверяем наличие {PARTNER_COOKIE} и {AFFILIATE_SOURCE_COOKIE} куки'):
        clid_object = get_clid_object(driver)
    assert is_partner_cookie_set(driver), f'Не найдена кука {PARTNER_COOKIE} в куках браузера'
    assert is_affiliate_source_cookie_set(driver), f'Не найдена кука {AFFILIATE_SOURCE_COOKIE} в куках браузера'
    check_clid_value_is_equal(clid_object, ADMITAD_CLID)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Сохранение значения адмитад-куки при прокидывании нового значения')
def test_catalog_with_partner_uid_then_another_uid(driver, config):
    temp_uid = '79650'
    with allure.step('Открываем страницу каталога с параметром admitad_uid'):
        driver.get(config.start_url(params={'admitad_uid': TEST_PARTNER_UID}))
        CataloguePage(driver)
    with allure.step('Затем открываем страницу каталога с другим параметром admitad_uid'):
        driver.get(config.start_url(params={'admitad_uid': temp_uid}))

    assert is_partner_cookie_set(driver), f'Не найдена кука {PARTNER_COOKIE} в куках браузера'
    assert is_affiliate_source_cookie_set(driver), f'Не найдена кука {AFFILIATE_SOURCE_COOKIE} в куках браузера'
    check_admitad_cookie_value_is_equal(driver, TEST_PARTNER_UID)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Игнорирование адмитад-куки для активного юзера из каталога')
def test_catalog_without_partner_uid_then_game_with_partner_uid(driver, config):
    if config.INT_SERVICE:
        skip_test_by_env(config, ['games-test', 'prestable'], reason='Не работает на тестинге и престейбле')

    with allure.step('Открываем каталог без параметра admitad'):
        driver.get(config.start_url())
        CataloguePage(driver)
    with allure.step('Открываем страницу игры с параметром admitad'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'admitad_uid': TEST_PARTNER_UID}))
        GamePage(driver)
    assert not is_partner_cookie_set(driver), f'Найдена кука {PARTNER_COOKIE}, но мы её не ждем'
    assert not is_affiliate_source_cookie_set(driver), f'Найдена кука {AFFILIATE_SOURCE_COOKIE}, но мы её не ждем'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Игнорирование адмитад-куки для активного юзера из игры')
def test_game_without_partner_uid_then_game_with_partner_uid(driver, config):
    if config.INT_SERVICE:
        skip_test_by_env(config, ['games-test', 'prestable'], reason='Не работает на тестинге и престейбле')

    with allure.step('Открываем страницу игры без параметра admitad'):
        driver.get(config.start_url(url=config.GAME_URL_1212))
        GamePage(driver)
    with allure.step('Открываем страницу игры с параметром admitad'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'admitad_uid': TEST_PARTNER_UID}))
    assert not is_partner_cookie_set(driver), f'Найдена кука {PARTNER_COOKIE}, но мы её не ждем'
    assert not is_affiliate_source_cookie_set(driver), f'Найдена кука {AFFILIATE_SOURCE_COOKIE}, но мы её не ждем'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Игнорирование адмитад-куки для активного юзера из игры и переходящего в каталог')
def test_game_without_partner_uid_then_catalog_with_partner_uid(driver, config):
    with allure.step('Открываем страницу игры без параметра admitad'):
        driver.get(config.start_url(url=config.GAME_URL_1212))
        GamePage(driver)
    with allure.step('Открываем страницу каталога с параметром admitad_uid'):
        driver.get(config.start_url(params={'admitad_uid': TEST_PARTNER_UID}))
        CataloguePage(driver)
    assert not is_partner_cookie_set(driver), f'Найдена кука {PARTNER_COOKIE}, но мы её не ждем'
    assert not is_affiliate_source_cookie_set(driver), f'Найдена кука {AFFILIATE_SOURCE_COOKIE}, но мы её не ждем'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Проверка игнорирования адмитад-куки для активного юзера из игры и переходящего в каталог')
def test_game_with_empty_partner_uid_then_game_with_partner_uid(driver, config):
    with allure.step('Открываем страницу игры c пустым параметром admitad'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params={'admitad_uid': ''}))
        GamePage(driver)
    with allure.step('Проверяем, что для пустого admitad не прописались куки'):
        assert not is_partner_cookie_set(driver), f'Найдена кука {PARTNER_COOKIE}, но мы её не ждем'
        assert not is_affiliate_source_cookie_set(driver), f'Найдена кука {AFFILIATE_SOURCE_COOKIE}, но мы её не ждем'
    with allure.step('Открываем страницу каталога с параметром admitad_uid'):
        driver.get(config.start_url(params={'admitad_uid': TEST_PARTNER_UID}))
        CataloguePage(driver)
    assert not is_partner_cookie_set(driver), f'Найдена кука {PARTNER_COOKIE}, но мы её не ждем'
    assert not is_affiliate_source_cookie_set(driver), f'Найдена кука {AFFILIATE_SOURCE_COOKIE}, но мы её не ждем'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Времени жизни адимат-куки и affiliate source куки')
def test_cookie_expire_date(driver, config):
    expiration_days_num = 30
    with allure.step('Открываем страницу каталога с параметром admitad_uid'):
        driver.get(config.start_url(params={'admitad_uid': TEST_PARTNER_UID}))
        CataloguePage(driver)
    with allure.step(
        f'Проверяем, что время жизни кук {PARTNER_COOKIE} и {AFFILIATE_SOURCE_COOKIE} равно {expiration_days_num} дням'
    ):
        partner_cookie_days_left = calculate_expiry_days(driver, PARTNER_COOKIE)
        affiliate_source_cookie_days_left = calculate_expiry_days(driver, AFFILIATE_SOURCE_COOKIE)
        assert (
            partner_cookie_days_left == expiration_days_num
        ), f'Время жизни куки {PARTNER_COOKIE} не равно {expiration_days_num}'
        assert (
            affiliate_source_cookie_days_left == expiration_days_num
        ), f'Время жизни куки {PARTNER_COOKIE} не равно {expiration_days_num}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Установка affiliate publisher куки в cookies')
def test_catalogue_utm_campaign(driver, config):
    with allure.step('Открываем каталог с параметрами admitad_uid и utm_campaign'):
        driver.get(
            config.start_url(params={'admitad_uid': TEST_PARTNER_UID, 'utm_campaign': AFFILIATE_PUBLISHER_COOKIE_VALUE})
        )
        CataloguePage(driver)
    assert is_partner_cookie_set(driver), f'Не найдена кука {PARTNER_COOKIE} в куках браузера'
    assert is_affiliate_source_cookie_set(driver), f'Не найдена кука {AFFILIATE_SOURCE_COOKIE} в куках браузера'
    assert is_affiliate_publisher_cookie_set(driver), f'Не найдена кука {AFFILIATE_PUBLISHER_COOKIE} в куках браузера'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Отсутствие affiliate publisher куки в cookies')
def test_catalogue_utm_campaign_empty(driver, config):
    with allure.step('Открываем каталог с параметрами admitad_uid и utm_campaign'):
        driver.get(config.start_url(params={'admitad_uid': TEST_PARTNER_UID, 'utm_campaign': ''}))
        CataloguePage(driver)
    assert is_partner_cookie_set(driver), f'Не найдена кука {PARTNER_COOKIE} в куках браузера'
    assert is_affiliate_source_cookie_set(driver), f'Не найдена кука {AFFILIATE_SOURCE_COOKIE} в куках браузера'
    assert not is_affiliate_publisher_cookie_set(
        driver
    ), f'Найдена кука {AFFILIATE_PUBLISHER_COOKIE}, которая не ожидается'
