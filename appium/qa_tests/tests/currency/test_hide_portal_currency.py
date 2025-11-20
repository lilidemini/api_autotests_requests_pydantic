import allure
import pytest

from locators.catalogue_page_locators import CataloguePageLocators
from locators.game_page_locators import GamePageLocators
from locators.passport_locators import PassportMenuLocators
from locators.profile_page_locators import ProfilePageLocators
from mapping.currency.hide_portal_currency_mapping import (
    test_no_currency_in_profile_mapping,
    test_no_currency_in_catalog_not_auth_mapping,
    test_no_currency_in_game_header_mapping,
    test_no_currency_in_catalog_auth_mapping,
    test_mobile_no_currency_game_menu_mapping,
)
from pages.profile_pages import ProfilePage
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login', [True, False])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_no_currency_in_profile_mapping)
def test_no_currency_in_profile(driver, config, lang, platform, is_login, open_catalogue_page):
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL, params={'flags': '{"hide_portal_currency": true}'}))
        profile_page = ProfilePage(driver)
    with allure.step('Проверка, что портальная валюта не отображается в шапке'):
        profile_page.element_invisible(CataloguePageLocators.PORTAL_CURRENCY)
    with allure.step('Проверка, что виджет "Отключить рекламу" не отображается на странице профиля'):
        profile_page.element_invisible(ProfilePageLocators.ADV_DISABLE)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login', [False])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_no_currency_in_catalog_not_auth_mapping)
def test_no_currency_in_catalog_not_auth(driver, config, lang, platform, is_login, catalogue_page_with_hiding_currency):
    with allure.step('Открытие каталога и проверка, что валюта не отображается на странице каталога'):
        catalogue_page_with_hiding_currency.element_invisible(CataloguePageLocators.PORTAL_CURRENCY)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login', [True])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_no_currency_in_catalog_auth_mapping)
def test_no_currency_in_catalog_auth(driver, config, lang, platform, is_login, catalogue_page_with_hiding_currency):
    with allure.step('Открытие каталога и проверка, что валюта не отображается на странице каталога'):
        catalogue_page_with_hiding_currency.element_invisible(CataloguePageLocators.PORTAL_CURRENCY)
    passport_popup = catalogue_page_with_hiding_currency.open_passport_popup()
    with allure.step('Проверка, что валюта в попапе не отображается'):
        passport_popup.element_invisible(PassportMenuLocators.USER_PASSPORT_MENU_BALANCE)
        passport_popup.element_invisible(PassportMenuLocators.USER_PASSPORT_MENU_BALANCE_CURRENCY_REFILL)
    with allure.step('Проверка, что кнопка "Отключить рекламу" в попапе не отображается'):
        passport_popup.element_invisible(PassportMenuLocators.USER_PASSPORT_MENU_DISABLE_ADS)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login', [True, False])
@allure.description(test_no_currency_in_game_header_mapping)
def test_no_currency_in_game_header(driver, config, lang, is_login, game_page_with_hiding_currency):
    with allure.step('Проверка, что портальная валюта в шапке не отображается'):
        game_page_with_hiding_currency.element_invisible(GamePageLocators.HEADER_BALANCE)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login', [True, False])
@allure.description(test_mobile_no_currency_game_menu_mapping)
def test_mobile_no_currency_game_menu(driver, config, lang, is_login, game_page_with_hiding_currency):
    game_page_with_hiding_currency.click_menu_button()
    with allure.step('Проверка, что портальная валюта в меню шапки не отображается'):
        game_page_with_hiding_currency.element_invisible(GamePageLocators.MENU_BALANCE_BTN)
