import random

import allure
from appium.webdriver import WebElement

from locators.catalogue_locators import CataloguePageLocators
from pages.base_pages import BasePage
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts


class CataloguePages(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    """Class for identical methods between Yandex Games and Playhop.
    If method is common for both sites, just place it here, and it will be inherited by portal's class"""

    @allure.step('Проверка элементов каталога')
    def soft_check_catalogue_elements(self, soft_assert: SoftAsserts):
        """Метод, для проверки каталога софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(CataloguePageLocators.HEADER_LOGO),
            f'Не нашли лого в шапке с локатором {CataloguePageLocators.HEADER_LOGO}',
        )
        soft_assert.assert_true(
            self.is_element_present(CataloguePageLocators.LOGIN_BUTTON),
            f'Не нашли кнопку логина в шапке с локатором {CataloguePageLocators.LOGIN_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(CataloguePageLocators.FEED),
            f'Не нашли фид с приложениями с локатором {CataloguePageLocators.FEED}',
        )

    @allure.step('Получение списка карточек игр в каталоге')
    def get_game_cards(self, feed_block: WebElement = None):
        """Получить все доступные карточки игр целого фида или внутри блока feed_block"""
        cards = self.get_present_elements(CataloguePageLocators.GAME_CARD, parent_element=feed_block)
        return [card for card in cards if card.is_displayed()]

    @allure.step('Открытие случайной игры из каталога')
    def open_random_game(self):
        """
        Метод для открытия произвольной игры из каталога. Работает как с главной, так и из категории/поиска
        """

        feed_block = self.get_visible_element(CataloguePageLocators.GAME_CARD_RECOMMENDED_LIST, timeout=15.0)
        game_cards = self.get_game_cards(feed_block=feed_block)
        random_game = random.choice(game_cards)
        random_game.click()
