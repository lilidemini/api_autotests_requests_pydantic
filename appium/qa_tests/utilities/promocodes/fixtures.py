import allure
import pytest

from pages.catalogue.catalogue_pages import CataloguePage
from pages.promocodes_page import Promocodes
from data.promocodes import PROMOCODE_FOR_NO_ADS_1212_TEST, PROMOCODE_FOR_NO_ADS_1212_PROD


@pytest.fixture
def open_activation_valid_promocode_modal(driver, config):
    """
    Фикстура открывает модальное окно промокодов (в данном случае в сайдбаре каталога, нам это неважно),
    вводит промокод и кликает на кнопку "Использовать". Тем самым открывает второе модальное окно во флоу промокодов
    с кнопками "Активировать" и "Отмена".
    Возвращает promocodes_modal page.
    """
    if 'prestable' in config.MAIN_URL or 'games-test' in config.MAIN_URL:
        promocode_value = PROMOCODE_FOR_NO_ADS_1212_TEST
    else:
        promocode_value = PROMOCODE_FOR_NO_ADS_1212_PROD
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    catalogue_page.open_sidebar_if_needed()
    catalogue_page.expand_all_categories_and_tags()
    catalogue_page.click_promocodes_button_in_catalogue_sidebar()
    promocodes_modal = Promocodes(driver)
    promocodes_modal.enter_promocode(promocode_value)
    promocodes_modal.click_promocodes_using_button()
    return promocodes_modal
