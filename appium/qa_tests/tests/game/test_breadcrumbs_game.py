import allure
import pytest

from data.breadcrumbs_data import BreadcrumbsPages
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST
from pages.external_elements_locators_pages import BreadcrumbsElements


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка ссылок Breadcrumbs в инфо об игре на странице игры')
@allure.severity(severity_level='CRITICAL')
def test_breadcrumbs_game_info_in_game(driver, config, platform, lang, opened_1212_game_with_guard):
    opened_1212_game_with_guard.open_info_page()
    with allure.step('Проверка редиректа из корневого элемента "Все игры" в Breadcrumbs'):
        breadcrumbs = BreadcrumbsElements(driver)
        breadcrumbs.check_redirect_element_in_breadcrumbs(config, lang, 0, page=BreadcrumbsPages.ALL_GAMES_PAGE)
    with allure.step('Проверка редиректа из элемента "Категория" в Breadcrumbs'):
        breadcrumbs = BreadcrumbsElements(driver)
        breadcrumbs.check_redirect_element_in_breadcrumbs(config, lang, 1, page=BreadcrumbsPages.PUZZLE_CATEGORY)
    with allure.step('Проверка соответствия корневой ссылки в микроразметке ожидаемой ссылке'):
        breadcrumbs.check_link_in_breadcrumbs_and_link_in_json_ld(config, lang, 0, page=BreadcrumbsPages.ALL_GAMES_PAGE)
    with allure.step('Проверка соответствия ссылки "Категория" в микроразметке ожидаемой ссылке'):
        breadcrumbs_game_page = BreadcrumbsElements(driver)
        breadcrumbs_game_page.check_link_in_breadcrumbs_and_link_in_json_ld(
            config, lang, 1, page=BreadcrumbsPages.PUZZLE_CATEGORY
        )
