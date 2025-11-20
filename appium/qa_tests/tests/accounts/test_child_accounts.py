import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from utilities.game.game_info_methods import get_game_age_rating
from data.accounts.child_account_data import (
    YNDX_FAMILY_KID,
    YNDX_0PLUS_ACCOUNT,
    YNDX_6PLUS_ACCOUNT,
    YNDX_12PLUS_ACCOUNT,
    YNDX_16PLUS_ACCOUNT,
)
from data.services_config_data import ServiceNames
from locators.child_account_locators import ChildAccountLocators
from pages.error_pages import ErrorPage
from pages.game_pages import GamePage
from pages.promo_pages import PromosPage
from mapping.accounts.child_account_mapping import (
    test_child_account_mapping,
    test_child_account_plus_mapping,
    test_child_account_check_adult_games_by_promo_mapping,
    test_child_account_check_unsuitable_games_by_search_mapping,
    test_child_account_check_unsuitable_games_by_url_mapping,
    test_child_account_check_suitable_games_by_search_mapping,
    test_child_account_check_suitable_games_by_url_mapping,
)

GAME_0PLUS = 'Basket Random'
GAME_6PLUS = 'Bubble Hit'
GAME_12PLUS = 'Doomsday Heros'
GAME_16PLUS = 'Armed Forces io'
GAME_18PLUS = 'Command Strike FPS'

GAME_0PLUS_GAME_ID = '96967'
GAME_6PLUS_GAME_ID = '96751'
GAME_12PLUS_GAME_ID = '206860'
GAME_16PLUS_GAME_ID = '182760'
GAME_18PLUS_GAME_ID = '182341'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip: на PLAYHOP нет детских аккаунтов
@allure.description(test_child_account_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('user', [YNDX_FAMILY_KID])
def test_child_account(driver, config, user, catalogue_page_under_children_account):
    catalogue_page_under_children_account.get_visible_element(ChildAccountLocators.CHILD_ACCOUNT_LOGO)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip: на PLAYHOP нет детских аккаунтов
@allure.description(test_child_account_plus_mapping)
@pytest.mark.parametrize('user', [YNDX_FAMILY_KID])
@allure.severity(severity_level='CRITICAL')
def test_child_account_plus(driver, config, user, catalogue_page_under_children_account):
    catalogue_page_under_children_account.get_visible_element(ChildAccountLocators.CHILD_ACCOUNT_LOGO)
    catalogue_page_under_children_account.get_visible_element(ChildAccountLocators.CHILD_ACCOUNT_LOGO_PLUS)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip: на PLAYHOP нет детских аккаунтов
@allure.description(test_child_account_check_adult_games_by_promo_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'user',
    [YNDX_0PLUS_ACCOUNT, YNDX_6PLUS_ACCOUNT, YNDX_12PLUS_ACCOUNT, YNDX_16PLUS_ACCOUNT],
    ids=[
        'user_0+',
        'user_6+',
        'user_12+',
        'user_16+',
    ],
)
def test_child_account_check_adult_games_by_promo(driver, config, user, catalogue_page_under_children_account):
    with allure.step('Открытие страницы "Скидки и акции"'):
        driver.get(config.start_url(url=config.PROMOS_URL))
        page = PromosPage(driver)
    with allure.step('Проверка элементов страницы Промо'):
        soft = SoftAsserts()
        page.soft_check_elements_on_promo_page(soft_assert=soft)
        page.soft_check_header_elements(soft_assert=soft)
        page.soft_check_sidebar(soft_assert=soft)
        soft.assert_all()

    promo_app_ids = page.get_promos_app_ids(config)
    for game_id in promo_app_ids:
        with allure.step(f'Проверка возрастного ограничения игры {game_id} через API'):
            age_rating = get_game_age_rating(config, game_id=game_id)
            assert 0 <= age_rating <= user.max_age, (
                f'Ожидали получить максимальный возраст в гарде {user.max_age}, '
                f'а по факту видим в игре {game_id} возраст {age_rating}'
            )


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip: на PLAYHOP нет детских аккаунтов
@allure.description(test_child_account_check_unsuitable_games_by_search_mapping)
@pytest.mark.parametrize(
    'user, game_to_search',
    [
        (YNDX_0PLUS_ACCOUNT, GAME_6PLUS),
        (YNDX_0PLUS_ACCOUNT, GAME_12PLUS),
        (YNDX_0PLUS_ACCOUNT, GAME_16PLUS),
        (YNDX_0PLUS_ACCOUNT, GAME_18PLUS),
        (YNDX_6PLUS_ACCOUNT, GAME_12PLUS),
        (YNDX_6PLUS_ACCOUNT, GAME_16PLUS),
        (YNDX_6PLUS_ACCOUNT, GAME_18PLUS),
        (YNDX_12PLUS_ACCOUNT, GAME_16PLUS),
        (YNDX_12PLUS_ACCOUNT, GAME_18PLUS),
        (YNDX_16PLUS_ACCOUNT, GAME_18PLUS),
    ],
    ids=[
        'user_0+_game_6+',
        'user_0+_game_12+',
        'user_0+_game_16+',
        'user_0+_game_18+',
        'user_6+_game_12+',
        'user_6+_game_16+',
        'user_6+_game_18+',
        'user_12+_game_16+',
        'user_12+_game_18+',
        'user_16+_game_18+',
    ],
)
@allure.severity(severity_level='CRITICAL')
def test_child_account_check_unsuitable_games_by_search(
    driver, config, user, game_to_search, catalogue_page_under_children_account
):
    catalogue_page_under_children_account.search_games(game_to_search)
    games = catalogue_page_under_children_account.get_search_feed_results()
    assert game_to_search not in games, 'Игра находится в результатах поиска'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip: на PLAYHOP нет детских аккаунтов
@allure.description(test_child_account_check_unsuitable_games_by_url_mapping)
@pytest.mark.parametrize(
    'user, game_id',
    [
        (YNDX_0PLUS_ACCOUNT, GAME_6PLUS_GAME_ID),
        (YNDX_0PLUS_ACCOUNT, GAME_12PLUS_GAME_ID),
        (YNDX_0PLUS_ACCOUNT, GAME_16PLUS_GAME_ID),
        (YNDX_0PLUS_ACCOUNT, GAME_18PLUS_GAME_ID),
        (YNDX_6PLUS_ACCOUNT, GAME_12PLUS_GAME_ID),
        (YNDX_6PLUS_ACCOUNT, GAME_16PLUS_GAME_ID),
        (YNDX_6PLUS_ACCOUNT, GAME_18PLUS_GAME_ID),
        (YNDX_12PLUS_ACCOUNT, GAME_16PLUS_GAME_ID),
        (YNDX_12PLUS_ACCOUNT, GAME_18PLUS_GAME_ID),
        (YNDX_16PLUS_ACCOUNT, GAME_18PLUS_GAME_ID),
    ],
    ids=[
        'user_0+_game_6+',
        'user_0+_game_12+',
        'user_0+_game_16+',
        'user_0+_game_18+',
        'user_6+_game_12+',
        'user_6+_game_16+',
        'user_6+_game_18+',
        'user_12+_game_16+',
        'user_12+_game_18+',
        'user_16+_game_18+',
    ],
)
@allure.severity(severity_level='CRITICAL')
def test_child_account_check_unsuitable_games_by_url(
    driver, config, user, game_id, catalogue_page_under_children_account
):
    driver.get(config.start_url(game_id=game_id))
    with allure.step('Проверка, что получили страницу ошибки'):
        error_page = ErrorPage(driver)
        soft_assert = SoftAsserts()
        error_page.soft_check_404_page(soft_assert)
        soft_assert.assert_all()
    error_page.open_game_from_similar_games_slider()
    catalogue_page_under_children_account.switch_to_window(-1)
    with allure.step('Инициализация страницы игры'):
        GamePage(driver)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip: на PLAYHOP нет детских аккаунтов
@allure.description(test_child_account_check_suitable_games_by_search_mapping)
@pytest.mark.parametrize(
    'user, game_to_search',
    [
        (YNDX_0PLUS_ACCOUNT, GAME_0PLUS),
        (YNDX_6PLUS_ACCOUNT, GAME_0PLUS),
        (YNDX_6PLUS_ACCOUNT, GAME_6PLUS),
        (YNDX_12PLUS_ACCOUNT, GAME_0PLUS),
        (YNDX_12PLUS_ACCOUNT, GAME_6PLUS),
        (YNDX_12PLUS_ACCOUNT, GAME_12PLUS),
        (YNDX_16PLUS_ACCOUNT, GAME_0PLUS),
        (YNDX_16PLUS_ACCOUNT, GAME_6PLUS),
        (YNDX_16PLUS_ACCOUNT, GAME_12PLUS),
        (YNDX_16PLUS_ACCOUNT, GAME_16PLUS),
    ],
    ids=[
        'user_0+_game_0+',
        'user_6+_game_0+',
        'user_6+_game_6+',
        'user_12+_game_0+',
        'user_12+_game_6+',
        'user_12+_game_12+',
        'user_16+_game_0+',
        'user_16+_game_6+',
        'user_16+_game_12+',
        'user_16+_game_16+',
    ],
)
@allure.severity(severity_level='CRITICAL')
def test_child_account_check_suitable_games_by_search(
    driver, config, user, game_to_search, catalogue_page_under_children_account
):
    catalogue_page_under_children_account.search_games(game_to_search)
    games = catalogue_page_under_children_account.get_search_feed_results()
    assert game_to_search in games, f'Игра {game_to_search} отсутствует в результатах поиска'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip: на PLAYHOP нет детских аккаунтов
@allure.description(test_child_account_check_suitable_games_by_url_mapping)
@pytest.mark.parametrize(
    'user, game_id',
    [
        (YNDX_0PLUS_ACCOUNT, GAME_0PLUS_GAME_ID),
        (YNDX_6PLUS_ACCOUNT, GAME_0PLUS_GAME_ID),
        (YNDX_6PLUS_ACCOUNT, GAME_6PLUS_GAME_ID),
        (YNDX_12PLUS_ACCOUNT, GAME_0PLUS_GAME_ID),
        (YNDX_12PLUS_ACCOUNT, GAME_6PLUS_GAME_ID),
        (YNDX_12PLUS_ACCOUNT, GAME_12PLUS_GAME_ID),
        (YNDX_16PLUS_ACCOUNT, GAME_0PLUS_GAME_ID),
        (YNDX_16PLUS_ACCOUNT, GAME_6PLUS_GAME_ID),
        (YNDX_16PLUS_ACCOUNT, GAME_12PLUS_GAME_ID),
        (YNDX_16PLUS_ACCOUNT, GAME_16PLUS_GAME_ID),
    ],
    ids=[
        'user_0+_game_0+',
        'user_6+_game_0+',
        'user_6+_game_6+',
        'user_12+_game_0+',
        'user_12+_game_6+',
        'user_12+_game_12+',
        'user_16+_game_0+',
        'user_16+_game_6+',
        'user_16+_game_12+',
        'user_16+_game_16+',
    ],
)
@allure.severity(severity_level='CRITICAL')
def test_child_account_check_suitable_games_by_url(
    driver, config, user, game_id, catalogue_page_under_children_account
):
    with allure.step('Открытие игры по прямой ссылке'):
        driver.get(config.start_url(game_id=game_id))
        GamePage(driver)
