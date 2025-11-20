import allure
import pytest

from data.flags import SKIP_GUARD
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from pages.app_pages import AppPage
from data.services_config_data import DEFAULT_SERVICE_LIST
from mapping.game.rating_mapping import (
    test_game_rating_mapping,
    test_game_age_restrictions_mapping,
    test_game_rating_lvl_in_guard_mapping,
    test_game_has_ratings_on_app_page_mapping,
)
from pages.game_pages import GamePage, GamePlayPopup, GameMenuPopup
from data.games import RATING_BLOCK_DATA
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import get_expected_lang
from utilities.game.rating_helpers import check_both_ratings_invisible
from data.langs_domains import DEFAULT_LANGS


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.description(test_game_rating_mapping)
@allure.severity(severity_level='CRITICAL')
def test_game_rating(driver, config, platform):
    with allure.step('Открываем страницу игры'):
        driver.get(config.start_url(url=config.GAME_BUBBLE_HIT))
        game_page = GamePage(driver)
    with allure.step('Сохраняем значение рейтинга из гарда'):
        guard_quality_values = game_page.get_rating_from_guard()
        game_page.close_guard_dialogue()
        if driver.is_mobile:
            game_page.close_ad_or_continue()
            game_page = GamePage(driver)  # повторный инит для элементов в моб прогоне
    with allure.step('Проверяем оценки игры в меню'):
        game_page.click_menu_button()
        menu_quality_values = game_page.check_rating_in_menu()
        game_page.click_menu_button()  # Чтобы закрыть меню, оно перехватывает клики
    game_page.open_info_page()
    with allure.step('Проверяем оценки игры в окне информации из шапки'):
        info_quality_values = game_page.check_rating_in_info()
    with allure.step('Сравниваем значения элементов с рейтингом'):
        assert guard_quality_values == menu_quality_values == info_quality_values, (
            f'Значения рейтинга должны быть одинаковы во всех местах. '
            f'Гард: {guard_quality_values}, меню: {menu_quality_values}, окно информации: {info_quality_values}'
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'age, game_id, expected_color',
    (
        pytest.param('18+', 219275, ('rgba(255, 53, 51, 1)', 'красный'), id='18+_red_age_tag'),
        pytest.param('6+', 96751, ('rgba(31, 200, 82, 1)', 'зеленый'), id='6+_green_age_tag'),
    ),
)
@allure.description(test_game_age_restrictions_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.slow
def test_game_age_restrictions(driver, config, age, game_id, expected_color, platform):
    with allure.step(f'Открываем страницу игры ID {game_id}'):
        driver.get(config.start_url(game_id=game_id))
        game_page = GamePage(driver)
    with allure.step('Проверка пометки о возрасте в гарде'):
        game_page.check_age_in_guard(age, *expected_color)
        game_page.close_guard_dialogue()
        if driver.is_mobile:
            game_page.close_ad_or_continue()
    game_page.open_info_page()
    with allure.step('Проверка пометки о возрасте в окне информации из шапки (для тачей открываем меню->Инфо об игре)'):
        game_page.check_age_in_info(age, *expected_color)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'game_id, expected_color',
    (
        pytest.param(97352, ('rgba(119, 119, 119, 1)', 'серый'), id='grey_rating'),
        pytest.param(96751, ('rgba(59, 179, 59, 1)', 'зеленый'), id='green_rating'),
    ),
)
@allure.description(test_game_rating_lvl_in_guard_mapping)
@allure.severity(severity_level='CRITICAL')
def test_game_rating_lvl_in_guard(driver, config, platform, game_id, expected_color):
    lang = get_expected_lang(driver)
    expected_service_name = RATING_BLOCK_DATA[driver.games_service][lang]['QUALITY']
    with allure.step(f'Открываем страницу игры {game_id}'):
        driver.get(config.start_url(game_id=game_id))
        game_page = GamePage(driver)
    game_page.check_rating_service_name_in_guard(expected_service_name)
    game_page.check_rating_color_in_guard(*expected_color)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_game_has_ratings_on_app_page_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'age, game_id, expected_rating_color, expected_age_color',
    (
        pytest.param(
            '18+',
            260749,
            ('rgba(119, 119, 119, 1)', 'grey'),
            ('rgba(255, 53, 51, 1)', 'red'),
            id='18+_red_age_tag_and_grey_rating',
        ),
        pytest.param(
            '16+',
            241733,
            ('rgba(59, 179, 59, 1)', 'green'),
            ('rgba(255, 156, 55, 1)', 'orange'),
            id='16+_orange_age_tag_and_green_rating',
        ),
    ),
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_game_has_ratings_on_app_page(
    driver, config, platform, lang, age, game_id, expected_rating_color, expected_age_color
):
    with allure.step('Открываем страницу информации об игре'):
        driver.get(ServiceURLBuilder(config).set_fragment(f'app={game_id}').set_lang_query_params(lang).build())
        app_page = AppPage(driver)
    app_page.check_rating_elements(lang)
    app_page.check_rating_color_on_app_page(*expected_rating_color)
    app_page.check_display_category_item()
    app_page.check_age_in_info(age, *expected_age_color)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Game without any rating on guard and app page')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_game_without_rating_on_guard_and_app_page(driver, config, lang, platform, game_id_without_ratings):
    with allure.step(f'Открываем страницу игры {game_id_without_ratings}'):
        driver.get(config.start_url(game_id=game_id_without_ratings))
        guard = GamePlayPopup(driver)
    check_both_ratings_invisible(guard)
    with allure.step(f'Открываем страницу информации об игре {game_id_without_ratings}'):
        driver.get(config.start_url(app_param=game_id_without_ratings))
        app_page = AppPage(driver)
    check_both_ratings_invisible(app_page)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Game without any rating on menu')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
def test_game_without_rating_on_game_menu(driver, config, lang, platform, game_id_without_ratings):
    with allure.step(f'Открываем игру без рейтингов {game_id_without_ratings}'):
        driver.get(config.start_url(lang, game_id=game_id_without_ratings, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
    game_page.close_fullscreen_adv_if_presented()
    game_page.click_menu_button()
    game_menu = GameMenuPopup(driver)
    check_both_ratings_invisible(game_menu)
