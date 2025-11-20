import allure
from webview.locators.catalogue_locators import CataloguePageLocators
from webview.pages.base_pages import BasePage
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts


class CataloguePages(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    """Class for identical methods between Yandex Games and Playhop.
    If method is common for both sites, just place it here, and it will be inherited by portal's class"""

    @allure.step('Проверка элементов каталога в приложении')
    def soft_check_catalogue_elements(self, soft_assert: SoftAsserts):
        """Метод, для проверки каталога приложения софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        self.driver.switch_to.context('WEBVIEW_ru.yandex.games')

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
