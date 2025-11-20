import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from utilities.common.utils import get_expected_lang
from utilities.seo.seo_helpers import check_for_loading_app_page
from data.games import GAME_1212_APP_ID
from pages.catalogue.catalogue_pages import CataloguePage
from pages.app_pages import AppPage
from locators.app_page_locators import AppPageLocators
from mapping.seo_main_page import test_seo_components_main_page_mapping
from data.services_config_data import DEFAULT_SERVICE_LIST


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_seo_components_main_page_mapping)
@allure.severity(severity_level='CRITICAL')
def test_seo_components_main_page(driver, config):
    lang = get_expected_lang(driver)
    with allure.step('Открытие главной страницы каталога'):
        driver.get(config.start_url(lang=lang))
        catalogue_page = CataloguePage(driver)
    soft_assert = SoftAsserts()
    catalogue_page.soft_check_seo_components_main_page(soft_assert, lang=lang)
    soft_assert.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
@allure.description('Проверка значения атрибута loading в картинках similar games модалки Инфо об игре')
def test_img_loading_catalogue(driver, config, platform):
    expected_loading_attr = 'lazy'
    locator_img = AppPageLocators.SIMILAR_GAMES_IMG
    with allure.step('Открытие модалки "Инфо об игре"'):
        driver.get(config.start_url(app_param=GAME_1212_APP_ID))
        app_page = AppPage(driver)
    app_page.wait_for_complete_page_load()
    check_for_loading_app_page(app_page, expected_loading_attr, locator_img)
