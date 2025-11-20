import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from utilities.common.utils import insert_data_into_locator
from locators.disabling_ads_tariffs_locators import AdvDisablingTariffsLocators
from pages.base_pages import BasePage


class DisablingAdsTariffsDialog(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

        assert self.is_element_present(
            AdvDisablingTariffsLocators.POPUP
        ), f'Не нашли попап выбора тарифа отключения рекламы с локатором {AdvDisablingTariffsLocators.POPUP}'
        if driver.is_mobile:
            self.get_visible_element(AdvDisablingTariffsLocators.POPUP_ALREADY_OPEN, 6)

    @allure.step('Проверка ключевых элементов попапа выбора тарифа отключения рекламы')
    def soft_check_elements_on_disable_ads_tariffs(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов окна отключения рекламы софт-ассертами на тачах.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(AdvDisablingTariffsLocators.CONTINUE_BUTTON),
            f'Не нашли кнопку "Продолжить" с локатором {AdvDisablingTariffsLocators.CONTINUE_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdvDisablingTariffsLocators.ONE_DAY_TARIFF),
            f'Не нашли опцию "Отключение на 24 часа" с локатором {AdvDisablingTariffsLocators.ONE_DAY_TARIFF}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdvDisablingTariffsLocators.ONE_MONTH_TARIFF),
            f'Не нашли опцию "Отключение на 30 дней" с локатором {AdvDisablingTariffsLocators.ONE_MONTH_TARIFF}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdvDisablingTariffsLocators.LOGO),
            f'Не нашли лого сервиса с локатором {AdvDisablingTariffsLocators.LOGO}',
        )
        soft_assert.assert_true(
            self.is_element_present(AdvDisablingTariffsLocators.TITLE),
            f'Не нашли заголовок "Выберите тариф" с локатором {AdvDisablingTariffsLocators.TITLE}',
        )

    @allure.step('Выбираем тариф в окне выбора тарифа отключения рекламы')
    def select_disabling_ads_tariff(self, one_day=True):
        locator = (
            AdvDisablingTariffsLocators.ONE_DAY_TARIFF if one_day else AdvDisablingTariffsLocators.ONE_MONTH_TARIFF
        )
        self.element_clickable(locator).click()
        self.click_continue_button()

    @allure.step('Нажимаем кнопку "Продолжить" в окне выбора тарифа отключения рекламы')
    def click_continue_button(self):
        self.element_clickable(AdvDisablingTariffsLocators.CONTINUE_BUTTON).click()

    @allure.step('Нажимаем крестик закрытия в окне выбора тарифа отключения рекламы')
    def click_close_button(self):
        self.element_clickable(AdvDisablingTariffsLocators.CLOSE_BUTTON).click()

    @allure.step('Получаем стоимость отключения рекламы в зависимости от тарифа')
    def get_tariffs_price(self, one_day=True):
        tarrif = 'no_ads.1' if one_day else 'no_ads.30'
        price = self.get_visible_element(
            insert_data_into_locator(AdvDisablingTariffsLocators.TARIFFS_PRICE, tarrif)
        ).text
        return ''.join([char for char in price if char.isdigit()])
