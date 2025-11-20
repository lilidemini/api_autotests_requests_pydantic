import allure
from locators.game_page_locators import GamePageLocators
from pages.base_pages import BasePage
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts


class GamePages(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    """Class for identical methods between Yandex Games and Playhop.
    If method is common for both sites, just place it here, and it will be inherited by portal's class"""

    @allure.step('Проверка элементов страницы игры')
    def soft_check_game_page_elements(self, soft_assert: SoftAsserts):
        """Метод, для проверки страницы игры софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(GamePageLocators.PLAY_BUTTON, timeout=7.0),
            f'Не нашли кнопку "Играть" в гарде с локатором {GamePageLocators.PLAY_BUTTON}',
        )

    @allure.step('Получение списка карточек игр в каталоге')
    def skip_guard(self):
        """Получить все доступные карточки игр целого фида или внутри блока feed_block"""
        self.element_clickable(GamePageLocators.PLAY_BUTTON).click()
        self.element_invisible(GamePageLocators.PLAY_BUTTON)
