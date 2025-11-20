import random
import time

import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from retry import retry
from selenium.common.exceptions import TimeoutException

from pages.currency.balance_modal_pack_element_page import BalanceModalPackElement
from utilities.currency.utils import get_total_price_from_header_using_script, get_price_value_and_currency
from locators.external_elements_locators import ExternalElementsLocators
from pages.base_pages import BasePage


class BalanceModalElement(BasePage):
    def __init__(self, driver):
        self.locator = (
            ExternalElementsLocators.BALANCE_REFILL_MOBILE
            if driver.is_mobile
            else ExternalElementsLocators.BALANCE_REFILL
        )
        super().__init__(driver, self.locator)
        assert self.is_element_present(self.locator, 15), f'Не нашли окно пополнения баланса с локатором {self.locator}'
        self.element_invisible(ExternalElementsLocators.BALANCE_REFILL_LOADER, timeout=10)

    def get_custom_input_element(self):
        return self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_CUSTOM_INPUT)

    def get_title_text(self):
        return self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TITLE).text

    @allure.step('Получаем итоговую стоимость из шапки окна пополнения')
    def get_price_components_from_header(self, lang, price_value, currency='RUB'):
        """
        С помощью скрипта получаем цену с корректным расположением валюты и разделителем.
        Проверяем, что данная цена действительно содержится в шапке,
        Преобразовываем цену в формат (значение, валюта).
        """
        header_text = self.get_title_text()
        price = get_total_price_from_header_using_script(self.driver, lang, price_value, currency)
        assert price in header_text, f'Не получили цену "{price}" в шапке окна пополнения. Текст шапки {header_text}'
        return get_price_value_and_currency(price, lang)

    @allure.step('Возвращаем пакет, на котором фокус')
    def get_active_pack(self):
        self.get_packs()
        for pack in self.packs:
            if 'balance-refill__pack_active' in pack.driver.get_attribute('class'):
                return pack

    @allure.step('Выбираем случайный пак (за исключением активного и кастомного)')
    def select_random_pack(self):
        self.get_packs()
        if self.driver.is_mobile:
            self.packs.pop(0)
        packs_to_select = []
        for pack in self.packs:
            if 'pack_active' in pack.driver.get_attribute('class'):
                continue
            packs_to_select.append(pack)
        random_pack = random.choice(packs_to_select)
        random_pack.click()
        return random_pack

    @allure.step('Проверка выбранного валютного пакета')
    def check_active_pack_is_correct(self, selected_pack):
        assert 'balance-refill__pack_active' in selected_pack.driver.get_attribute(
            'class'
        ), 'Пакет неактивен после нажатия по нему'
        popup_title = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TITLE)
        assert (
            selected_pack.provide.text in popup_title.text
        ), f'В заголовке отсутствует стоимость пакета, текст заголовка {popup_title.text}'
        assert (
            selected_pack.recieve.text in popup_title.text
        ), f'В заголовке отсутствует количество портальной валюты, текст заголовка {popup_title.text}'

    def get_balance_text(self):
        return self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_CURRENT, 15).text

    def click_custom_pack_mobile(self):
        [x for x in self.get_packs().packs if x.custom][0].click()
        time.sleep(1)  # дополнительная пауза для purchases/currency/create rate limiter

    @allure.step('Собираем все паки, предложенные в окне пополнения')
    def get_packs(self):
        self.packs = [
            BalanceModalPackElement(self.driver, pack)
            for pack in self.get_visible_elements(ExternalElementsLocators.BALANCE_REFILL_PACK)
        ]
        if self.driver.is_mobile:
            assert len([pack for pack in self.packs if pack.custom]) == 1, 'Всего один кастомный пакет!'
        return self

    def send_data_into_custom(self, value_to_send):
        if self.driver.is_mobile:
            with allure.step('Клик по кастом-паку'):
                self.click_custom_pack_mobile()
        custom_input = self.get_custom_input_element()
        with allure.step(f'Вводим в поле для ввода значение {value_to_send}'):
            for symbol in str(value_to_send):
                custom_input.send_keys(symbol)
                time.sleep(1.1)  # дополнительная пауза для purchases/currency/create rate limiter

    @allure.step('Закрытие окна пополнения баланса')
    def close(self):
        close_btn_locator = (
            ExternalElementsLocators.BALANCE_REFILL_CLOSE_BUTTON_MOBILE
            if self.driver.is_mobile
            else ExternalElementsLocators.BALANCE_REFILL_CLOSE_BUTTON
        )
        self.element_clickable(close_btn_locator).click()

    @allure.step('Нажатие на кнопку "Пополнить баланс" в окне оплаты')
    def click_top_up_button(self):
        top_up_button_locator = ExternalElementsLocators.BALANCE_REFILL_TOP_UP_BUTTON
        self.get_visible_element(top_up_button_locator).click()
        self.element_invisible(top_up_button_locator)

    @retry((TimeoutException, AssertionError), tries=3, delay=1, logger=None)
    def get_tooltip_text(self):
        if not self.driver.is_mobile:
            # to see tooltip if viewport was forcefully scrolled down by xsolla
            popup_header_element = self.get_present_element(ExternalElementsLocators.BALANCE_REFILL, 2)
            self.scroll_to_web_element(popup_header_element)
        text = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_ONBOARDING_TOOLTIP, 2).text
        if text != '':
            return text
        raise TimeoutException(
            f'Не нашли текст всплывающей подсказки {ExternalElementsLocators.BALANCE_REFILL_ONBOARDING_TOOLTIP}'
        )

    @allure.step('Проверка компонентов кнопки авторизации')
    def soft_check_auth_link(self):
        """
        Софт-ассерты проверки ссылки для авторизации в футере окна пополнения
        """
        soft = SoftAsserts()
        soft.assert_true(
            self.is_element_present(ExternalElementsLocators.BALANCE_REFILL_AUTH_ICON),
            f'Не нашли иконку в футере окна пополнения {ExternalElementsLocators.BALANCE_REFILL_AUTH_ICON}',
        )
        soft.assert_true(
            self.is_element_present(ExternalElementsLocators.BALANCE_REFILL_AUTH_TEXT),
            f'Не нашли текстовое сообщение в футере окна пополнения {ExternalElementsLocators.BALANCE_REFILL_AUTH_TEXT}',
        )
        soft.assert_true(
            self.is_element_present(ExternalElementsLocators.BALANCE_REFILL_EMAIL_HEADER),
            f'Не нашли заголовок в поле ввода электронной почты {ExternalElementsLocators.BALANCE_REFILL_EMAIL_HEADER}',
        )
        soft.assert_true(
            self.is_element_present(ExternalElementsLocators.BALANCE_REFILL_EMAIL_INPUT),
            f'Не нашли поле ввода электронной почты {ExternalElementsLocators.BALANCE_REFILL_EMAIL_INPUT}',
        )
        soft.assert_true(
            self.is_element_present(ExternalElementsLocators.BALANCE_REFILL_AUTH_LINK),
            f'Не нашли ссылку для авторизации {ExternalElementsLocators.BALANCE_REFILL_AUTH_LINK}',
        )
        soft.assert_all()

    def click_on_arrow(self):
        self.element_clickable(ExternalElementsLocators.BALANCE_REFILL_ARROW).click()
