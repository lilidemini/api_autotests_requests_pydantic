import allure
import pytest

from data.langs_domains import DEFAULT_LANGS
from locators.left_menu_page_locators import LeftMenuPageLocators
from data.games import CASINO_DISCLAIMER
from data.services_config_data import DEFAULT_SERVICE_LIST, DISTRIB_SERVICES
from mapping.catalogue.casino_mapping import (
    test_casino_game_info_disclaimer_mapping,
    test_casino_catalogue_disclaimer_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_casino_game_info_disclaimer_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_casino_game_info_disclaimer(driver, config, lang, platform):
    with allure.step('Открываем страницу с информацией о Казино игре в каталоге'):
        driver.get(config.start_url(lang=lang, url=config.GAME_INFO_WITH_CASINO))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверяем, что текст дисклеймера в категории "Казино" соответствует ожидаемому'):
        disclaimer_text = catalogue_page.casino_disclaimer_text_on_game_info_page(lang)
        assert (
            disclaimer_text == CASINO_DISCLAIMER[lang]
        ), f'Текст дисклеймера не совпадает. Эталонный текст дисклеймера: "{CASINO_DISCLAIMER[lang]}"'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@allure.description(test_casino_catalogue_disclaimer_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_casino_catalogue_disclaimer(driver, config, lang, platform):
    with allure.step('Переходим на категорию Казино'):
        driver.get(config.start_url(lang=lang, url=config.CASINO_URL))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверяем, что текст дисклеймера в категории "Казино" соответствует ожидаемому'):
        disclaimer_text = catalogue_page.casino_disclaimer_text_on_catalogue()
        assert (
            disclaimer_text == CASINO_DISCLAIMER[lang]
        ), f'Текст дисклеймера не совпадает. Эталонный текст дисклеймера: "{CASINO_DISCLAIMER[lang]}"'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Отсутствие категории "Казино" в меню при параметре маркетинга')
@allure.severity(severity_level='CRITICAL')
def test_categories_to_exclude_in_menu(driver, config, lang, platform):
    params = {'categories_to_exclude': '135'}
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(url=config.MAIN_URL, lang=lang, params=params))
        catalogue_page = CataloguePage(driver)
    catalogue_page.expand_all_categories_and_tags()
    with allure.step('Проверка отсутствия категории "Казино"'):
        catalogue_page.element_invisible(LeftMenuPageLocators.CASINO_CATEGORY)
