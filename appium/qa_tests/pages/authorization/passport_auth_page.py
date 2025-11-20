import time

from locators.passport_locators import PassportPagesLocators
from pages.base_pages import BasePage


class PassportAuthPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def skip_additional_passport_screens(self):
        for _ in range(5):
            time.sleep(0.2)
            phone_request = self.driver.find_elements(*PassportPagesLocators.PASSPORT_PHONE_REQUEST_TEXT)
            if phone_request:
                self.element_clickable(PassportPagesLocators.PASSPORT_NOT_NOW_BUTTON).click()
                break

    def skip_fingerprint_screen(self):
        for _ in range(5):
            time.sleep(0.2)
            fingerprint_request = self.driver.find_elements(*PassportPagesLocators.PASSPORT_FINGERPRINT)
            if fingerprint_request:
                self.element_clickable(PassportPagesLocators.PASSPORT_FINGERPRINT).click()
                break

    def wait_passport_screen_redirect(self):
        for _ in range(10):
            time.sleep(0.5)
            if 'passport' not in self.driver.current_url:
                break

    def skip_login_by_phone(self):
        if self.is_element_visible(PassportPagesLocators.PASSPORT_PHONE_AUTH_INPUT, 2):
            self.wait_for_complete_page_load()  # ожидание загрузки js скриптов, иначе не сработает открытие попапа следующим кликом
            self.find_element_and_click(PassportPagesLocators.PASSPORT_MORE_AUTH_OPTIONS_BTN)
            self.find_element_and_click(PassportPagesLocators.PASSPORT_LOGIN_AUTH_OPTION_ITEM)
