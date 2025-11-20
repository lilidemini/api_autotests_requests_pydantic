import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.langs_domains import LANG_EN
from data.services_config_data import MAIN_SERVICES, ServiceNames
from mapping.catalogue.localisation_mapping import test_catalogue_eng_browser_mapping
from pages.catalogue.catalogue_pages import CataloguePage


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_catalogue_eng_browser_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_catalogue_eng_browser(driver, config, platform):
    with allure.step('Открытие каталога с en языком браузера'):
        driver.get(config.start_url(url=config.MAIN_URL_COM))
        catalogue_page = CataloguePage(driver)
    catalogue_page.check_current_html_language(LANG_EN)
    catalogue_page.wait_url_does_not_include('lang=')
    catalogue_page.check_lang_selector(lang_name='English')
    soft_assert = SoftAsserts()
    catalogue_page.soft_check_main_elements_translation(soft_assert, LANG_EN)
    soft_assert.assert_all()
