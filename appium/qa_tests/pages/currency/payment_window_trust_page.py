import time

import allure

from retry import retry
from selenium.common import TimeoutException, StaleElementReferenceException
from selenium.webdriver import Keys

from data.accounts.games_account_data import DEFAULT_CURRENCY_EMAIL
from data.card_credentials import INVALID_CARD_NUMBER, XSOLLA_TESTING_CARD_NUMBER
from data.langs_domains import LANG_RU
from utilities.currency.utils import get_price_value_and_currency
from locators.external_elements_locators import ExternalElementsLocators
from pages.base_pages import BasePage


class PaymentWindowTrust(BasePage):
    """Проверка отображения элементов в форме c методами оплаты Trust"""

    def __init__(self, driver):
        super().__init__(driver)
        self.frame_locator = ExternalElementsLocators.BALANCE_REFILL_IFRAME
        self.get_visible_element(self.frame_locator, 45)
        self.switch_to_frame(self.frame_locator)

    @allure.step('Получаем целочисленное значение Total в Trust')
    def get_total(self):
        total = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_TOTAL).text
        return get_price_value_and_currency(total, lang=LANG_RU)

    @allure.step('Выбираем оплату СБП в Трасте и проверяем наличие QR-кода')
    def check_sbp_option(self):
        self.find_element_and_click(ExternalElementsLocators.BALANCE_REFILL_TRUST_SBP_BUTTON)
        self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_SBP_QR)

    @allure.step('Открываем добавление новой карты в Трасте')
    @retry((AssertionError, TimeoutException, StaleElementReferenceException), tries=2, delay=1)
    def open_new_card_option(self):
        trust_form = BasePage(self.driver)
        new_card_button_locator = (
            ExternalElementsLocators.BALANCE_REFILL_TRUST_NEW_CARD_MOBILE
            if self.driver.is_mobile
            else ExternalElementsLocators.BALANCE_REFILL_TRUST_NEW_CARD
        )
        trust_new_card = trust_form.get_present_element(new_card_button_locator)
        trust_form.scroll_to_web_element(trust_new_card)
        if self.driver.is_mobile:
            trust_form.click_through(trust_new_card)
        else:
            # Обход ситуации, когда траст для залогинов выбирает сразу оплату по номеру телефона
            if trust_form.is_element_visible(
                ExternalElementsLocators.BALANCE_REFILL_TRUST_NEW_PAYMENT_METHOD_ON_PHONE_PURCHASE_BUTTON
            ):
                trust_form.find_element_and_click(
                    ExternalElementsLocators.BALANCE_REFILL_TRUST_NEW_PAYMENT_METHOD_ON_PHONE_PURCHASE_BUTTON
                )
            if trust_form.is_element_visible(ExternalElementsLocators.BALANCE_REFILL_TRUST_NEW_PAYMENT_METHOD_BUTTON):
                trust_new_playment_method = trust_form.get_present_element(
                    ExternalElementsLocators.BALANCE_REFILL_TRUST_NEW_PAYMENT_METHOD_BUTTON
                )
                trust_form.click_through_action(trust_new_playment_method)
            trust_form.click_through_action(trust_new_card)
        trust_form.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_CARD_BACK, 10)

    @allure.step('Добавляем тестовую карту в Траст')
    def enter_test_credentials(self, use_invalid_card=False):
        trust_page = BasePage(driver=self.driver)
        email_trust = trust_page.driver.find_elements(*ExternalElementsLocators.BALANCE_REFILL_TRUST_EMAIL_INPUT)
        if email_trust:
            email_trust[0].send_keys(DEFAULT_CURRENCY_EMAIL)
        trust_page.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_CARD_FRAME, 10)
        trust_page.switch_to_frame(ExternalElementsLocators.BALANCE_REFILL_TRUST_CARD_FRAME)
        card_number = INVALID_CARD_NUMBER if use_invalid_card else XSOLLA_TESTING_CARD_NUMBER
        trust_page.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_CARD_INPUT).send_keys(card_number)
        trust_page.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_MMYY_INPUT).send_keys('1240')
        for index in range(5):
            trust_page.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_CONTAINER_CVV).click()
            trust_page.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_CVV_INPUT).send_keys('111')
            if trust_page.driver.find_elements(*ExternalElementsLocators.BALANCE_REFILL_TRUST_PAY_BUTTON):
                break
            else:
                time.sleep(0.1)
        trust_page.driver.switch_to.default_content()
        trust_page.switch_to_frame(self.frame_locator)

    @allure.step('Оплачиваем покупку в Трасте')
    def click_pay_button(self, refill_balance_modal=True):
        ok_btn_container = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_OK_CONTAINER, 10)
        self.scroll_to_web_element(ok_btn_container)
        trust_pay_button = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_PAY_BUTTON, 10)
        if self.driver.is_mobile:
            # кнопка упорно не кликается в режиме мобильной эмуляции, так что это хак :(
            # получается проверить тут только видимость кнопки, и прожать форму через ENTER
            trust_pay_button.send_keys(Keys.ENTER)
        else:
            trust_pay_button.click()
        if refill_balance_modal:
            success_pay_button = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_OK_BUTTON, 20)
            self.click_through(success_pay_button)
