import allure
import pytest
from selenium.common.exceptions import NoAlertPresentException

from data.games import EXAMPLE_GAMES
from data.langs_domains import LANG_EN
from data.locations import USA_WASHINGTON_FAKEGEO
from data.services_config_data import DEFAULT_SERVICE_LIST, DISTRIB_SERVICES
from locators.catalogue_page_locators import CataloguePageLocators
from mapping.catalogue.search_mapping import (
    test_search_game_mapping,
    test_game_card_attributes_in_search_result_mapping,
    test_play_dialogue_back_mapping,
    test_scroll_in_search_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage, GamePlayPopup
from utilities.common.utils import error_with_attach, get_expected_lang


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.slow
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_search_game_mapping)
@allure.severity(severity_level='CRITICAL')
def test_search_game(driver, config, platform):
    lang = get_expected_lang(driver)
    with allure.step('Открытие страницы каталога с играми'):
        driver.get(config.start_url(lang=lang))
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_balance_loaded()
    for game in EXAMPLE_GAMES[lang]:
        catalogue_page.search_games(game)
        results = catalogue_page.get_search_feed_results()
        with allure.step('Проверка результатов поисковой выдачи'):
            assert results, 'Результаты поиска оказались пустыми'
            assert '' not in results, error_with_attach('В результатах выдачи есть пустая строка', results)
            top_results = results[:12]
            assert game in top_results, error_with_attach(f'Не нашли "{game}" среди топа выдачи', top_results)
        catalogue_page.clear_search_field()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.slow
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_scroll_in_search_mapping)
@allure.severity(severity_level='CRITICAL')
def test_scroll_in_search(driver, config, platform):
    lang = get_expected_lang(driver)
    with allure.step('Открытие страницы поиска по запросу "1212"'):
        driver.get(config.start_url(lang=lang, url=config.SEARCH_URL, params={'query': '1212'}))
        catalogue_page = CataloguePage(driver)
    results_before = catalogue_page.get_search_feed_results()
    catalogue_page.slow_scroll_screens(screens=1)
    results_after = catalogue_page.get_search_feed_results()
    assert len(results_after) > len(results_before), 'После скролла страницы поиска лента игр должна подгрузиться'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_play_dialogue_back_mapping)
@allure.severity(severity_level='NORMAL')
def test_play_dialogue_back(driver, config, platform):
    lang = get_expected_lang(driver)
    search_query = '1212'
    with allure.step(f'Открытие страницы поиска по запросу "{search_query}"'):
        search_url = config.start_url(lang=lang, url=config.SEARCH_URL, params={'query': search_query})
        driver.get(search_url)
        catalogue_page = CataloguePage(driver)
    with allure.step('Открываем первую игру в результатах поиска в новой вкладке'):
        catalogue_page.search_results = catalogue_page.get_search_feed_cards(fast=True)
        card = catalogue_page.search_results[0]
        card.click()
        catalogue_page.switch_to_window(-1)
        if platform == 'mobile':
            driver.refresh()  # some browsers have issues with mobile emulation
        game_page = GamePage(driver)
        game_page.play_dialogue = GamePlayPopup(driver)
    game_page.play_dialogue.click_cancel_button()
    game_page.switch_to_window(0)
    with allure.step('Проверяем возврат на предыдущую страницу'):
        CataloguePage(driver).number_of_windows_to_be(1)
        assert driver.current_url == search_url, 'Ожидаемый URL исходной вкладки поиска не совпал с текущим!'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'lang, game, quality_locator, age_rating',
    [
        ('ru', 'Мир слотов', CataloguePageLocators.GAME_CARD_QUALITY_VALUE_HIGH_BADGE, '18+'),
        ('ru', 'Кейсы Standoff 2: Симулятор', CataloguePageLocators.GAME_CARD_QUALITY_BADGE, '16+'),
        ('ru', 'Bubble Hit', CataloguePageLocators.GAME_CARD_QUALITY_BADGE, None),
        ('en', 'Gaps Solitaire', CataloguePageLocators.GAME_CARD_QUALITY_BADGE, '16+'),
        ('en', '1212!', CataloguePageLocators.GAME_CARD_QUALITY_BADGE, None),
        ('ar', 'Roulette Royale', CataloguePageLocators.GAME_CARD_QUALITY_BADGE, '18+'),
        ('de', 'Standoff 2 Cases: Simulator', CataloguePageLocators.GAME_CARD_QUALITY_BADGE, '16+'),
        ('es', 'Bubble Hit', CataloguePageLocators.GAME_CARD_QUALITY_BADGE, None),
    ],
    ids=[
        'age_18+_high_rating',
        'age_16+_middle_rating',
        'no_age_middle_rating',
        'age_16+_en_international_fakegeo',
        'no_age_en_international_fakegeo',
        'age_18+_ar_middle_rating',
        'age_16+_de_middle_rating',
        'no_age_es_middle_rating',
    ],
)
@allure.description(test_game_card_attributes_in_search_result_mapping)
@allure.severity(severity_level='CRITICAL')
def test_game_card_attributes_in_search_result(driver, config, lang, game, quality_locator, age_rating, platform):
    params = {'query': game, 'fakegeo': USA_WASHINGTON_FAKEGEO} if lang == LANG_EN else {'query': game}
    with allure.step(f'Открытие страницы поиска по запросу "{game}"'):
        driver.get(config.start_url(lang=lang, url=config.SEARCH_URL, params=params))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверяем в найденной по названию карточке аттрибуты рейтинга и возраста'):
        game_card = catalogue_page.get_game_card_by_title(game)
        catalogue_page.get_visible_element(quality_locator, parent_element=game_card)
        if age_rating:
            badge = catalogue_page.get_visible_element(
                CataloguePageLocators.GAME_CARD_AGE_BADGE, parent_element=game_card
            )
            assert badge.text == age_rating, f'Возрастной рейтинг бейджа {badge.text}, а не {age_rating}'
        else:
            catalogue_page.element_invisible(CataloguePageLocators.GAME_CARD_AGE_BADGE, parent_element=game_card)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Простые XSS значения в поле поиска')
@allure.severity(severity_level='CRITICAL')
def test_xss_search(driver, config, platform):
    lang = get_expected_lang(driver)
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_balance_loaded()
    catalogue_page.search_games('<script>alert("XSS")</script>')
    with pytest.raises(NoAlertPresentException):
        driver.switch_to.alert()
    catalogue_page.clear_search_field()
    catalogue_page.search_games('<body onload=alert("something")>')
    with pytest.raises(NoAlertPresentException):
        driver.switch_to.alert()
