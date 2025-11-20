import time

from selenium.common import TimeoutException

from locators.game_page_locators import GamePagePurchaseModalLocators
from pages.base_pages import BasePage


class BalanceModalTooltipElementGamePage:
    """Factory for BalanceModalTooltipElementGamePage"""

    def __new__(cls, driver, *args, **kwargs):
        return (
            PlayhopBalanceModalTooltipElementGamePage(driver, *args, **kwargs)
            if getattr(driver, 'is_int_service', False)
            else GamesBalanceModalTooltipElementGamePage(driver, *args, **kwargs)
        )


class GamesBalanceModalTooltipElementGamePage(BasePage):
    locator = GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_TOOLTIP

    def __init__(self, driver, locator=locator):
        super().__init__(driver)
        for i in range(10):
            self.text = self.get_visible_element(locator).text
            if self.text != '':
                if i < 9:
                    break
                else:
                    raise TimeoutException("Tooltip text has not appeared!", stacktrace=None)
            else:
                time.sleep(0.5)


class PlayhopBalanceModalTooltipElementGamePage(BasePage):
    locator = GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_TOOLTIP

    def __init__(self, driver, locator=locator):
        super().__init__(driver)
        for i in range(5):
            self.text = self.get_visible_element(locator, 2).text
            if self.text != '':
                break
