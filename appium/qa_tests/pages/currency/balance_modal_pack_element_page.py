from selenium.common import NoSuchElementException, TimeoutException

from locators.external_elements_locators import ExternalElementsLocators
from pages.base_pages import BasePage
from utilities.currency.utils import get_price_value_and_currency


class BalanceModalPackElement(BasePage):
    def __init__(self, driver, pack_element):
        super().__init__(pack_element)
        try:
            self.recieve = self.get_visible_element(
                ExternalElementsLocators.BALANCE_REFILL_PACK_RECEIVE,
                parent_element=pack_element,
            )
            self.provide = self.get_visible_element(
                ExternalElementsLocators.BALANCE_REFILL_PACK_PROVIDE,
                parent_element=pack_element,
            )
            self.badge = self.get_visible_element(
                ExternalElementsLocators.BALANCE_REFILL_PACK_BADGE,
                parent_element=pack_element,
            )
            self.custom = False
        except (NoSuchElementException, TimeoutException) as te:
            self.recieve = pack_element.find_elements(*ExternalElementsLocators.BALANCE_REFILL_PACK_CUSTOM_AMOUNT)
            if not self.recieve:
                te.stacktrace = None
                raise te
            else:
                self.recieve = self.recieve[0]
                self.custom = True
        self.click = pack_element.click

    def get_pack_price(self, lang):
        return get_price_value_and_currency(self.provide.text, lang)
