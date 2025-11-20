import re
import time

import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from locators.game_page_locators import GamePagePurchaseModalLocators
from pages.base_pages import BasePage
from pages.currency.balance_modal_pack_element_game_page import BalanceModalPackElementGamePage
from pages.external_elements_locators_pages import reinit_clear_method
from data.langs_domains import LANG_EN
from data.page_elements import PRICE_FOR_TEXT


class BalanceModalElementGamePage:
    """Factory for BalanceModalElementGamePage"""

    def __new__(cls, driver, *args, **kwargs):
        return (
            PlayhopBalanceModalElementGamePage(driver, *args, **kwargs)
            if getattr(driver, 'is_int_service', False)
            else GamesBalanceModalElementGamePage(driver, *args, **kwargs)
        )


class CommonBalanceModalElementGamePage(BasePage):
    packs: list[BalanceModalPackElementGamePage]

    @allure.step('Собираем все паки, предложенные в окне пополнения')
    def get_packs(self):
        self.packs = [
            BalanceModalPackElementGamePage(self.driver, pack)
            for pack in self.get_visible_elements(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK)
        ]
        return self

    def _init_custom_input(self):
        self.custom_input = self.get_custom_input_element()
        reinit_clear_method(self.custom_input)
        pattern = [int(x) for x in re.findall(r'\b\d+\b', self.custom_input.get_attribute('placeholder'))]
        self.custom_input.min_amount = min(pattern)
        self.custom_input.max_amount = max(pattern)

    @allure.step('Нажатие по кастом-паку покупки валюты')
    def click_custom_pack_mobile(self):
        packs = self.get_packs().packs
        packs[0].click()
        self._init_custom_input()

    @allure.step('Получение поля ввода кастомного значения валюты')
    def get_custom_input_element(self):
        return self.get_visible_element(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_INPUT)

    @allure.step('Вводим в поле для ввода значение {value_to_send}')
    def send_input_to_custom_field(self, value_to_send):
        custom_input = self.get_custom_input_element()
        for symbol in str(value_to_send):
            custom_input.send_keys(symbol)
            time.sleep(1)  # дополнительная пауза для purchases/currency/create rate limiter

    @allure.step('Проверка отсутствия элементов для неавторизованного аккаунта')
    def soft_check_no_auth_options_present(self, soft: SoftAsserts):
        elements_list = [
            (GamePagePurchaseModalLocators.BALANCE_REFILL_AUTH_LINK, 'Кнопка авторизации должна отсутствовать!'),
            (GamePagePurchaseModalLocators.BALANCE_REFILL_AUTH_ICON, 'Иконка авторизации должна отсутствовать!'),
            (GamePagePurchaseModalLocators.BALANCE_REFILL_AUTH_TEXT, 'Текст авторизации должен отсутствовать!'),
            (GamePagePurchaseModalLocators.BALANCE_REFILL_EMAIL_HEADER, 'Заголовок ввода почты должен отсутствовать!'),
            (GamePagePurchaseModalLocators.BALANCE_REFILL_EMAIL_INPUT, 'Поле ввода почты должно отсутствовать!'),
        ]
        for element, err_msg in elements_list:
            soft.assert_false(self.is_element_present(element), err_msg)

    @allure.step('Получаем паки и сравниваем тексты в них с заголовком окна')
    def check_packs_texts(self):
        expected_selected_attribute = 'play-prepaid-block__currency-pack_selected_yes'

        self.get_packs()
        for pack in self.packs:
            pack.click()
            assert expected_selected_attribute in pack.driver.get_attribute(
                'class'
            ), f'После клика выбранный пак не стал отображаться активным (нет аттрибута {expected_selected_attribute})'
            popup_title = self.get_visible_element(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_TITLE)
            assert (
                pack.provide.text in popup_title.text
            ), f'Не нашли ожидаемую фразу "{pack.provide.text}" в заголовке попапа: "{popup_title.text}"'
            assert (
                pack.recieve.text in popup_title.text
            ), f'Не нашли ожидаемую фразу "{pack.recieve.text}" в заголовке попапа: "{popup_title.text}"'
            time.sleep(1.5)  # для дополнительной паузы между кликами по пакетам


class GamesBalanceModalElementGamePage(CommonBalanceModalElementGamePage):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL, 15
        ), f'Не нашли окно пополнения баланса с локатором {GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL}'
        self.element_invisible(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_SPINNER, timeout=15)

        self.close_button_locator = (
            GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CLOSE_BUTTON_MOBILE
            if driver.is_mobile
            else GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CLOSE_BUTTON
        )

    def soft_check_balance_modal_popup(self, soft_assert: SoftAsserts):
        """Метод, для проверки окна оплаты софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(self.close_button_locator),
            f'Не нашли кнопку закрытия окна с локатором {self.close_button_locator}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_TITLE),
            f'Не нашли заголовок окна оплаты с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_CURRENCY_TITLE),
            f'Не нашли значение на какую сумму пополняем баланс (в заголовке) с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_CURRENCY_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_PRICE_TITLE),
            f'Не нашли значение суммы оплаты (в заголовке) с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_PRICE_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_CURRENT, 15),
            f'Не нашли текущий баланс в заголовке с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_CURRENT}',
        )
        if not self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_DESCRIPTION),
                f'Не нашли описание, что такое ЯН с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_DESCRIPTION}',
            )
            soft_assert.assert_true(
                self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_CUSTOM_INPUT_BLOCK),
                f'Не нашли блок ввода "Другое количество" с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_CUSTOM_INPUT_BLOCK}',
            )
            soft_assert.assert_true(
                self.is_element_present(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_INPUT),
                f'Не нашли инпут ввода "Другое количество" с локатором {GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_INPUT}',
            )
        else:
            soft_assert.assert_true(
                self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_CUSTOM_INPUT_BLOCK_MOBILE),
                f'Не нашли инпут ввода почты с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_CUSTOM_INPUT_BLOCK_MOBILE}',
            )

    @allure.step('Получение стоимости выбранного пака')
    def get_active_pack_price(self):
        lang = self.driver.service_config.default_int_lang
        price_text = PRICE_FOR_TEXT[lang]
        active_pack = self.get_visible_element(GamePagePurchaseModalLocators.BALANCE_REFILL_ACTIVE_PACK)
        active_pack_text = active_pack.text
        re_pattern = fr'{price_text} ₽(\d+)' if lang == LANG_EN else fr'{price_text} (\d+) ₽'
        price_from_pack = re.search(re_pattern, active_pack_text).group(1)
        return price_from_pack

    @allure.step('Проверка, что итоговая сумма в платежной форме Xsolla соответствует сумме в выбранном паке')
    def check_prices(self, pack_price, header_price):
        price_from_total = self.xsolla.total.replace('.00', '').replace(',00', '')
        price_from_total = re.findall(r'(\d+)', price_from_total)[0]
        price_from_header = header_price.replace('₽', '').strip()
        assert price_from_total == pack_price == price_from_header, (
            f'Стоимости отличаются!\n'
            f'Цена за пакет в платежной форме Xsolla {price_from_total}, цена в пакете {pack_price}, '
            f'цена в шапке {price_from_header}'
        )

    @allure.step('Получаем текст заголовка')
    def get_title_text(self):
        return self.get_visible_element(GamePagePurchaseModalLocators.BALANCE_REFILL_TITLE).text

    @allure.step('Нажимаем на заголовок')
    def click_title(self):
        self.scroll_to_click(self.get_visible_element(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_TITLE))

    @allure.step('Получаем текст цены в заголовке окна пополнения')
    def get_title_price_text(self):
        return self.get_visible_element(GamePagePurchaseModalLocators.BALANCE_REFILL_PRICE_TITLE).text

    @allure.step('Поиск минимального значения в поле ввода кастом-пака')
    def get_custom_input_min_amount(self):
        custom_input = self.get_custom_input_element()
        return int(custom_input.get_attribute('min'))

    @allure.step('Нажатие кнопки "Далее" в окне пополнения валюты')
    def click_next_button(self):
        self.element_clickable(GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_BUTTON).click()

    @allure.step('Ввод значения {value_to_send} в поле покупки валюты')
    def send_data_into_custom(self, value_to_send):
        if self.driver.is_mobile:
            with allure.step('Клик по кастом-паку'):
                self.click_custom_pack_mobile()
        self.send_input_to_custom_field(value_to_send)

    @allure.step('Закрытие окна пополнения баланса')
    def close(self):
        self.element_clickable(self.close_button_locator).click()


class PlayhopBalanceModalElementGamePage(CommonBalanceModalElementGamePage):

    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL, 15
        ), f'Не нашли окно пополнения баланса с локатором {GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL}'
        self.element_invisible(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_SPINNER, timeout=15)

        self.close_button_locator = (
            GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CLOSE_BUTTON_MOBILE
            if driver.is_mobile
            else GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CLOSE_BUTTON
        )

    def soft_check_balance_modal_popup(self, soft_assert: SoftAsserts):
        """Метод, для проверки окна оплаты софт-ассертами.
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        soft_assert.assert_true(
            self.is_element_present(self.close_button_locator),
            f'Не нашли кнопку закрытия окна с локатором {self.close_button_locator}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_TITLE),
            f'Не нашли заголовок окна оплаты с локатором {GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_CURRENCY_TITLE),
            f'Не нашли значение на какую сумму пополняем баланс (в заголовке) с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_CURRENCY_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_PRICE_TITLE),
            f'Не нашли значение суммы оплаты (в заголовке) с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_PRICE_TITLE}',
        )
        soft_assert.assert_true(
            self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_CURRENT, 15),
            f'Не нашли значение текущего баланса с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_CURRENT}',
        )
        if not self.driver.is_mobile:
            soft_assert.assert_true(
                self.is_element_present(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_DESCRIPTION),
                f'Не нашли описание, что такое Хоп с локатором {GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_DESCRIPTION}',
            )
            soft_assert.assert_true(
                self.is_element_present(
                    GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_CUSTOM_AMOUNT_BLOCK
                ),
                f'Не нашли блок ввода "Другое количество" с локатором {GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_CUSTOM_AMOUNT_BLOCK}',
            )
            soft_assert.assert_true(
                self.is_element_present(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_INPUT),
                f'Не нашли инпут ввода "Другое количество" с локатором {GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_INPUT}',
            )
        else:
            soft_assert.assert_true(
                self.is_element_present(GamePagePurchaseModalLocators.BALANCE_REFILL_CUSTOM_INPUT_BLOCK_MOBILE),
                f'Не нашли инпут ввода почты с локатором {GamePagePurchaseModalLocators.BALANCE_REFILL_CUSTOM_INPUT_BLOCK_MOBILE}',
            )

    @allure.step('Получение стоимости выбранного пака')
    def get_active_pack_price(self):
        lang = self.driver.service_config.default_int_lang
        price_text = PRICE_FOR_TEXT[lang]
        active_pack = self.get_visible_element(GamePagePurchaseModalLocators.BALANCE_REFILL_ACTIVE_PACK)
        active_pack_text = active_pack.text
        re_pattern = fr'{price_text} ₽(\d+)' if lang == LANG_EN else fr'{price_text} (\d+) ₽'
        price_from_pack = re.search(re_pattern, active_pack_text).group(1)
        return price_from_pack

    @allure.step('Проверка, что итоговая сумма в платежной форме Xsolla соответствует сумме в выбранном паке')
    def check_prices(self, pack_price, header_price):
        price_from_total = self.xsolla.total.replace('.00', '').replace(',00', '')
        price_from_total = re.findall(r'(\d+)', price_from_total)[0]
        price_from_header = header_price.replace('₽', '').strip()
        assert price_from_total == pack_price == price_from_header, (
            f'Стоимости отличаются!\n'
            f'Цена за пакет в платежной форме Xsolla {price_from_total}, цена в пакете {pack_price}, '
            f'цена в шапке {price_from_header}'
        )

    @allure.step('Поиск минимального значения в поле ввода кастом-пака')
    def get_custom_input_min_amount(self):
        custom_input = self.get_custom_input_element()
        return int(custom_input.get_attribute('min'))

    @allure.step('Получаем текст заголовка')
    def get_title_text(self):
        return self.get_visible_element(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_TITLE).text

    @allure.step('Нажимаем на заголовок')
    def click_title(self):
        self.scroll_to_click(self.get_visible_element(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_TITLE))

    @allure.step('Получаем текст цены в заголовке окна пополнения')
    def get_title_price_text(self):
        return self.get_visible_element(GamePagePurchaseModalLocators.BALANCE_REFILL_PRICE_TITLE).text

    @allure.step('Ввод значения {value_to_send} в поле покупки валюты')
    def send_data_into_custom(self, value_to_send):
        if self.driver.is_mobile:
            with allure.step('Клик по кастом-паку'):
                self.click_custom_pack_mobile()
        self.send_input_to_custom_field(value_to_send)

    @allure.step('Закрытие окна пополнения баланса')
    def close(self):
        self.element_clickable(self.close_button_locator).click()

    @allure.step('Нажатие кнопки "Далее" в окне пополнения валюты')
    def click_next_button(self):
        self.element_clickable(GamePagePurchaseModalLocators.BALANCE_REFILL_GAME_PAGE_EMAIL_BUTTON).click()
