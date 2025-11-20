import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.developer_data import MAX_ICONS_LIMIT_IN_LOGO, MIN_GAMES_FOR_16_ICONS_IN_LOGO
from pages.catalogue.catalogue_pages import CommonCataloguePage
from locators.developer_page_locators import DeveloperPageLocators
from locators.catalogue_page_locators import CataloguePageLocators


class DeveloperPage(CommonCataloguePage):
    """Developer page action methods come here"""

    def __init__(self, driver):
        super().__init__(driver)

        assert self.is_element_present(
            DeveloperPageLocators.DEVELOPER_CARD, 10
        ), f'Не нашли элемент с локатором {DeveloperPageLocators.DEVELOPER_CARD}'

    @allure.step('Проверка элементов страницы Разработчика')
    def soft_check_developer_page(self, soft_assert: SoftAsserts):
        """Метод, для проверки страницы разработчика софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(DeveloperPageLocators.DEVELOPER_NAME),
            f'Не нашли имя разработчика с локатором {DeveloperPageLocators.DEVELOPER_NAME}',
        )
        soft_assert.assert_true(
            self.is_element_present(DeveloperPageLocators.DEVELOPER_TOTAL_GAMES),
            f'Не нашли кол-во игр разработчика с локатором {DeveloperPageLocators.DEVELOPER_TOTAL_GAMES}',
        )

    @allure.step('Проверка отображения игрового рейтинга в играх на странице разработчика')
    def soft_check_developer_page_rating(self, soft_assert: SoftAsserts):
        """Метод для проверки отоображения игрового рейтинга на странице разработчика софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            len(self.driver.find_elements(*CataloguePageLocators.GAME_CARD_QUALITY_BADGE)) >= 2,
            f'На странице разработчика нашли менее 2 элементов с локатором {CataloguePageLocators.GAME_CARD_QUALITY_BADGE}',
        )

    @allure.step('Проверка наличия иконки разработчика')
    def assert_developer_icon_is_present(self):
        assert self.is_element_present(
            DeveloperPageLocators.DEVELOPER_ICON
        ), f'Не нашли иконку разработчика с локатором {DeveloperPageLocators.DEVELOPER_ICON}'

    @allure.step('Проверка отсутствия иконки разработчика')
    def assert_developer_icon_is_not_present(self):
        self.element_invisible(DeveloperPageLocators.DEVELOPER_ICON)

    @allure.step('Получение всего числа игр на странице разработчика')
    def get_developer_games_count(self) -> int:
        counter_element = self.get_visible_element(DeveloperPageLocators.DEVELOPER_TOTAL_GAMES)
        return int(counter_element.text.split(' ')[0])

    @allure.step('Проверка числа иконок игр в логотипе разработчика')
    def assert_games_icons_count(self):
        total_count = self.get_developer_games_count()
        icons_count = len(self.get_visible_elements(DeveloperPageLocators.LOGO_GAME_ICON))
        if total_count < MIN_GAMES_FOR_16_ICONS_IN_LOGO:
            assert (
                icons_count == total_count
            ), f'Число иконок в логотипе должно соответствовать числу игр, если их меньше {MIN_GAMES_FOR_16_ICONS_IN_LOGO}'
        else:
            assert (
                icons_count == MAX_ICONS_LIMIT_IN_LOGO
            ), f'Число иконок в логотипе должно быть {MAX_ICONS_LIMIT_IN_LOGO}, если игр {MIN_GAMES_FOR_16_ICONS_IN_LOGO} или больше'
