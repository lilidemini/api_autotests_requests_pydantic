import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from locators.catalogue_page_locators import CategoryHubPageLocators
from pages.catalogue.catalogue_pages import CataloguePage
from data.services_config_data import DEFAULT_SERVICE_LIST


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка элементов на хабовой странице категорий')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_check_description_of_category_hub_page(driver, config, platform):
    with allure.step('Открываем страницу хабовой страницы тегов'):
        driver.get(config.start_url(url=config.HUB_CATEGORY_PAGE_URL))
    with allure.step('Проверяем отображение элементов на странице'):
        category_page = CataloguePage(driver)
        soft = SoftAsserts()
        category_page.soft_check_header_elements(soft_assert=soft)
        category_page.soft_check_sidebar(soft_assert=soft)
        soft.assert_true(
            category_page.is_element_present(CategoryHubPageLocators.CATEGORY_LIST, 5),
            f'Не нашли список категорий с локатором {CategoryHubPageLocators.CATEGORY_LIST}',
        )
        category_page.soft_check_footer(soft)
        soft.assert_all()
