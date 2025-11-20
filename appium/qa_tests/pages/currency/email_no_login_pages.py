import time
from selenium.common import TimeoutException, InvalidElementStateException

from locators.external_elements_locators import ExternalElementsLocators
from utilities.common.utils import get_random_string_with_letters_digits, clear_input
from pages.base_pages import BasePage


class EmailNoLogin(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        for i in range(5):
            try:
                res = driver.find_elements(*ExternalElementsLocators.BALANCE_REFILL_EMAIL_INPUT)
                if res and not res[0].get_attribute('value'):
                    break
                inp = driver.find_elements(*ExternalElementsLocators.BALANCE_REFILL_EMAIL_INPUT)
                edit = driver.find_elements(*ExternalElementsLocators.BALANCE_REFILL_MODAL_EMAIL_EDIT)
                if inp and inp[0].get_attribute('value') and not edit:
                    self.clear_email()
                else:
                    (
                        self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_MODAL_EMAIL_EDIT, 5).click()
                        if not edit
                        else edit[0].click()
                    )
                    self.clear_email()
                break
            except (TimeoutException, InvalidElementStateException) as te:
                if i == 4:
                    te.stacktrace = None
                    raise te

    def get_email_header_text(self):
        return self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_EMAIL_HEADER, 10).text

    def get_email_input_element(self):
        return self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_EMAIL_INPUT)

    def get_button_next_element(self, is_xsolla=False):
        button_next_locator = (
            ExternalElementsLocators.BALANCE_REFILL_EMAIL_BUTTON_NEXT_XSOLLA_MOBILE
            if is_xsolla and self.driver.is_mobile
            else ExternalElementsLocators.BALANCE_REFILL_EMAIL_BUTTON_NEXT
        )
        (
            self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_UNAUTH_SIGN_MOBILE)
            if self.driver.is_mobile
            else self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TRUST_UNAUTH_SIGN)
        )
        if not self.driver.is_mobile:
            return self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_EMAIL_BUTTON_NEXT)
        else:
            if self.driver.find_elements(*button_next_locator):
                return self.get_visible_element(button_next_locator)
            else:
                return self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_EMAIL_BUTTON_NEXT_XSOLLA_MOBILE)

    def clear_email(self):
        inp = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_EMAIL_INPUT, 5)
        clear_input(inp)

    def enter_invalid_email_and_clear(self, invalid_email):
        self.get_email_input_element().send_keys(invalid_email)
        self.get_button_next_element().click()
        time.sleep(1.5)  # дополнительная пауза между кликами для purchases/currency/create rate limiter
        self.element_invisible(ExternalElementsLocators.BALANCE_REFILL_MODAL_EMAIL_EDIT)
        self.clear_email()

    def enter_valid_email_and_click(self, valid_email):
        self.get_email_input_element().send_keys(valid_email)
        self.get_button_next_element().click()
        time.sleep(1.5)  # дополнительная пауза между кликами для purchases/currency/create rate limiter
        if not self.driver.is_mobile:
            self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_MODAL_EMAIL_EDIT, 20)
            self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_IFRAME, 30)

    def assert_email_validation(self):
        self.enter_invalid_email_and_clear('1')
        self.enter_invalid_email_and_clear('1@')
        self.enter_invalid_email_and_clear('1@1')

        randomized_email = f'{get_random_string_with_letters_digits(length=10)}@1.com'
        self.enter_valid_email_and_click(randomized_email)
