from locators.external_elements_locators import UtilityLocators
from pages.base_pages import BasePage


def get_version_from_url(url: str):
    return str([x for x in url.split('/') if 'v' in x])


def get_version(driver):
    page = BasePage(driver)
    version = get_version_from_url(page.get_present_element(UtilityLocators.VERSION_INDEX).get_attribute('href'))
    return version
