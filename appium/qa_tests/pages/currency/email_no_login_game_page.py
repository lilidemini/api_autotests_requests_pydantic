import allure
import time
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from selenium.common import TimeoutException, InvalidElementStateException
from selenium.webdriver import Keys

from locators.game_page_locators import GamePagePurchaseModalLocators
from pages.base_pages import BasePage


class EmailNoLoginGamePage:
    """Factory for EmailNoLoginGamePage"""

    def __new__(cls, driver):
        return (
            PlayhopEmailNoLoginGamePage(driver)
            if getattr(driver, 'is_int_service', False)
            else GamesEmailNoLoginGamePage(driver)
        )


class GamesEmailNoLoginGamePage(BasePage):
    locator = GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_BLOCK

    def __init__(self, driver):
        super().__init__(driver, self.locator)
        for i in range(5):
            try:
                res = driver.find_elements(*GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_INPUT)
                if res and not res[0].get_attribute("value"):
                    break
                inp = driver.find_elements(*GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_INPUT)
                edit = driver.find_elements(*GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_EDIT)
                if inp and inp[0].get_attribute("value") and not edit:
                    self.clear_email()
                else:
                    (
                        self.get_visible_element(
                            GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_EDIT, 5
                        ).click()
                        if not edit
                        else edit[0].click()
                    )
                    self.clear_email()
                break
            except (TimeoutException, InvalidElementStateException) as te:
                if i == 4:
                    te.stacktrace = None
                    raise te

    @allure.step('Проверяем элементы ввода электронной почты')
    def soft_check_email_elements(self, soft_assert: SoftAsserts):
        """Метод, для проверки блока email'а софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_HEADER, 10),
            f'Не нашли заголовок "Электронная почта" с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_HEADER, 10}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_INPUT),
            f'Не нашли инпут ввода электронной почты с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_INPUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_BUTTON),
            f'Не нашли кнопку "Далее" с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_BUTTON}',
        )

    @allure.step('Очистка поля ввода email')
    def clear_email(self):
        inp = self.get_email_input_element()
        inp.click()
        for _ in range(len(inp.get_attribute('value'))):  # .clear() is not working here anymore
            inp.send_keys(Keys.BACKSPACE)
            inp.send_keys(Keys.DELETE)

    @allure.step('Получение элемента ввода email')
    def get_email_input_element(self):
        return self.get_visible_element(GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_INPUT, 5)

    @allure.step('Получение кнопки "Далее"')
    def get_button_next_element(self):
        return self.get_visible_element(GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_BUTTON)

    def enter_valid_email_and_click(self, email):
        self.get_email_input_element().send_keys(email)
        self.get_button_next_element().click()
        time.sleep(1.5)  # дополнительная пауза между кликами для purchases/currency/create rate limiter


class PlayhopEmailNoLoginGamePage(BasePage):
    locator = GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_BLOCK

    def __init__(self, driver):
        super().__init__(driver, self.locator)
        for i in range(5):
            try:
                res = driver.find_elements(*GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_INPUT)
                if res and not res[0].get_attribute("value"):
                    break
                inp = driver.find_elements(*GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_INPUT)
                edit = driver.find_elements(*GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_EDIT)
                if inp and inp[0].get_attribute("value") and not edit:
                    self.clear_email()
                else:
                    (
                        self.get_visible_element(
                            GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_EDIT, 5
                        ).click()
                        if not edit
                        else edit[0].click()
                    )
                    self.clear_email()
                break
            except (TimeoutException, InvalidElementStateException) as te:
                if i == 4:
                    te.stacktrace = None
                    raise te

    @allure.step('Проверяем элементы ввода электронной почты')
    def soft_check_email_elements(self, soft_assert: SoftAsserts):
        """Метод, для проверки блока email'а софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_HEADER, 10),
            f'Не нашли заголовок "Электронная почта" с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_HEADER, 10}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_INPUT),
            f'Не нашли инпут ввода электронной почты с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_INPUT}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_BUTTON),
            f'Не нашли кнопку "Далее" с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_BUTTON}',
        )

    @allure.step('Очистка поля ввода email')
    def clear_email(self):
        inp = self.get_email_input_element()
        inp.click()
        for _ in range(len(inp.get_attribute('value'))):  # .clear() is not working here anymore
            inp.send_keys(Keys.BACKSPACE)
            inp.send_keys(Keys.DELETE)

    @allure.step('Получение элемента ввода email')
    def get_email_input_element(self):
        return self.get_visible_element(GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_INPUT, 5)

    @allure.step('Получение кнопки "Далее"')
    def get_button_next_element(self):
        return self.get_visible_element(GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_BUTTON)

    def enter_valid_email_and_click(self, email):
        self.get_email_input_element().send_keys(email)
        self.get_button_next_element().click()
        time.sleep(1.5)  # для дополнительной паузы между кликами для purchases/currency/create rate limiter
