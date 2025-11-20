import allure
import pytest

from data.breadcrumbs_data import BreadcrumbsPages
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames
from pages.external_elements_locators_pages import BreadcrumbsElements
from locators.app_page_locators import AppPageLocators
from data.games import GAME_1212_APP_ID, GAME_TAP_WOOD_BLOCKS
from pages.app_pages import AppPage


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('page', ['categories', 'tags'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Проверка ссылок Breadcrumbs на странице категории/тега')
@allure.severity(severity_level='CRITICAL')
def test_breadcrumbs_in_catalogue(driver, config, platform, lang, page):
    breadcrumbs = BreadcrumbsElements(driver)
    with allure.step('Открытие страницы категории/тега'):
        pages = config.NOVELS_URL if page == 'categories' else config.HELLO_KITTY_TAG_URL
        driver.get(config.start_url(lang=lang, url=pages))
    with allure.step('Проверка редиректа из корневого элемента "Все игры" в Breadcrumbs'):
        breadcrumbs.check_redirect_element_in_breadcrumbs(config, lang, 0, page=page)
    with allure.step('Проверка соответствия корневой ссылки в микроразметке ожидаемой ссылке'):
        breadcrumbs.check_link_in_breadcrumbs_and_link_in_json_ld(config, lang, 0, page=page)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка ссылок Breadcrumbs в инфо об игре на странице каталога')
@allure.severity(severity_level='CRITICAL')
def test_breadcrumbs_game_info_in_catalogue(driver, config, platform, lang):
    with allure.step('Открытие Инфо об игре в каталоге'):
        if driver.games_service == ServiceNames.GAMETOK:
            app_param = GAME_TAP_WOOD_BLOCKS
        else:
            app_param = GAME_1212_APP_ID
        driver.get(config.start_url(lang, app_param=app_param))
        app_page = AppPage(driver)
        if driver.is_mobile:
            features_title = app_page.get_visible_element(AppPageLocators.FEATURES_TITLE)
            app_page.click_through(features_title)
    with allure.step('Проверка редиректа из корневого элемента "Все игры" в Breadcrumbs'):
        breadcrumbs = BreadcrumbsElements(driver)
        breadcrumbs.check_redirect_element_in_breadcrumbs(config, lang, 0, page=BreadcrumbsPages.ALL_GAMES_PAGE)
    with allure.step('Проверка редиректа из элемента "Категория" в Breadcrumbs'):
        breadcrumbs.check_redirect_element_in_breadcrumbs(config, lang, 1, page=BreadcrumbsPages.PUZZLE_CATEGORY)
