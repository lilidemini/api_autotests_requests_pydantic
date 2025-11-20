import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from locators.catalogue_page_locators import CataloguePageLocators
from locators.left_menu_page_locators import LeftMenuPageLocators
from locators.main_page_locators import MainPageLocators
from locators.pumpkin_page_locators import PumpkinPageLocators
from pages.base_pages import BasePage


class PumpkinCataloguePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Проверка элементов страницы каталога в тыкве')
    def soft_check_elements_pumpkin_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки элементов на странице в тыкве софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(MainPageLocators.HEADER_GENERAL_LOGO),
            f'Не нашли лого в шапке с локатором {MainPageLocators.HEADER_GENERAL_LOGO}',
        )
        soft_assert.assert_true(
            self.is_element_present(MainPageLocators.TO_ALL_GAMES),
            f'Не нашли кнопку "Все игры" в шапке с локатором {MainPageLocators.TO_ALL_GAMES}',
        )
        soft_assert.assert_true(
            self.is_element_present(CataloguePageLocators.SEARCH_INPUT),
            f'Не нашли строку поиска в шапке с локатором {CataloguePageLocators.SEARCH_INPUT}',
        )
        soft_assert.assert_false(
            self.is_element_present(LeftMenuPageLocators.PROMOS_CATEGORY, timeout=2.0),
            f'Ожидали, что категория "Скидкии и акции" с локатором {LeftMenuPageLocators.PROMOS_CATEGORY} будет скрыта на странице тыквы',
        )
        soft_assert.assert_false(
            self.is_element_present(LeftMenuPageLocators.NEW_CATEGORY, timeout=2.0),
            f'Ожидали, что категория "Новые" с локатором {LeftMenuPageLocators.NEW_CATEGORY} будет скрыта на странице тыквы',
        )
        soft_assert.assert_false(
            self.is_element_present(LeftMenuPageLocators.EDITORS_CHOICE, timeout=2.0),
            f'Ожидали, что категория "Популярные" с локатором {LeftMenuPageLocators.EDITORS_CHOICE} будет скрыта на странице тыквы',
        )
        soft_assert.assert_false(
            self.is_element_present(CataloguePageLocators.PLAYED_GAME_HEADER, timeout=2.0),
            f'Ожидали, что блок "Мои игры" с локатором {CataloguePageLocators.PLAYED_GAME_HEADER} будет скрыт на странице тыквы',
        )
        soft_assert.assert_true(
            self.is_element_present(CataloguePageLocators.FEED_BLOCK_SUGGESTED),
            f'Не нашли блок "Рекомендованные" с локатором {CataloguePageLocators.FEED_BLOCK_SUGGESTED} на странице тыквы',
        )

    @allure.step('Проверка элементов страницы ошибки в тыкве')
    def soft_check_elements_pumpkin_error_page(self, soft_assert: SoftAsserts):
        soft_assert.assert_true(
            self.is_element_present(PumpkinPageLocators.PUMPKIN_LOGO),
            f'Не нашли лого на странице ошибки в тыкве {PumpkinPageLocators.PUMPKIN_LOGO}',
        )
        soft_assert.assert_true(
            self.is_element_present(PumpkinPageLocators.PUMPKIN_ERROR_INFO),
            f'Не нашли надпись "Что-то пошло не так" {PumpkinPageLocators.PUMPKIN_ERROR_INFO}',
        )
        soft_assert.assert_true(
            self.is_element_present(PumpkinPageLocators.PUMPKIN_RELOAD_LINK),
            f'Не нашли кнопку "Обновить" на странице ошибки тыквы {PumpkinPageLocators.PUMPKIN_RELOAD_LINK}',
        )
