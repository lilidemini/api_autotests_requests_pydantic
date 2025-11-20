from selenium.common import TimeoutException

from locators.game_page_locators import GamePagePurchaseModalLocators
from pages.base_pages import BasePage


class BalanceModalPackElementGamePage(BasePage):
    def __init__(self, driver, pack_element):
        super().__init__(pack_element)
        try:
            if not driver.is_mobile:
                self.recieve = self.get_visible_element(
                    GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_RECEIVE,
                    parent_element=pack_element,
                )
                self.badge = self.get_visible_element(
                    GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_BADGE,
                    parent_element=pack_element,
                )
            self.provide = self.get_visible_element(
                GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_PROVIDE,
                parent_element=pack_element,
            )
        except TimeoutException as te:
            self.recieve = pack_element.find_elements(
                *GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_CUSTOM
            )
            if not self.recieve:
                te.stacktrace = None
                raise te
            else:
                self.recieve = self.recieve[0]
                self.custom = True
        self.click = pack_element.click
