import allure
import pytest

from locators.catalogue_page_locators import CataloguePageLocators
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.string_methods import replace_expected_url_path_by_service_config
from data.games import GAME_1212_APP_ID
from data.services_config_data import (
    DEFAULT_SERVICE_LIST,
    ServiceNames,
    MAIN_SERVICES,
)
from mapping.seo_alt_mapping import (
    test_seo_alt_app_page_mapping,
    test_seo_alt_game_page_info_mapping,
    test_seo_alt_my_games_catalogue_mapping,
    test_seo_alt_game_card_cover_mapping,
    test_seo_alt_game_menu_mapping,
)
from pages.app_pages import AppPage
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage, GameMenuPopup


@allure.description('Наличие значения alt у картинок игр в разделах каталога')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize(
    'url_path, query_params',
    [
        ('/', None),
        ('category/arcade', None),
        ('tag/tag_500/', None),
        ('all-games', None),
        ('search', {'query': '1212!'}),
        ('developer/31034', None),
    ],
    ids=[
        'main_page',
        'category_page',
        'tag_page',
        'all_games',
        'search_page',
        'developer_page',
    ],
)
def test_seo_alt_catalogue(driver, config, url_path, query_params):
    url_path = replace_expected_url_path_by_service_config(driver, url_path)
    with allure.step(f'Открытие страницы каталога ({url_path} и {query_params}) и проверка значений alt в img'):
        driver.get(ServiceURLBuilder(config).add_path_segment(url_path).add_query_params(query_params).build())
        catalogue_page = CataloguePage(driver)
    catalogue_page.check_for_empty_alt()


@allure.description('Наличие значения alt у картинок игр в разделе скидок')
@allure.severity(severity_level='NORMAL')
@pytest.mark.applicable_services(ServiceNames.YANDEX)  # only on yandex
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_seo_alt_promos_page(driver, config, platform):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.make_url(config.PROMOS_URL))
        catalogue_page = CataloguePage(driver)
    catalogue_page.check_for_empty_alt_promo()


@allure.description(test_seo_alt_app_page_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_seo_alt_app_page(driver, config, platform):
    game_title = '1212!'
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang, app_param=GAME_1212_APP_ID))
        app_page = AppPage(driver)
    app_page.check_for_empty_alt_app_page(game_title)


@allure.description(test_seo_alt_game_page_info_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', ['ru', 'en'])
def test_seo_alt_game_page_info(driver, config, platform, lang, opened_1212_game_with_guard):
    game_title = '1212!'
    if not driver.is_mobile:
        opened_1212_game_with_guard.open_info_page()
    opened_1212_game_with_guard.check_for_empty_alt_app_page(game_title, lang)


@allure.description(test_seo_alt_my_games_catalogue_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_seo_alt_my_games_catalogue(driver, config, platform, open_random_game_from_catalogue):
    if driver.is_mobile:
        driver.refresh()  # Рефреш добавлен, чтобы применилась мобильная эмуляция
    game_page = GamePage(driver)
    game_page.close_guard_dialogue()
    with allure.step('Открытие главной с блоком "Мои игры"'):
        game_page.switch_to_window(0)
        catalogue_page = CataloguePage(driver)
    if driver.is_mobile:
        catalogue_page.get_your_games_header()
    feed = catalogue_page.get_your_games_feed()
    catalogue_page.check_for_empty_alt(feed_block=feed)


@allure.description(test_seo_alt_game_card_cover_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('game_id', ['96356:no', '96458:no'], ids=['no_video_preview', 'with_video_preview'])
def test_seo_alt_game_card_cover(driver, config, platform, game_id):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(params={'game-id': game_id}))
        catalogue_page = CataloguePage(driver)
    feed_block = catalogue_page.get_feed_blocks_to_check(
        CataloguePageLocators.FEED_BLOCK_SUGGESTED, min_loaded_blocks_count=1, blocks_to_check=1
    )[0]
    catalogue_page.check_for_empty_alt(feed_block=feed_block)


@allure.description(test_seo_alt_game_menu_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_seo_alt_game_menu(driver, config, platform, opened_game_default_lang):
    opened_game_default_lang.click_menu_button()
    with allure.step('Инициализация попапа меню'):
        game_menu = GameMenuPopup(driver)
    game_menu.check_for_empty_alt_game_menu()
