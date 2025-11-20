import allure
import time
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from locators.purchase_dialogue_locators import (
    PurchaseDialogueLocators,
    ItemPurchasedLocators,
)
from pages.base_pages import BasePage
from selenium.webdriver import ActionChains


class PurchaseDialogueModal(BasePage):
    # Окно покупки вещи, когда не хватает баланса

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            PurchaseDialogueLocators.PURCHASE_DIALOGUE, 10
        ), f'Не нашли элемент с локатором {PurchaseDialogueLocators.PURCHASE_DIALOGUE}'

    @allure.step('Проверка ключевых элементов попапа отключения рекламы')
    def soft_check_purchase_dialogue_modal_elements(
        self, soft_assert: SoftAsserts, plus_active=False, needs_login_to_purchase=False
    ):
        """Метод, для проверки ключевых элементов попапа отключения рекламы.
        На вход принимает объект класса SoftAssert, активен ли у пользователя плюс и нужен ли логин для покупки.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(PurchaseDialogueLocators.PURCHASE_DIALOGUE_PRODUCT_IMAGE),
            f'Не нашли картинку покупаемого товара с локатором {PurchaseDialogueLocators.PURCHASE_DIALOGUE_PRODUCT_IMAGE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PurchaseDialogueLocators.PURCHASE_DIALOGUE_DETAILS),
            f'Не нашли блок с деталями покупки с локатором {PurchaseDialogueLocators.PURCHASE_DIALOGUE_DETAILS}',
        )
        soft_assert.assert_true(
            self.is_element_present(PurchaseDialogueLocators.PURCHASE_DIALOGUE_PRODUCT_TITLE),
            f'Не нашли заголовок покупки с локатором {PurchaseDialogueLocators.PURCHASE_DIALOGUE_PRODUCT_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PurchaseDialogueLocators.PURCHASE_DIALOGUE_PRODUCT_DESCRIPTION),
            f'Не нашли описание покупки с локатором {PurchaseDialogueLocators.PURCHASE_DIALOGUE_PRODUCT_DESCRIPTION}',
        )
        soft_assert.assert_true(
            self.is_element_present(PurchaseDialogueLocators.PURCHASE_DIALOGUE_CURRENT_BALANCE),
            f'Не нашли текущий баланс с локатором {PurchaseDialogueLocators.PURCHASE_DIALOGUE_CURRENT_BALANCE}',
        )
        soft_assert.assert_true(
            self.is_element_present(PurchaseDialogueLocators.PURCHASE_DIALOGUE_CURRENT_BALANCE_VALUE),
            f'Не нашли значение текущего баланса с локатором {PurchaseDialogueLocators.PURCHASE_DIALOGUE_CURRENT_BALANCE_VALUE}',
        )
        if plus_active:
            soft_assert.assert_true(
                self.is_element_present(PurchaseDialogueLocators.PURCHASE_DIALOGUE_PLUS_DISCOUNT),
                f'Не нашли скидку с аккаунтом плюса с локатором {PurchaseDialogueLocators.PURCHASE_DIALOGUE_PLUS_DISCOUNT}',
            )
        if needs_login_to_purchase:
            soft_assert.assert_true(
                self.is_element_present(PurchaseDialogueLocators.PURCHASE_DIALOGUE_ERROR_BUTTON),
                f'Не нашли кнопку "Авторизоваться" с локатором {PurchaseDialogueLocators.PURCHASE_DIALOGUE_ERROR_BUTTON}',
            )
            soft_assert.assert_true(
                self.is_element_present(PurchaseDialogueLocators.PURCHASE_DIALOGUE_ERROR_HEADER),
                f'Не нашли заголовок об авторизации с локатором {PurchaseDialogueLocators.PURCHASE_DIALOGUE_ERROR_HEADER}',
            )
        else:
            soft_assert.assert_true(
                self.is_element_present(PurchaseDialogueLocators.PURCHASE_DIALOGUE_BUY_BUTTON),
                f'Не нашли кнопку "Купить" с локатором {PurchaseDialogueLocators.PURCHASE_DIALOGUE_BUY_BUTTON}',
            )

    @allure.step('Получение текста подсказки о необходимости авторизоваться')
    def get_no_login_warning_text(self):
        element = self.get_visible_element(PurchaseDialogueLocators.PURCHASE_DIALOGUE_ERROR_TEXT, 10)
        return element.text

    @allure.step('Получение значение текущего баланса')
    def get_current_balance_value_text(self):
        return self.get_visible_element(PurchaseDialogueLocators.PURCHASE_DIALOGUE_CURRENT_BALANCE_VALUE).text

    @allure.step('Получение значения стоимости отключения рекламы')
    def get_amount_of_disable_ads(self):
        return self.get_visible_element(PurchaseDialogueLocators.PURCHASE_DIALOGUE_PRODUCT_AMOUNT).text

    @allure.step('Получение текста заголовка ошибки')
    def get_error_header_text(self):
        return self.get_visible_element(PurchaseDialogueLocators.PURCHASE_DIALOGUE_ERROR_HEADER).text

    @allure.step('Получение элемента кнопки с ошибкой')
    def get_error_button_element(self):
        return self.get_visible_element(PurchaseDialogueLocators.PURCHASE_DIALOGUE_ERROR_BUTTON)

    @allure.step('Проверка включения кнопки покупки')
    def is_buy_button_enabled(self):
        return self.get_visible_element(PurchaseDialogueLocators.PURCHASE_DIALOGUE_BUY_BUTTON).is_enabled()

    @allure.step('Получение элементов пополнения баланса')
    def get_balance_refill_btn_element(self):
        return self.get_visible_element(PurchaseDialogueLocators.PURCHASE_DIALOGUE_BALANCE_REFILL)

    @allure.step('Переход к окну пополнения')
    def go_to_refill_window(self):
        if self.is_buy_button_enabled():
            with allure.step('Клик на ссылку пополнения баланса, если количество валюты >= 20'):
                self.get_balance_refill_btn_element().click()
        return PurchaseDialogueModal(self.driver)

    def get_custom_input_element(self):
        return self.get_visible_element(PurchaseDialogueLocators.PURCHASE_DIALOGUE_CUSTOM_INPUT)

    @allure.step('Ввод в кастомный блок значение "{value_to_send}"')
    def send_data_into_custom(self, value_to_send):
        if self.driver.is_mobile:
            self.click_custom_pack_mobile()
        custom_input = self.get_custom_input_element()
        with allure.step(f'Вводим в поле для ввода значение {value_to_send}'):
            for symbol in str(value_to_send):
                custom_input.send_keys(symbol)
                time.sleep(1)  # дополнительная пауза для purchases/currency/create rate limiter

    @allure.step('Клик по кастом-паку на таче')
    def click_custom_pack_mobile(self):
        packs = self.get_visible_elements(PurchaseDialogueLocators.PURCHASE_DIALOGUE_PACK)
        packs[0].click()

    @allure.step('Клик по стрелке в кастом-паке/инпуте')
    def click_on_arrow(self):
        self.element_clickable(PurchaseDialogueLocators.PURCHASE_DIALOGUE_ACTIVE_ARROW_CUSTOM_INPUT).click()


class ItemPurchasedModal(BasePage):
    # Окно успешной покупки вещи (например отключение рекламы, или покупка игрового предмета)

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            ItemPurchasedLocators.BALANCE_REFILLED_POPUP, 10
        ), f'Не нашли элемент с локатором {ItemPurchasedLocators.BALANCE_REFILLED_POPUP}'
        self.check_app_context(ItemPurchasedLocators.BALANCE_REFILLED_POPUP)

    @allure.step('Проверка ключевых элементов окна успешной внутриигровой покупки')
    def soft_check_item_succesed_purchased_dialogue_modal_elements(self, soft_assert: SoftAsserts):
        """Метод, для проверки ключевых элементов успешной покупки вещи в игре.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""
        self.driver.switch_to.default_content()

        soft_assert.assert_true(
            self.is_element_present(ItemPurchasedLocators.BALANCE_REFILLED_CLOSE_BUTTON),
            f'Не нашли кнопку закрытия с локатором {ItemPurchasedLocators.BALANCE_REFILLED_CLOSE_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(ItemPurchasedLocators.BALANCE_REFILLED_IMAGE),
            f'Не нашли картинку покупки с локатором {ItemPurchasedLocators.BALANCE_REFILLED_IMAGE}',
        )
        soft_assert.assert_true(
            self.is_element_present(ItemPurchasedLocators.BALANCE_REFILLED_SUCCESS_TEXT),
            f'Не нашли текст об успешной покупке с локатором {ItemPurchasedLocators.BALANCE_REFILLED_SUCCESS_TEXT}',
        )
        soft_assert.assert_true(
            self.is_element_present(ItemPurchasedLocators.BALANCE_REFILLED_OK_BUTTON),
            f'Не нашли "Хорошо!" с локатором {ItemPurchasedLocators.BALANCE_REFILLED_OK_BUTTON}',
        )

    @allure.step('Закрытие окна успешной внутриигровой покупки')
    def close(self):
        actions = ActionChains(self.driver)
        close_button = self.element_clickable(ItemPurchasedLocators.BALANCE_REFILLED_CLOSE_BUTTON)
        actions.move_to_element(close_button).click().perform()

    @allure.step('Нажатие на кнопку OK в окне успешной внутриигровой покупки')
    def click_ok(self):
        actions = ActionChains(self.driver)
        ok_button = self.element_clickable(ItemPurchasedLocators.BALANCE_REFILLED_OK_BUTTON)
        actions.move_to_element(ok_button).click().perform()

    @allure.step('Проверка отсутствия окна успешной внутриигровой покупки')
    def check_successed_purchased_modal_invisible(self):
        self.element_invisible(ItemPurchasedLocators.BALANCE_REFILLED_POPUP)
