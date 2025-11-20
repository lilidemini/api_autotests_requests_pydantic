import allure
import pytest

from locators.catalogue_page_locators import CategoryHubPageLocators, CataloguePageLocators
from mapping.seo_pages_for_robots_mapping import (
    test_seo_meta_values_for_robots_on_main_page_mapping,
    test_seo_meta_values_for_robots_on_category_page_mapping,
    test_seo_meta_values_for_robots_on_tag_page_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from utilities.common.utils import set_user_agent
from data.services_config_data import ServiceNames
from data.user_agents.bots import BOTS_USER_AGENT
from data import seo_data


@pytest.mark.applicable_services(ServiceNames.PLAYHOP)
@allure.description(test_seo_meta_values_for_robots_on_main_page_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', ['fr'])
def test_seo_meta_values_for_robots_on_main_page(driver, config, lang):
    actual_header_locator = CategoryHubPageLocators.SEO_HEADER
    expected_h1_header = seo_data.META_HEADER_ON_MAIN_PAGE[lang]
    expected_title = seo_data.META_TITLE_ON_MAIN_PAGE[lang]
    expected_description = seo_data.META_DESCRIPTION_ON_MAIN_PAGE[lang]
    with allure.step('Открытие страницы каталога'):
        set_user_agent(config, driver, BOTS_USER_AGENT['GOOGLEBOT'])
        driver.get(config.start_url(lang=lang, url=config.MAIN_URL, straight=True))
        hub_page = CataloguePage(driver)
    hub_page.check_seo_text_for_robot(actual_header_locator, expected_h1_header, expected_title, expected_description)


@pytest.mark.applicable_services(ServiceNames.PLAYHOP)
@allure.description(test_seo_meta_values_for_robots_on_category_page_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', ['fr'])
def test_seo_meta_values_for_robots_on_category_page(driver, config, lang):
    actual_header_locator = CataloguePageLocators.FEED_SECTION_NAME
    expected_h2_header = seo_data.META_HEADER_ON_POPULAR_CATEGORY_PAGE[driver.games_service][lang]
    expected_title = seo_data.META_TITLE_ON_POPULAR_CATEGORY_PAGE[lang]
    expected_description = seo_data.META_DESCRIPTION_ON_POPULAR_CATEGORY_PAGE[lang]
    with allure.step('Открытие страницы категории'):
        set_user_agent(config, driver, BOTS_USER_AGENT['GOOGLEBOT'])
        driver.get(config.start_url(lang=lang, url=config.EDITORS_CHOICE_URL, straight=True))
        category_page = CataloguePage(driver)
    category_page.check_seo_text_for_robot(
        actual_header_locator,
        expected_h2_header,
        expected_title,
        expected_description,
    )


@pytest.mark.applicable_services(ServiceNames.PLAYHOP)
@allure.description(test_seo_meta_values_for_robots_on_tag_page_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', ['fr'])
def test_seo_meta_values_for_robots_on_tag_page(driver, config, lang):
    actual_header_locator = CataloguePageLocators.FEED_SECTION_NAME
    expected_h2_header = seo_data.META_HEADER_ON_TAG_PAGE[lang]
    expected_title = seo_data.META_TITLE_ON_TAG_PAGE[lang]
    expected_description = seo_data.META_DESCRIPTION_ON_TAG_PAGE[driver.games_service][lang]
    with allure.step('Открытие страницы тега'):
        set_user_agent(config, driver, BOTS_USER_AGENT['GOOGLEBOT'])
        driver.get(config.start_url(lang=lang, url=config.CAR_TAG_URL, straight=True))
        category_page = CataloguePage(driver)
    category_page.check_seo_text_for_robot(
        actual_header_locator,
        expected_h2_header,
        expected_title,
        expected_description,
    )
