import allure
import pytest

from data.games import GAME_FOR_KIDS, GAME_FOR_BABIES, EXAMPLE_GAMES_FOR_BABIES, GAMES_WITH_NOT_ACCEPTED_ES
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import NON_GEO_RESTRICTED_SERVICES
from locators.catalogue_page_locators import CataloguePageLocators
from mapping.international.proxy_filtered_content_mapping import (
    test_usa_only_filtered_categories_mapping,
    test_usa_only_filtered_games_by_direct_link_mapping,
    test_usa_only_filtered_games_for_babies_by_direct_link_to_the_developer_mapping,
    test_usa_only_filtered_games_for_kids_by_direct_link_to_the_developer_mapping,
    test_usa_only_game_without_accepted_es_outside_mapping,
    test_eu_only_game_without_accepted_es_inside_es_mapping,
)
from pages.catalogue.catalogue_pages import CommonCataloguePage, CataloguePage
from pages.error_pages import ErrorPage
from pages.game_pages import GamePage
from utilities.common.url_builder import ServiceURLBuilder


# Yango не проверяется в рамках этих тестов тк там нет EU или US регионов


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'category_name, category_locator',
    [('for_babies', CataloguePageLocators.CATEGORY_FOR_BABIES), ('kids', CataloguePageLocators.CATEGORY_FOR_KIDS)],
    ids=['for_babies', 'kids'],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_usa_only_filtered_categories_mapping)
@allure.severity(severity_level='NORMAL')
def test_usa_only_filtered_categories(driver, config, platform, lang, category_name, category_locator):
    with allure.step(f'Открытие страницы категории {category_name} на домене {lang}'):
        driver.get(ServiceURLBuilder(config).set_category_path(category_name).set_lang_query_params(lang).build())
    error_page = ErrorPage(driver)
    error_page.check_restricted_404_page_components(lang, check_game_description=False)
    with allure.step(f'Не отображается категория {category_name}'):
        catalogue_page = CommonCataloguePage(driver)
        catalogue_page.expand_all_categories_and_tags()
        catalogue_page.element_invisible(category_locator)


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@pytest.mark.parametrize(
    'game_id, lang',
    [(GAME_FOR_KIDS, 'ru'), (GAME_FOR_KIDS, 'en'), (GAME_FOR_BABIES, 'en')],
    ids=['kids_ru', 'kids_en', 'kids_en'],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_usa_only_filtered_games_by_direct_link_mapping)
@allure.severity(severity_level='CRITICAL')
def test_usa_only_filtered_games_by_direct_link(driver, config, platform, lang, game_id):
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang,
                game_id=game_id,
            )
        )
    error_page = ErrorPage(driver)
    error_page.check_restricted_404_page_components(lang, check_game_description=False)


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_usa_only_filtered_games_for_babies_by_direct_link_to_the_developer_mapping)
@allure.severity(severity_level='CRITICAL')
def test_usa_only_filtered_games_for_babies_by_direct_link_to_the_developer(driver, config, platform, lang):
    with allure.step('Открытие страницы разработчика'):
        driver.get(config.start_url(lang, url=config.DEVELOPER_URL, params={'name': 'TapLabGames'}))
        catalogue_page = CataloguePage(driver)
    results = catalogue_page.get_search_feed_results()
    with allure.step('Проверка, что поисковая выдача не пустая'):
        for game in EXAMPLE_GAMES_FOR_BABIES[lang]:
            with allure.step(f'Проверка, что в выдаче нет {game}'):
                assert game not in results, f'Не должны были найти {game} среди выдачи, но нашли'


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_usa_only_filtered_games_for_kids_by_direct_link_to_the_developer_mapping)
@allure.severity(severity_level='CRITICAL')
def test_usa_only_filtered_games_for_kids_by_direct_link_to_the_developer(driver, config, platform, lang):
    game = 'Make up Salon Time to decorate the Wednesday'
    with allure.step('Открытие страницы разработчика'):
        driver.get(config.start_url(lang, url=config.DEVELOPER_URL, params={'name': 'TapLabGames'}))
        catalogue_page = CataloguePage(driver)
    results = catalogue_page.get_search_feed_results()
    with allure.step(f'Проверка, что в выдаче нет {game}'):
        assert game not in results, f'Не должны были найти {game} среди выдачи, но нашли'


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_usa_only_game_without_accepted_es_outside_mapping)
@allure.severity(severity_level='CRITICAL')
def test_usa_only_game_without_accepted_es_outside(driver, config, platform):
    with allure.step(f'Открытие игры {GAMES_WITH_NOT_ACCEPTED_ES} без принятой оферты ЕС из VPN США (не ЕС)'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang, game_id=GAMES_WITH_NOT_ACCEPTED_ES))
    with allure.step('Проверка, что игра открылась'):
        GamePage(driver)


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_eu_only_game_without_accepted_es_inside_es_mapping)
@allure.severity(severity_level='CRITICAL')
def test_eu_only_game_without_accepted_es_inside_es(driver, config, platform):
    lang = driver.service_config.default_int_lang
    with allure.step(f'Открытие игры {GAMES_WITH_NOT_ACCEPTED_ES} без принятой оферты ЕС из VPN ЕС'):
        driver.get(config.start_url(lang=lang, game_id=GAMES_WITH_NOT_ACCEPTED_ES))
    with allure.step('Проверка, что открылась страница ошибки'):
        error_page = ErrorPage(driver)
        error_page.check_restricted_404_page_components(lang, check_game_description=False)
