import time

from locators.passport_locators import StaffPassportLocators
from pages.base_pages import BasePage


class StaffPage(BasePage):
    def get_webauth_token(self, session_config, retries=7):
        self.wait_for_complete_page_load()
        buttons_to_skip = [
            StaffPassportLocators.STAFF_WEBAUTH_BUTTON,
            StaffPassportLocators.STAFF_UNVERIFIED_BUTTON,
            StaffPassportLocators.STAFF_LOGIN_BUTTON,
        ]
        for locator in buttons_to_skip:
            self.skip_weboauth_user_button(locator)

        for _ in range(retries):
            try:
                session_config.option.webauth = self.driver.get_cookie_value('webauth_oauth_token')
                session_config.option.session_prepared = True
                break
            except ValueError:
                time.sleep(0.1)

    def skip_weboauth_user_button(self, locator: tuple):
        # иногда может отображаться кнопка "Войти как ..." для сервиса Webauth, этот метод ее скипает
        # аналогично скип пытается работать для окна "Сервис еще не верифицирован"
        staff_buttons = self.driver.find_elements(*locator)
        if staff_buttons:
            self.hover_element(staff_buttons[0])
            self.click_through(staff_buttons[0])
            time.sleep(1)
