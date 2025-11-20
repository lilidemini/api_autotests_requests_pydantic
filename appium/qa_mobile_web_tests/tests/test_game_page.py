import time

import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from pages.catalogue_pages import CataloguePages
from pages.game_pages import GamePages


@allure.description('Проверка открытия страницы игры')
def test_open_game_page(driver):
    with allure.step('Открытие страницы каталога'):
        driver.get('https://yandex.ru/games/')
        catalogue = CataloguePages(driver)
    catalogue.open_random_game()
    catalogue.switch_to_window(-1)
    game_page = GamePages(driver)
    soft = SoftAsserts()
    game_page.soft_check_game_page_elements(soft_assert=soft)
    soft.assert_all()
    game_page.skip_guard()
