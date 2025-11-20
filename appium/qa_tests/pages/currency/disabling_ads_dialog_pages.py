import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from locators.game_page_locators import GamePageMobileDisablingAdsLocators
from pages.base_pages import BasePage


class GamesMobileDisablingAdsDialog(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

        assert self.is_element_present(
            GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_MOBILE
        ), f'Не нашли элемент с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_MOBILE}'

        self.driver.switch_to.default_content()

    @allure.step('Проверка ключевых элементов окна отключения рекламы на тачах')
    def soft_check_elements_on_disable_ads_dialog_mobile(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов окна отключения рекламы софт-ассертами на тачах.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_HIDE_MOBILE),
            f'Не нашли палочку сверху шторы для закрытия с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_HIDE_MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_ICON_MOBILE),
            f'Не нашли иконку отключения рекламы с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_ICON_MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_HEADER_MOBILE),
            f'Не нашли заголовок "Отключение рекламы на 24 часа" с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_HEADER_MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_WRAPPER_MOBILE),
            f'Не нашли блок с ценой с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_WRAPPER_MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_PRICE_MOBILE),
            f'Не нашли цену за сколько покупаем с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_PRICE_MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_YAN_ICON_MOBILE),
            f'Не нашли значок валюты у цены с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_YAN_ICON_MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_DESCRIPTION_MOBILE),
            f'Не нашли описание где отключается реклама с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_DESCRIPTION_MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_CURRENCY_BALANCE_MOBILE
            ),
            f'Не нашли текущий баланс с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_CURRENCY_BALANCE_MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_ERROR_BLOCK_MOBILE),
            f'Не нашли текст "Для совершения покупки необходимо авторизоваться" с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_ERROR_BLOCK_MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_BUTTON_MOBILE),
            f'Не нашли кнопку "Авторизоваться" с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_BUTTON_MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_DESCRIPTION_MOBILE
            ),
            f'Не нашли текст "Вход с логином надежно сохранит прогресс.." с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_DESCRIPTION_MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(
                GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_ENTER_BUTTON_MOBILE
            ),
            f'Не нашли кнопку "Войти" с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_ENTER_BUTTON_MOBILE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_CLOSE_BUTTON_MOBILE),
            f'Не нашли крестик закрытия с локатором {GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_CLOSE_BUTTON_MOBILE}',
        )

    @allure.step('Нажимаем на крестик')
    def click_close_button_mobile(self):
        self.element_clickable(GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_CLOSE_BUTTON_MOBILE).click()
