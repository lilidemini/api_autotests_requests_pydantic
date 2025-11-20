import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST
from mapping.catalogue.pumpkin_page_mapping import (
    test_displaying_pumpkin_main_page_mapping,
    test_displaying_pumpkin_search_page_mapping,
    test_displaying_pumpkin_profile_page_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.pumpkin_pages import PumpkinCataloguePage

PUMPKIN_PARAM = {'pumpkin': 'true'}


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_displaying_pumpkin_main_page_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_displaying_pumpkin_main_page(driver, config, lang):
    with allure.step('Открываем главную страницу в тыкве'):
        driver.get(config.start_url(params=PUMPKIN_PARAM))
    pumpkin_page = PumpkinCataloguePage(driver)
    soft = SoftAsserts()
    pumpkin_page.soft_check_elements_pumpkin_page(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_displaying_pumpkin_search_page_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_displaying_pumpkin_search_page(driver, config, lang):
    with allure.step('Открываем главную страницу в тыкве'):
        driver.get(config.start_url(params=PUMPKIN_PARAM))
    CataloguePage(driver).search_games('ежики')
    pumpkin_page = PumpkinCataloguePage(driver)
    soft = SoftAsserts()
    pumpkin_page.soft_check_elements_pumpkin_error_page(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_displaying_pumpkin_profile_page_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_displaying_pumpkin_profile_page(driver, config, lang):
    with allure.step('Открываем главную страницу в тыкве'):
        driver.get(config.start_url(url=config.PROFILE_URL, params=PUMPKIN_PARAM))

    pumpkin_page = PumpkinCataloguePage(driver)

    soft = SoftAsserts()
    pumpkin_page.soft_check_elements_pumpkin_error_page(soft_assert=soft)
    soft.assert_all()
