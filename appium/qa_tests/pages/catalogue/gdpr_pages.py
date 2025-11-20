import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from locators.game_page_locators import GamePageLocators, PlayhopGamePageLocators
from locators.international_common_locators import InternationalCommonPageLocators
from locators.main_page_locators import (
    MainPageLocators,
    PlayhopMainPageLocators,
)

from pages.base_pages import BasePage


class GamesGoogleGdpr(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            InternationalCommonPageLocators.GOOGLE_GDPR_DIALOG, 15
        ), f'Не нашли элемент с локатором {InternationalCommonPageLocators.GOOGLE_GDPR_DIALOG}'

    @allure.step('Проверка элементов GDPR плашки')
    def soft_check_google_gdpr(self, soft_assert: SoftAsserts):
        """Метод, для проверки попапа отключения рекламы софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(InternationalCommonPageLocators.GOOGLE_GDPR_CONSENT_BUTTON),
            f'Не нашли кнопку "Consent" в gdpr с локатором {InternationalCommonPageLocators.GOOGLE_GDPR_CONSENT_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(InternationalCommonPageLocators.GOOGLE_GDPR_MANAGE_OPTIONS_BUTTONS),
            f'Не нашли кнопку "Manage options" в gdpr с локатором {InternationalCommonPageLocators.GOOGLE_GDPR_MANAGE_OPTIONS_BUTTONS}',
        )
        soft_assert.assert_true(
            self.is_element_present(InternationalCommonPageLocators.GOOGLE_GDPR_OVERLAY, 20),
            f'Не нашли кнопку overlay в gdpr с локатором {InternationalCommonPageLocators.GOOGLE_GDPR_OVERLAY}',
        )

    @allure.step('Принятие Google GDPR и проверка, что GDPR исчез')
    def accept_google_gdpr(self):
        self.click_retry(InternationalCommonPageLocators.GOOGLE_GDPR_CONSENT_BUTTON)
        self.element_invisible(InternationalCommonPageLocators.GOOGLE_GDPR_CONSENT_BUTTON, 15)

    @allure.step('Попытка кликнуть на лого сервиса в шапке через оверлей GDPR и проверка, что окно GDPR не закрыто')
    def try_to_click_miss_gdpr(self, game_page=False):
        if self.driver.is_int_service:
            logo_locator = (
                PlayhopGamePageLocators.HEADER_SERVICE_LOGO if game_page else PlayhopMainPageLocators.HEADER_LOGO
            )
        else:
            logo_locator = GamePageLocators.HEADER_SERVICE_LOGO if game_page else MainPageLocators.HEADER_SINGLE_LOGO
        logo_element = self.get_visible_element(logo_locator)
        self.click_center(logo_element)
        self.get_visible_element(InternationalCommonPageLocators.GOOGLE_GDPR_CONSENT_BUTTON)
