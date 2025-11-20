import time

import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from pages.catalogue_pages import CataloguePages


@allure.description('Открытие каталога')
def test_open_catalogue_page(driver):
    with allure.step('Открытие страницы каталога'):
        driver.get('https://yandex.ru/games/')
        catalogue_page = CataloguePages(driver)
        soft = SoftAsserts()
        catalogue_page.soft_check_catalogue_elements(soft_assert=soft)
        soft.assert_all()
