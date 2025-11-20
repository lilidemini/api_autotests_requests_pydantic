import allure
from selenium.common import TimeoutException, ElementClickInterceptedException, StaleElementReferenceException

from locators.adv_locators import GoogleInstreamLocators
from pages.base_pages import BasePage


class GoogleInstream(BasePage):

    def __init__(self, driver, timeout=5.0):
        super().__init__(driver)
        self.iframe = self.get_visible_element(GoogleInstreamLocators.INSTREAM_IFRAME, timeout=timeout)
        self.switch_to_frame(self.iframe)

    @allure.step('Ожидаем кнопку "Skip Ad" и кликаем на неё')
    def wait_countdown_and_close(self):
        try:
            self.element_contains_text(
                GoogleInstreamLocators.COUNTDOWN_SKIP_BUTTON, 'Skip Ad', timeout=10, poll_frequency=0.1
            )
            self.get_visible_element(GoogleInstreamLocators.COUNTDOWN_SKIP_BUTTON).click()
        except (TimeoutException, ElementClickInterceptedException, StaleElementReferenceException):
            # реклама может закрыться, не успев кликнуть на кнопку 'Skip Ad'
            pass
        self.element_invisible(GoogleInstreamLocators.ADV_CONTAINER)
        self.driver.switch_to.default_content()

    def click_button(self):
        self.get_visible_element(GoogleInstreamLocators.LEARN_MORE_BUTTON).click()

    def click_universal_block_adv(self):
        self.get_visible_element(GoogleInstreamLocators.INSTREAM_UNIVERSAL_ADV).click()
