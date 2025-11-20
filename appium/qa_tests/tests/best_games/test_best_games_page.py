import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.services_config_data import ServiceNames
from pages.best_games_page import BestGamesPage
from pages.catalogue.catalogue_pages import CataloguePage
from utilities.catalogue.best_games.schema_helpers import get_article_schema_org

"""Здесь находятся тесты для страницы Best Games. В данный момент страница доступна только для Playhop"""


@pytest.mark.applicable_services(ServiceNames.PLAYHOP)
@allure.description('Переход на страницу Best Games по ссылке в каталоге')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', ['en', 'tr', 'ar'])
@allure.severity(severity_level='CRITICAL')
def test_click_best_games_link(driver, config, lang, platform):
    driver.get(config.start_url(lang=lang))
    catalogue_page = CataloguePage(driver)
    catalogue_page.open_best_games_page()
    with allure.step('Проверяем, что открыта страница Best Games'):
        best_games_page = BestGamesPage(driver)
        best_games_page.wait_string_in_url('/best-online-browser-games')


@pytest.mark.applicable_services(ServiceNames.PLAYHOP)
@allure.description('Целостность страницы Best Games, хедера и футера')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', ['en', 'tr', 'ar'])
@allure.severity(severity_level='CRITICAL')
def test_best_games_page_main_elements(driver, config, lang, platform):
    with allure.step('Открытие страницы Best Games'):
        driver.get(config.start_url(lang=lang, url=config.BEST_GAMES_URL))
        best_games_page = BestGamesPage(driver)

    soft = SoftAsserts()
    best_games_page.soft_check_best_games_page(soft_assert=soft)
    best_games_page.soft_check_header_elements(soft_assert=soft)
    best_games_page.soft_check_footer(soft_assert=soft)
    best_games_page.soft_check_contents_list(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.PLAYHOP)
@allure.description('Наличие базовых полей в микроразметке Best Games Page и внутри Article')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', ['en', 'tr', 'ar'])
@allure.severity(severity_level='CRITICAL')
def test_best_games_schema_org_check(driver, config, lang, platform):
    with allure.step('Открытие страницы Best Games'):
        driver.get(config.start_url(lang=lang, url=config.BEST_GAMES_URL))
        best_games_page = BestGamesPage(driver)

    soft = SoftAsserts()
    best_games_page.soft_check_schema_org(soft_assert=soft)
    best_games_page.soft_check_article_inner_fields(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.PLAYHOP)
@allure.description('Наличие скриншотов и их доступность в поле image микроразметки')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', ['en', 'tr', 'ar'])
@allure.severity(severity_level='CRITICAL')
def test_best_games_image_field_check(driver, config, lang, platform):
    with allure.step('Открытие страницы Best Games'):
        driver.get(config.start_url(lang=lang, url=config.BEST_GAMES_URL))
        best_games_page = BestGamesPage(driver)

    parsed_schema_org = best_games_page.parse_json_ld_schema()
    article_schema = get_article_schema_org(parsed_schema_org)

    best_games_page.check_image_field_in_article_schema_org(article_schema)
    best_games_page.check_image_field_links(article_schema)
