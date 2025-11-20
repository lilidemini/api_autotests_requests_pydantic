import allure
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.services_config_data import XSOLLA_AUTH_SERVICES
from locators.passport_locators import (
    PassportMenuLocators,
    PlayhopPassportMenuLocators,
)
from locators.promocodes_locators import PromocodesLocators
from pages.base_pages import BasePage
from pages.currency.balance_modal_element_page import BalanceModalElement
from pages.currency.disabling_ads_tariffs_dialog_pages import DisablingAdsTariffsDialog
from pages.currency.purchase_dialogue_modal_pages import PurchaseDialogueModal
from utilities.currency.utils import skip_disable_adv_tariffs_choice


class PassportPopup:
    """Factory for PassportPopup"""

    def __new__(cls, driver, *args, **kwargs):
        return (
            XsollaPassportPopup(driver, *args, **kwargs)
            if driver.games_service in XSOLLA_AUTH_SERVICES
            else GamesPassportPopup(driver, *args, **kwargs)
        )


class CommonPassportPopup(BasePage):

    @allure.step('Проверка элементов попапа паспорта')
    def soft_check_passport_no_login_popup(self, soft_assert: SoftAsserts):
        """Метод, для проверки попапа незалогина (по клику на пустую аватарку).
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        login_button_locator = (
            PlayhopPassportMenuLocators.USER_PASSPORT_MENU_LOGIN_BTN_XSOLLA
            if self.driver.games_service in XSOLLA_AUTH_SERVICES
            else PassportMenuLocators.USER_PASSPORT_MENU_LOGIN_BTN
        )

        page_elements = [
            (PassportMenuLocators.USER_PASSPORT_MENU_BALANCE, 'Не нашли блок баланса с локатором {}'),
            (
                PassportMenuLocators.USER_PASSPORT_MENU_BALANCE_TITLE,
                'Не нашли заголовок баланса пользователя с локатором {}',
            ),
            (
                PassportMenuLocators.USER_PASSPORT_MENU_BALANCE_CURRENCY,
                'Не нашли значение баланса пользователя с локатором {}',
            ),
            (
                PassportMenuLocators.USER_PASSPORT_MENU_BALANCE_CURRENCY_REFILL,
                'Не нашли кнопку "Пополнить баланс" с локатором {}',
            ),
            (PassportMenuLocators.USER_PASSPORT_MENU_USER, 'Не нашли блок с аватаркой пользователя с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_USER_PIC, 'Не нашли аватарку пользователя с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_USER_NAME, 'Не нашли имя пользователя с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_PROFILE_LINK, 'Не нашли кнопку "Игровой профиль" с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_DISABLE_ADS, 'Не нашли блок отключения рекламы с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_HELP, 'Не нашли кнопку "Помощь" с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_CLOSE, 'Не нашли кнопку крестик закрытия попапа с локатором {}'),
            (
                PromocodesLocators.PROMOCODES_ENTRY_POINT_CATALOGUE_BALANCE_BADGE,
                'Не нашли кнопку "Активировать код" с локатором {}',
            ),
            (login_button_locator, 'Не нашли кнопку войти в попапа с локатором {}'),
        ]

        for locator, message in page_elements:
            self.soft_check_element_visible(soft_assert, locator, message.format(locator))

    @allure.step('Открытие модалки пополнения баланса в попапе паспорта')
    def open_refill_modal(self):
        self.click_through(self.element_clickable(PassportMenuLocators.USER_PASSPORT_MENU_BALANCE_CURRENCY_REFILL))
        return BalanceModalElement(self.driver)

    @allure.step('Проверка элементов попапа паспорта')
    def soft_check_passport_popup(self, lang, soft_assert: SoftAsserts):
        """Метод, для проверки попапа пользователя (по клику на аватарку пользователя).
        На вход принимает объект класса SoftAssert.
        Для правильного использования метода, после его вызова обязательно нужно вызвать метод assert_all()"""

        page_elements = [
            (PassportMenuLocators.USER_PASSPORT_MENU_BALANCE, 'Не нашли блок баланса пользователя с локатором {}'),
            (
                PassportMenuLocators.USER_PASSPORT_MENU_BALANCE_TITLE,
                'Не нашли заголовок баланса пользователя с локатором {}',
            ),
            (
                PassportMenuLocators.USER_PASSPORT_MENU_BALANCE_CURRENCY,
                'Не нашли значение текущего баланса пользователя с локатором {}',
            ),
            (
                PassportMenuLocators.USER_PASSPORT_MENU_BALANCE_CURRENCY_REFILL,
                'Не нашли кнопку "Пополнить баланс" с локатором {}',
            ),
            (PassportMenuLocators.USER_PASSPORT_MENU_USER, 'Не нашли блок с аватаркой пользователя с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_USER_PIC, 'Не нашли аватарку пользователя с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_USER_NAME, 'Не нашли имя пользователя с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_PROFILE_LINK, 'Не нашли кнопку "Игровой профиль" с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_DISABLE_ADS, 'Не нашли блок отключения рекламы с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_HELP, 'Не нашли кнопку "Помощь" с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_CLOSE, 'Не нашли крестик закрытия попапа с локатором {}'),
        ]
        page_elements_ru_lang = [
            (PassportMenuLocators.USER_PASSPORT_MENU_PLUS_LINK, 'Не нашли кнопку "Получить плюс" с локатором {}'),
        ]
        page_elements_yandex = [
            (
                PassportMenuLocators.USER_PASSPORT_MENU_ADD_ACCOUNT_LINK,
                'Не нашли кнопку "Добавить аккаунт" с локатором {}',
            ),
            (PassportMenuLocators.USER_PASSPORT_MENU_EXIT_LINK, 'Не нашли кнопку "Выйти" с локатором {}'),
            (PassportMenuLocators.USER_PASSPORT_MENU_ID_LINK, 'Не нашли ссылку "Yandex ID" с локатором {}'),
        ]
        page_elements_not_yandex = [
            (PlayhopPassportMenuLocators.USER_PASSPORT_MENU_EXIT_LINK, 'Не нашли кнопку "Выйти" с локатором {}'),
            (PlayhopPassportMenuLocators.USER_PASSPORT_MENU_ID_LINK, 'Не нашли ссылку "Xsolla ID" с локатором {}'),
        ]

        if self.driver.games_service in XSOLLA_AUTH_SERVICES:
            page_elements += page_elements_not_yandex
        else:
            page_elements += page_elements_yandex
            if lang == 'ru':
                page_elements += page_elements_ru_lang

        for locator, message in page_elements:
            self.soft_check_element_visible(soft_assert, locator, message.format(locator))

    @allure.step('Нажатие на кнопку "Игровой профиль"')
    def click_profile_button(self):
        self.element_clickable(PassportMenuLocators.USER_PASSPORT_MENU_PROFILE_LINK).click()

    @allure.step('Нажатие на кнопку "Отключение рекламы"')
    def click_disable_adv_button(self, one_day=False):
        self.click_through(self.get_visible_element(PassportMenuLocators.USER_PASSPORT_MENU_DISABLE_ADS))
        if one_day:
            disabling_adv_tariffs = DisablingAdsTariffsDialog(self.driver)
            disabling_adv_tariffs.select_disabling_ads_tariff(one_day=True)
        else:
            skip_disable_adv_tariffs_choice(self.driver)
        return PurchaseDialogueModal(self.driver)

    @allure.step('Нажатие на кнопку "Помощь"')
    def click_help_button(self):
        self.element_clickable(PassportMenuLocators.USER_PASSPORT_MENU_HELP).click()

    @allure.step('Получаем имя пользователя')
    def get_username(self):
        return self.get_visible_element(PassportMenuLocators.USER_PASSPORT_MENU_USER_NAME).text

    @allure.step('Закрываем попап')
    def close_passport_popup(self):
        self.click_through(self.get_visible_element(PassportMenuLocators.USER_PASSPORT_MENU_CLOSE))
        self.element_invisible(PassportMenuLocators.USER_PASSPORT_MENU)

    @allure.step('Нажатие на кнопку "ID"')
    def click_id_link_button(self):
        locator = (
            PlayhopPassportMenuLocators.USER_PASSPORT_MENU_ID_LINK
            if self.driver.games_service in XSOLLA_AUTH_SERVICES
            else PassportMenuLocators.USER_PASSPORT_MENU_ID_LINK
        )
        self.find_element_and_click(locator)

    @allure.step('Нажатие на кнопку "Выйти" из аккаунта')
    def click_exit_button(self):
        locator = (
            PlayhopPassportMenuLocators.USER_PASSPORT_MENU_EXIT_LINK
            if self.driver.games_service in XSOLLA_AUTH_SERVICES
            else PassportMenuLocators.USER_PASSPORT_MENU_EXIT_LINK
        )
        self.find_element_and_click(locator)


class GamesPassportPopup(CommonPassportPopup):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            PassportMenuLocators.USER_PASSPORT_MENU, 10
        ), f'Не нашли блок меню с локатором {PassportMenuLocators.USER_PASSPORT_MENU}'

    @allure.step('Нажимаем кнопку логина в попапе паспорта')
    def click_login_button(self):
        self.find_element_and_click(PassportMenuLocators.USER_PASSPORT_MENU_LOGIN_BTN)

    @allure.step('Нажатие на кнопку "Яндекс Плюс"')
    def click_plus_link_button(self):
        self.element_clickable(PassportMenuLocators.USER_PASSPORT_MENU_PLUS_LINK).click()


class XsollaPassportPopup(CommonPassportPopup):
    def __init__(self, driver):
        super().__init__(driver)
        assert self.is_element_present(
            PlayhopPassportMenuLocators.USER_PASSPORT_MENU, 10
        ), f'Не нашли блок меню с локатором {PlayhopPassportMenuLocators.USER_PASSPORT_MENU}'

    @allure.step('Нажимаем кнопку логина в попапе паспорта')
    def click_login_button(self):
        locator = (
            PlayhopPassportMenuLocators.USER_PASSPORT_MENU_LOGIN_BTN_XSOLLA
            if self.driver.games_service in XSOLLA_AUTH_SERVICES
            else PlayhopPassportMenuLocators.USER_PASSPORT_MENU_LOGIN_BTN
        )
        self.find_element_and_click(locator)
