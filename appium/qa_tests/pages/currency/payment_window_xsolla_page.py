import allure
import pytest
from selenium.common import TimeoutException, MoveTargetOutOfBoundsException, ElementClickInterceptedException

from data.accounts.games_account_data import DEFAULT_CURRENCY_EMAIL
from utilities.currency.utils import get_price_value_and_currency
from utilities.metrika.request_and_metrika import get_request_sent_with_retries
from locators.external_elements_locators import ExternalElementsLocators
from pages.base_pages import BasePage


class PaymentWindowXsolla(BasePage):
    """Проверка отображения элементов в форме c методами оплаты Xsolla"""

    def __init__(self, driver):
        super().__init__(driver)
        self.frame_locator = ExternalElementsLocators.BALANCE_REFILL_IFRAME
        self.get_visible_element(self.frame_locator, 45)
        self.switch_to_frame(self.frame_locator)
        self.wait_xsolla_initialized(driver)
        self.accept_gdpr_cookies()

    def switch_to_payment_methods_widget(self):
        if not self.driver.is_mobile:
            xsolla = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA)
            self.get_present_element(
                ExternalElementsLocators.BALANCE_REFILL_XSOLLA_WIDGET, parent_element=xsolla
            ).click()
            self.total = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_TOTAL, 15).text
        else:
            self.total = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_MOBILE_TOTAL, 10).text

    def get_payment_summary_text(self):
        return self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_PAYMENT_SUMMARY).text

    @allure.step('Проверка текста сводки платежей')
    def assert_payment_summary_text_by_service(self, config, value, lang):
        payment_summary_text = self.get_payment_summary_text()
        if config.INT_SERVICE:
            expected_message = f'{value} {self.driver.service_config.currency_text[lang]}'
            assert payment_summary_text == expected_message, (
                f'Фактический текст сводки платежей в Xsolla {payment_summary_text} '
                f'не совпал с ожидаемым {expected_message}'
            )
        else:
            assert (
                payment_summary_text == f'Purchase of Yandex.Games portal currency in the amount of {value} YAN'
            ), f'Фактический текст сводки платежей в Xsolla {payment_summary_text} не совпал с ожидаемым'

    def get_total(self, lang):
        return get_price_value_and_currency(self.total, lang)

    @staticmethod
    @allure.step('Ожидание инициализации Xsolla')
    def wait_xsolla_initialized(driver):
        """
        По этому запросу мы дожидаемся полной загрузки фрейма xsolla для взаимодействия с ней.
        Если ответ так и не пришел, фейлим тест (ответ не приходит в том случае, когда недоступна Xsolla)
        """
        expected_request = '/livechat/pages'
        expected_code = 201
        response = get_request_sent_with_retries(
            driver, expected_request_url=expected_request, sleep_time=0.1, retries=150
        )
        if not response:
            pytest.fail('Не получили ответ, обозначающий инициализацию Xsolla, за 15 секунд')
        status_code = response['status']
        assert status_code == expected_code, f'Получили неожиданный код ответа: {status_code} вместо {expected_code}'

    @allure.step('Проверяем, что отображаются все способы оплаты')
    def check_payment_methods(self):
        self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_PAYMENTS_METHODS)

    @allure.step('Проверяем, что по умолчанию выбран способ оплаты картой')
    def check_default_payment_method_is_card(self):
        self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_PAYMENTS_METHOD_CARD)

    @allure.step('Проверка списка способов оплаты в окне оплаты Xsolla')
    def check_payment_methods_list(self):
        self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_PAYMENTS_METHODS)
        pm_list = self.get_visible_elements(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_PAYMENT_METHODS_ITEM)
        assert len(pm_list) > 0, 'Список методов оплаты не должен быть пустой!'

    @allure.step('Проверка доп. способов оплаты в окне оплаты Xsolla после клика по троеточию')
    def check_payment_methods_more(self):
        button_more = self.element_clickable(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_PAYMENT_METHODS_MORE_BUTTON)
        self.click_through(button_more)
        pm_list = self.get_visible_elements(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_PAYMENT_METHODS_MORE_ITEM)
        assert len(pm_list) > 0, 'Список дополнительных методов оплаты "More methods" не должен быть пустой!'
        self.driver.switch_to.default_content()

    @allure.step('Принимаем куки, если они появились')
    def accept_gdpr_cookies(self):
        accept_cookie_locator = ExternalElementsLocators.BALANCE_REFILL_ACCEPT_COOKIE
        if self.is_element_visible(accept_cookie_locator):
            accept_cookie_button = self.get_visible_element(accept_cookie_locator)
            try:
                # клики в GDPR плашку работают нестабильно между разными платформами и валютами, поэтому 2 разных клика
                self.click_through_action(accept_cookie_button)
            except (MoveTargetOutOfBoundsException, ElementClickInterceptedException):
                self.click_through(accept_cookie_button)

    @allure.step('Открываем добавление новой карты в Xsolla')
    def open_new_card_option(self):
        page = BasePage(self.driver)
        for i in range(5):
            try:
                xsolla_payment_buttons = page.get_visible_elements(
                    ExternalElementsLocators.BALANCE_REFILL_XSOLLA_WIDGET
                )
                xsolla_payment_buttons[0].click()
                break
            except TimeoutException as te:
                if i == 4:
                    raise te
                else:
                    self.driver.switch_to.default_content()
                    page.switch_to_frame(self.frame_locator)

    @allure.step('Добавляем тестовую карту в Xsolla')
    def enter_test_credentials(self):
        page = BasePage(self.driver)
        page.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_CARD_NUMBER, 10).send_keys('4242' * 4)
        page.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_EXPIRED_DATE, 10).send_keys('1240')
        page.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_CVV_CODE, 10).send_keys('111')
        if self.driver.find_elements(*ExternalElementsLocators.BALANCE_REFILL_XSOLLA_EMAIL_INPUT):
            page.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_EMAIL_INPUT, 10).send_keys(
                DEFAULT_CURRENCY_EMAIL
            )

    @allure.step('Оплачиваем покупку в Xsolla')
    def click_pay_button(self):
        next_button = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_NEXT, timeout=15)
        self.click_through(next_button)
        self.element_invisible(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_NEXT, timeout=15)
        self.skip_purchase_verify3d_form()

    def skip_purchase_verify3d_form(self):
        if self.is_element_visible(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_VERIFICATION_3D_FORM, timeout=5):
            form = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_VERIFICATION_3D_FORM)
            self.find_element_and_click(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_VERIFICATION_3D_SUBMIT)
            self.wait_for_staleness(form)
        self.element_invisible(ExternalElementsLocators.BALANCE_REFILL_XSOLLA_PURCHASE_LOADER, timeout=10)
