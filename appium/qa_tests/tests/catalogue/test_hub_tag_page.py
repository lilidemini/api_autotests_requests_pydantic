import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from pages.catalogue.catalogue_pages import CataloguePage
from data.services_config_data import DEFAULT_SERVICE_LIST
from locators.catalogue_page_locators import HubTagPageLocators


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка элементов на хабовой странице тегов')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_check_elements_on_hub_tag_page(driver, config, platform):
    with allure.step('Открываем страницу хабовой страницы тегов'):
        driver.get(config.start_url(url=config.HUB_TAG_PAGE_URL))
    with allure.step('Проверяем отображение элементов на странице'):
        hub_page = CataloguePage(driver)
        soft = SoftAsserts()
        hub_page.soft_check_header_elements(soft_assert=soft)
        hub_page.soft_check_sidebar(soft_assert=soft)
        soft.assert_true(
            hub_page.is_element_present(HubTagPageLocators.TAGS_LIST, 5),
            f'Не нашли список тегов с локатором {HubTagPageLocators.TAGS_LIST}',
        )
        hub_page.soft_check_footer(soft)
        soft.assert_all()
