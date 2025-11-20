from locators.xsolla_auth_locators import PlayhopXsollaAuthLocators
from pages.base_pages import BasePage


class XsollaAuthPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.xsolla_frame = self.get_visible_element(PlayhopXsollaAuthLocators.XSOLLA_AUTH_FRAME, 10)

    def enter_authorization_data(self, login, password):
        self.switch_to_frame(self.xsolla_frame)
        self.get_visible_element(PlayhopXsollaAuthLocators.XSOLLA_LOGIN_EMAIL).send_keys(login)
        self.get_visible_element(PlayhopXsollaAuthLocators.XSOLLA_LOGIN_PASSWORD).send_keys(password)
        self.get_visible_element(PlayhopXsollaAuthLocators.XSOLLA_LOGIN_BUTTON).click()
        self.number_of_windows_to_be(num=1, timeout=15)
