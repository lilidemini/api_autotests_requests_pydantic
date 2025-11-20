from selenium.webdriver.support.wait import WebDriverWait

from utilities.common.utils import insert_data_into_locator
from locators.yango_auth_locators import YangoAuthLocators
from pages.base_pages import BasePage
from utilities.api_helpers.tus2_helper import TUS2APIHelper


class YangoAuthPage(BasePage):

    def __init__(self, driver, env):
        super().__init__(driver)
        self.tus_client = TUS2APIHelper(passport_env=env)
        self.wait_string_in_url('passport')

    def enter_phone_num(self, phone: str):
        if self.is_element_visible(YangoAuthLocators.CLEAR_PHONE_BTN):
            self.find_element_and_click(YangoAuthLocators.CLEAR_PHONE_BTN)
        input_elem = self.get_visible_element(YangoAuthLocators.PHONE_INPUT)
        input_elem.send_keys(phone)
        self.find_element_and_click(YangoAuthLocators.NEXT_BUTTON)
        self.wait_for_staleness(input_elem)

    def enter_sms_code(self, phone: str):
        track_id_input = self.get_present_element(YangoAuthLocators.TRACK_ID, timeout=10)
        WebDriverWait(self.driver, 10).until(lambda _: track_id_input.get_attribute('id'))
        track_id = track_id_input.get_attribute('id').replace('_', '')
        assert track_id, 'Не получили track_id для СМС кода!'

        sms_input = self.get_visible_element(YangoAuthLocators.SMS_CODE_INPUT, timeout=10)
        sms_code = self.tus_client.get_sms_code(phone, track_id).replace('-', '')
        assert sms_code, 'Не получили СМС код для авторизации! Проверьте вручную!'

        sms_input.send_keys(sms_code)
        self.wait_for_staleness(sms_input)

    def skip_account_selection(self, login: str):
        if self.is_element_present(YangoAuthLocators.ACCOUNT_SUGGEST_LIST, 2):
            user_account_locator = insert_data_into_locator(YangoAuthLocators.ACCOUNT_SUGGEST_ITEM, login)
            element = self.get_visible_element(user_account_locator)
            element.click()
            self.wait_for_staleness(element)
