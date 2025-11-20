import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from pages.catalogue.catalogue_pages import CommonCataloguePage

from locators.catalogue_page_locators import CataloguePageLocators
from locators.main_page_locators import (
    MainPageLocators,
    TvMainPageLocators,
)


class TvCataloguePage(CommonCataloguePage):
    """TV Games Catalogue page action methods come here"""

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            CataloguePageLocators.FEED
        ), f'Не нашли элемент с локатором {CataloguePageLocators.FEED}'

    @allure.step('Проверка элементов страницы каталога ТВ')
    def soft_check_header_tv_elements(self, soft_assert: SoftAsserts):
        """Метод, для проверки хедера софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(CataloguePageLocators.HEADER),
            f'Не нашли шапку с локатором {CataloguePageLocators.HEADER}',
        )
        soft_assert.assert_true(
            self.is_element_present(MainPageLocators.HEADER_GENERAL_LOGO),
            f'Не нашли лого в шапке с локатором {MainPageLocators.HEADER_GENERAL_LOGO}',
        )
        soft_assert.assert_true(
            self.is_element_present(TvMainPageLocators.HEADER_TV_SUP_BTN, 10),
            f'Не нашли кнопку "Помощь" в шапке с локатором {TvMainPageLocators.HEADER_TV_SUP_BTN}',
        )
        soft_assert.assert_true(
            self.is_element_present(MainPageLocators.HEADER_SINGLE_LOGO),
            f'Не нашли лого в шапке с локатором {MainPageLocators.HEADER_SINGLE_LOGO}',
        )

    @allure.step('Получение списка карточек игр в поиске')
    def get_search_feed_cards(self):
        result_items = self.driver.find_elements(*CataloguePageLocators.GAME_CARD)
        return result_items

    @allure.step('Получение результатов поиска')
    def get_search_feed_results(self):
        search_feed_elements = self.get_search_feed_cards()
        return [
            self.get_visible_element(CataloguePageLocators.GAME_CARD_TITLE, parent_element=element).text
            for element in search_feed_elements
        ]
