import re

import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from locators.external_elements_locators import FailedInappWindowLocators, ExternalElementsLocators
from utilities.currency.utils import get_price_value_and_currency
from utilities.currency.full_buy import go_to_payment_frame_inapp
from locators.purchase_dialogue_locators import InAppPurchasedDialogueLocators
from pages.base_pages import BasePage


class InAppDialogue(BasePage):
    # Окно инапп покупки

    def __init__(self, driver):
        super().__init__(driver)
        self.element_invisible(InAppPurchasedDialogueLocators.INAPP_DIALOGUE_SPINNER, 15)
        if self.is_element_visible(FailedInappWindowLocators.FAILED_INAPP_WINDOW, 2):
            pytest.fail('В игре отсутствует покупка, нужно проверить на другой игре!')
        assert self.is_element_present(
            InAppPurchasedDialogueLocators.INAPP_DIALOGUE, 10
        ), f'Не нашли элемент с локатором {InAppPurchasedDialogueLocators.INAPP_DIALOGUE}'

    @allure.step('Проверяем общие элементы для окон инапов')
    def soft_check_common_elements_in_in_app(self, soft_assert: SoftAsserts, trust=False):
        if trust:
            soft_assert.assert_true(
                self.is_element_present(InAppPurchasedDialogueLocators.INAPP_PAYMENTS_SBP),
                f'Не нашли способ оплаты СБП в футере с локатором {InAppPurchasedDialogueLocators.INAPP_PAYMENTS_SBP}',
            )
            soft_assert.assert_true(
                self.is_element_present(InAppPurchasedDialogueLocators.INAPP_PAYMENTS_MIR),
                f'Не нашли способ оплаты МИР в футере с локатором {InAppPurchasedDialogueLocators.INAPP_PAYMENTS_MIR}',
            )
            soft_assert.assert_true(
                self.is_element_present(InAppPurchasedDialogueLocators.INAPP_PAYMENTS_YA_PAY),
                f'Не нашли способ оплаты Яндекс Пей в футере с локатором {InAppPurchasedDialogueLocators.INAPP_PAYMENTS_YA_PAY}',
            )
            soft_assert.assert_true(
                self.is_element_present(InAppPurchasedDialogueLocators.INAPP_SECURED_FOOTER_TRUST),
                f'Не нашли пометку "Защищено SSL" с локатором {InAppPurchasedDialogueLocators.INAPP_SECURED_FOOTER_TRUST}',
            )
        else:
            soft_assert.assert_true(
                self.is_element_present(InAppPurchasedDialogueLocators.INAPP_PAYMENTS_VISA),
                f'Не нашли способ оплаты Visa в футере с локатором {InAppPurchasedDialogueLocators.INAPP_PAYMENTS_VISA}',
            )
            soft_assert.assert_true(
                self.is_element_present(InAppPurchasedDialogueLocators.INAPP_PAYMENTS_MASTER_CARD),
                f'Не нашли способ оплаты Master Card в футере с локатором {InAppPurchasedDialogueLocators.INAPP_PAYMENTS_MASTER_CARD}',
            )
            soft_assert.assert_true(
                self.is_element_present(InAppPurchasedDialogueLocators.INAPP_PAYMENTS_GOOGLE_PAY),
                f'Не нашли способ оплаты Google Pay в футере с локатором {InAppPurchasedDialogueLocators.INAPP_PAYMENTS_GOOGLE_PAY}',
            )
            soft_assert.assert_true(
                self.is_element_present(InAppPurchasedDialogueLocators.INAPP_SECURED_FOOTER_XSOLLA),
                f'Не нашли пометку "Secured by XSolla" с локатором {InAppPurchasedDialogueLocators.INAPP_SECURED_FOOTER_XSOLLA}',
            )
        soft_assert.assert_true(
            self.is_element_present(InAppPurchasedDialogueLocators.INAPP_DIALOGUE_LOGO),
            f'Не нашли логотип сервиса {InAppPurchasedDialogueLocators.INAPP_DIALOGUE_LOGO}',
        )
        soft_assert.assert_true(
            self.is_element_present(InAppPurchasedDialogueLocators.INAPP_CURRENCY_BALANCE_BLOCK),
            f'Не нашли текущий баланс пользователя {InAppPurchasedDialogueLocators.INAPP_CURRENCY_BALANCE_BLOCK}',
        )

    @allure.step('Проверяем ключевые эелементы успешного окна инапп покупки')
    def soft_check_in_app_successful_dialogue(self, soft_assert: SoftAsserts, trust=False):
        """Метод, для проверки ключевых элементов успешной инапп покупки в игре.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        self.soft_check_common_elements_in_in_app(soft_assert=soft_assert, trust=trust)
        soft_assert.assert_true(
            self.is_element_present(InAppPurchasedDialogueLocators.SUCCESSFUL_INAPP_PURCHASE_ICON),
            f'Не нашли картинку с успехом с локатором {InAppPurchasedDialogueLocators.SUCCESSFUL_INAPP_PURCHASE_ICON}',
        )
        soft_assert.assert_true(
            self.is_element_present(InAppPurchasedDialogueLocators.SUCCESSFUL_INAPP_PURCHASE_TITLE),
            f'Не нашли заголовок "Покупка совершена" с локатором {InAppPurchasedDialogueLocators.SUCCESSFUL_INAPP_PURCHASE_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(InAppPurchasedDialogueLocators.SUCCESSFUL_INAPP_PURCHASE_BACK_TO_GAME_BTN),
            f'Не нашли кнопку "Вернуться в игру" с локатором {InAppPurchasedDialogueLocators.SUCCESSFUL_INAPP_PURCHASE_BACK_TO_GAME_BTN}',
        )

    @allure.step('Проверка ключевых элементов инапп покупок')
    def soft_check_in_app_purchased_dialogue_elements(self, soft_assert: SoftAsserts, trust=False):
        """Метод, для проверки ключевых элементов инапп покупки в игре.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызовы обязательно нужно вызвать метод assert_all()"""

        self.soft_check_common_elements_in_in_app(soft_assert=soft_assert, trust=trust)
        soft_assert.assert_true(
            self.is_element_present(InAppPurchasedDialogueLocators.INAPP_TOTAL_AMOUNT_PAYMENT),
            f'Не нашли сумму текущей покупки с локатором {InAppPurchasedDialogueLocators.INAPP_TOTAL_AMOUNT_PAYMENT}',
        )
        soft_assert.assert_true(
            self.is_element_present(InAppPurchasedDialogueLocators.INAPP_ITEM_TITLE),
            f'Не нашли заголовок покупаемого предмета с локатором {InAppPurchasedDialogueLocators.INAPP_ITEM_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(InAppPurchasedDialogueLocators.INAPP_ITEM_DESCRIPTION),
            f'Не нашли описание покупаемого предмета с локатором {InAppPurchasedDialogueLocators.INAPP_ITEM_DESCRIPTION}',
        )
        soft_assert.assert_true(
            self.is_element_present(InAppPurchasedDialogueLocators.INAPP_CLOSE_DIALOGUE_BTN),
            f'Не нашли крестик закрытия попапа с локатором {InAppPurchasedDialogueLocators.INAPP_CLOSE_DIALOGUE_BTN}',
        )
        soft_assert.assert_true(
            self.is_element_present(InAppPurchasedDialogueLocators.INAPP_BUY_BTN),
            f'Не нашли кнопку "Купить" с локатором {InAppPurchasedDialogueLocators.INAPP_BUY_BTN}',
        )

    @allure.step('Закрытие окна внутриигровой покупки')
    def close(self, success_modal=False):
        close_btn_locator = (
            InAppPurchasedDialogueLocators.INAPP_BACK_TO_THE_GAME_BTN
            if self.driver.is_mobile
            else InAppPurchasedDialogueLocators.INAPP_CLOSE_DIALOGUE_BTN
        )
        self.element_invisible(InAppPurchasedDialogueLocators.INAPP_DIALOGUE_SPINNER, 15)
        self.element_clickable(close_btn_locator, 5).click()
        locator = (
            InAppPurchasedDialogueLocators.SUCCESSFUL_INAPP_DIALOGUE
            if success_modal
            else InAppPurchasedDialogueLocators.INAPP_DIALOGUE
        )
        self.element_invisible(locator)

    @allure.step('Нажатие на кнопку "Купить"')
    def click_buy(self):
        self.element_clickable(InAppPurchasedDialogueLocators.INAPP_BUY_BTN).click()
        self.element_invisible(InAppPurchasedDialogueLocators.INAPP_DIALOGUE_SPINNER, 5)

    @allure.step('Производим покупку внутриигрового предмета')
    def buy_in_app_item(self, country_code):
        self.click_buy()
        self.buy_item_by_card(country_code=country_code)
        self.driver.switch_to.default_content()
        self.check_successful_dialogue_is_visible()
        self.close(success_modal=True)

    @allure.step('Вводим email')
    def fill_email_field(self, email):
        self.get_visible_element(InAppPurchasedDialogueLocators.INAPP_EMAIL_INPUT).send_keys(email)

    @allure.step('Проверяем, что показалось окно успешной оплаты')
    def check_successful_dialogue_is_visible(self):
        self.element_invisible(InAppPurchasedDialogueLocators.INAPP_DIALOGUE_SPINNER, 15)
        assert self.is_element_visible(
            InAppPurchasedDialogueLocators.SUCCESSFUL_INAPP_DIALOGUE, timeout=15
        ), f'Не показалось окно успешной оплаты с локатором {InAppPurchasedDialogueLocators.SUCCESSFUL_INAPP_DIALOGUE}'

    @allure.step('Нажимаем кнопку "Вернуться в игру" в окне успешной оплаты')
    def click_back_to_game_btn(self):
        self.element_clickable(InAppPurchasedDialogueLocators.SUCCESSFUL_INAPP_PURCHASE_BACK_TO_GAME_BTN).click()
        self.element_invisible(InAppPurchasedDialogueLocators.INAPP_DIALOGUE)

    @allure.step('Получаем итоговую стоимость покупки')
    def get_price_value(self):
        return self.get_visible_element(InAppPurchasedDialogueLocators.INAPP_TOTAL_AMOUNT_PAYMENT).text

    @allure.step('Платим тестовой картой')
    def buy_item_by_card(self, country_code):
        payment_system = go_to_payment_frame_inapp(self.driver, country_code=country_code)
        payment_system.open_new_card_option()
        payment_system.enter_test_credentials()
        if country_code == '225':
            payment_system.click_pay_button(refill_balance_modal=False)
        else:
            payment_system.click_pay_button()

    @allure.step('Выключаем галку тестовой покупки')
    def uncheck_test_purchase_checkbox(self):
        if self.is_element_visible(InAppPurchasedDialogueLocators.TEST_PURCHASE_CHECKBOX):
            self.element_clickable(InAppPurchasedDialogueLocators.TEST_PURCHASE_CHECKBOX).click()
            self.element_invisible(InAppPurchasedDialogueLocators.TEST_PURCHASE_CHECKBOX, 6)

    @allure.step('Получаем все доступные паки')
    def get_all_packs(self):
        return self.get_present_elements(InAppPurchasedDialogueLocators.INAPP_PACK)

    @allure.step('Выбираем пак по позиции')
    def choose_pack(self, pack_position):
        pack = self.get_all_packs()[pack_position]
        if pack.is_displayed():
            pack.click()
        else:
            self.find_element_and_click(InAppPurchasedDialogueLocators.INAPP_PACK_NEXT_BTN)
            pack.click()
        assert 'checked' in self.get_all_packs()[pack_position].get_attribute('class'), 'Пак не выбрался!'

    @allure.step('Получаем сумму в кнопке "Заплатить"')
    def get_price_from_pay_button(self, lang):
        price = self.get_visible_element(InAppPurchasedDialogueLocators.INAPP_BUY_BTN).text
        return get_price_value_and_currency(price, lang=lang)

    @allure.step('Проверяем сумму и знак валюты в кнопке "Заплатить"')
    def assert_buy_button(self, expected_purchase_price, expected_currency_sign, lang):
        price_from_play_btn, currency_sign_from_play_btn = self.get_price_from_pay_button(lang=lang)
        assert (
            price_from_play_btn == expected_purchase_price
        ), f'Не совпала цена в кнопке "Заплатить" - {expected_purchase_price}, отображается - {price_from_play_btn}'
        assert (
            currency_sign_from_play_btn == expected_currency_sign
        ), f'Не совпал знак валюты в кнопке "Заплатить" - {expected_currency_sign}, отображается - {currency_sign_from_play_btn}'

    @allure.step('Развернуть блок стрелкой')
    def click_expand_arrow(self):
        self.find_element_and_click(InAppPurchasedDialogueLocators.INAPP_DIALOGUE_ARROW)

    @allure.step('Получаем количество подарков')
    def get_gifts_count(self):
        return len(self.get_visible_elements(InAppPurchasedDialogueLocators.INAPP_SEXY_OFFER_GIFTS))

    @allure.step('Получение числа игровой валюты из текста во фрейме оплаты')
    def get_payment_frame_currency_amount(self, is_xsolla=False):
        """
        Извлекает числовое значение игровой валюты из текста в платежном окне после нажатия кнопки покупки.

        Метод определяет нужный локатор в зависимости от системы оплаты (Xsolla или Trust),
        получает текст из соответствующего элемента интерфейса и извлекает из него первое найденное целое число.

        is_xsolla: Флаг, указывающий, используется ли платёжная система Xsolla. Если False — используется Trust.
        """
        locator = (
            ExternalElementsLocators.BALANCE_REFILL_XSOLLA_PAYMENT_SUMMARY
            if is_xsolla
            else ExternalElementsLocators.BALANCE_REFILL_TRUST_TOTAL
        )

        # Получаем текст из нужного элемента
        raw_text = self.get_visible_element(locator).text.strip()

        # Ищем только целое число
        match = re.search(r'\d+', raw_text)
        if not match:
            raise ValueError(f"Не удалось извлечь целое число из текста: {raw_text}")

        return match.group()
