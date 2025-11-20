import allure
import pytest

from data.langs_domains import DEFAULT_LANGS
from data.profile import EU_COUNTER_TEXT
from data.services_config_data import ServiceNames, XSOLLA_AUTH_SERVICES
from locators.profile_page_locators import PlayhopProfilePageLocators
from mapping.international.proxy_profile_mapping import test_profile_eu_users_count_is_visible_mapping
from pages.profile_pages import ProfilePage


@pytest.mark.applicable_services(*XSOLLA_AUTH_SERVICES)
@allure.description(test_profile_eu_users_count_is_visible_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_profile_eu_users_count_is_visible(driver, config, platform):
    lang = driver.service_config.default_int_lang
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(url=config.PROFILE_URL, lang=lang))
        profile_page = ProfilePage(driver)
    with allure.step('Отображение текста в блоке и счетчика пользователей'):
        profile_page.get_visible_element(PlayhopProfilePageLocators.PROFILE_WIDGET_EU_USER_COUNTER_BLOCK)
        profile_page.element_contains_text(
            PlayhopProfilePageLocators.PROFILE_WIDGET_EU_USER_COUNTER_TEXT, EU_COUNTER_TEXT[lang]
        )
        profile_page.get_visible_element(PlayhopProfilePageLocators.PROFILE_WIDGET_EU_USER_COUNTER)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # only yandex check
@allure.description('В яндексе отсутствует блок с количеством пользователей EU региона')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_profile_eu_users_count_is_not_visible_in_yandex(driver, config, platform, lang):
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(url=config.PROFILE_URL, lang=lang))
        profile_page = ProfilePage(driver)
    with allure.step('Отображение блока с количеством пользователей EU региона'):
        profile_page.element_invisible(PlayhopProfilePageLocators.PROFILE_WIDGET_EU_USER_COUNTER_BLOCK)
