import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from locators.catalogue_page_locators import NoAdsPopupLocators
from pages.base_pages import BasePage


class NoAdsPopup(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            NoAdsPopupLocators.NO_ADS_POPUP, 10
        ), f'Не нашли элемент с локатором {NoAdsPopupLocators.NO_ADS_POPUP}'

    @allure.step('Проверка элементов окна отключения рекламы')
    def soft_check_no_ads_popup(self, soft_assert: SoftAsserts):
        """Метод, для проверки попапа отключения рекламы софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(NoAdsPopupLocators.NO_ADS_POPUP_TEXT),
            f'Не нашли заголовок попапа отключения рекламы с локатором {NoAdsPopupLocators.NO_ADS_POPUP_TEXT}',
        )
        soft_assert.assert_true(
            self.is_element_present(NoAdsPopupLocators.NO_ADS_POPUP_CLOSE),
            f'Не нашли кнопку закрытия попапа отключения рекламы с локатором {NoAdsPopupLocators.NO_ADS_POPUP_CLOSE}',
        )

    @allure.step('Клик по плашке')
    def click_on_dialog(self):
        self.element_clickable(NoAdsPopupLocators.NO_ADS_POPUP).click()

    @allure.step('Закрытие плашки')
    def close_popup(self):
        self.element_clickable(NoAdsPopupLocators.NO_ADS_POPUP_CLOSE).click()
        self.element_invisible(NoAdsPopupLocators.NO_ADS_POPUP)
