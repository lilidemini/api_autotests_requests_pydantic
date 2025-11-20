import time

import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.balance_popup_page_locators import BalancePopupPageLocators
from pages.currency.balance_modal_element_page import BalanceModalElement
from data.page_elements import BUY_CURRENCY_BUTTON_TEXT
from utilities.common.compare_screenshots import crop_screenshot
from pages.base_pages import BasePage


class BalancePopupElement(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        time.sleep(0.5)  # animation
        assert self.is_element_present(
            BalancePopupPageLocators.BALANCE_POPUP, 15
        ), f'Не нашли попап баланса с локатором {BalancePopupPageLocators.BALANCE_POPUP}'

    @allure.step('Закрытие попапа баланса кликом на крестик')
    def close_balance_popup(self):
        self.find_element_and_click(BalancePopupPageLocators.BALANCE_POPUP_CLOSE_BUTTON)
        self.element_invisible(BalancePopupPageLocators.BALANCE_POPUP)

    @allure.step('Проверка элементов попапа баланса')
    def soft_check_balance_popup(self, soft_assert: SoftAsserts):
        """Метод, для проверки попапа баланса (при нажатии в шапке на портальную валюту) софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(BalancePopupPageLocators.BALANCE_POPUP_AMOUNT),
            f'Не нашли текущий баланс с локатором {BalancePopupPageLocators.BALANCE_POPUP_AMOUNT}',
        )
        soft_assert.assert_true(
            self.is_element_present(BalancePopupPageLocators.BALANCE_POPUP_CLOSE_BUTTON),
            f'Не нашли крестик закрытия с локатором {BalancePopupPageLocators.BALANCE_POPUP_CLOSE_BUTTON}',
        )
        soft_assert.assert_true(
            self.is_element_present(BalancePopupPageLocators.BALANCE_POPUP_GAMES_ACCEPT_PORTAL_CURRENCY),
            f'Не нашли кнопку "Games that take <портальная валюта>" с локатором {BalancePopupPageLocators.BALANCE_POPUP_GAMES_ACCEPT_PORTAL_CURRENCY}',
        )
        soft_assert.assert_true(
            self.is_element_present(BalancePopupPageLocators.BALANCE_POPUP_PROMO_BLOCK),
            f'Не нашли блок "Акции с бонусными янами" с локатором {BalancePopupPageLocators.BALANCE_POPUP_PROMO_BLOCK}',
        )
        soft_assert.assert_true(
            self.is_element_present(BalancePopupPageLocators.BALANCE_POPUP_BUTTON),
            f'Не нашли кнопку "Пополнить баланс" с локатором {BalancePopupPageLocators.BALANCE_POPUP_BUTTON}',
        )

    @allure.step('Проверка отсутствия попапа баланса')
    def check_invisible(self):
        return self.element_invisible(BalancePopupPageLocators.BALANCE_POPUP)

    @allure.step('Нажатие на кнопку "Пополнить баланс" в попапе')
    def click_top_up_balance_button(self):
        self.element_clickable(BalancePopupPageLocators.BALANCE_POPUP_BUTTON).click()

    @allure.step('Получение текста кнопки "Пополнить баланс"')
    def get_top_up_balance_button_text(self):
        return self.get_visible_element(BalancePopupPageLocators.BALANCE_POPUP_BUTTON).text

    @allure.step('Нажатие на кнопку "Игры, которые принимают Яны"')
    def click_games_accept_portal_currency_button(self):
        self.element_clickable(BalancePopupPageLocators.BALANCE_POPUP_GAMES_ACCEPT_PORTAL_CURRENCY).click()

    @allure.step('Получение числа ожидаемых Янов в попапе пополнения баланса')
    def get_amount_yans_text(self):
        return self.get_visible_element(BalancePopupPageLocators.BALANCE_POPUP_AMOUNT).text

    @crop_screenshot((0, 0, 400, 175))
    def screenshot(self, name):
        element = WebDriverWait(self.driver, 100).until(
            EC.presence_of_element_located(BalancePopupPageLocators.BALANCE_POPUP)
        )
        screenshot = element.screenshot_as_png
        with open(name, 'wb') as f:
            f.write(screenshot)

    @allure.step('Открытие окна пополнения баланса')
    def open_modal_balance(self, is_login):
        with allure.step('Скролл вниз'):
            self.scroll_down()
        with allure.step('Клик на кнопку "Пополнить баланс"'):
            self.click_top_up_balance_button()
        with allure.step('Инициализация окна пополнения'):
            return BalanceModalElement(self.driver)

    @allure.step('Получение текста кнопки пополнения баланса')
    def get_buy_currency_button_text(self, lang):
        return BUY_CURRENCY_BUTTON_TEXT[self.driver.games_service][lang]
