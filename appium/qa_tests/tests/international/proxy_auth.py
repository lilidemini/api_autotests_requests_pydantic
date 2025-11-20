import allure
import pytest

from data.services_config_data import DEFAULT_SERVICE_LIST
from locators.catalogue_page_locators import CataloguePageLocators
from locators.main_page_locators import MainPageLocators
from mapping.international.proxy_auth_mapping import test_login_user_mapping
from pages.catalogue.catalogue_pages import CataloguePage
from utilities.login.login_user import click_login_button, login_user


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_login_user_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_login_user(driver, config, platform):
    lang = driver.service_config.default_int_lang
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=lang))
        catalogue_page = CataloguePage(driver)
    click_login_button(catalogue_page)
    login_user(driver, lang=lang, full=True)
    catalogue_page = CataloguePage(driver)
    catalogue_page.get_visible_element(CataloguePageLocators.HEADER_USER_PIC)
    catalogue_page.element_invisible(MainPageLocators.LOGIN_BUTTON)
    catalogue_page.number_of_windows_to_be(1)
    current_lang = catalogue_page.get_current_lang_attr()
    assert current_lang == lang, f'Ожидался язык страницы {lang}, получен {current_lang}'
