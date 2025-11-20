import os
import time

import allure
import pytest
from selenium.common import TimeoutException, NoSuchWindowException

from data.accounts.base_accounts_data import YangoAccount, XsollaAccount, YandexAccount
from data.accounts.games_account_data import YNDX_DEFAULT_ACCOUNT
from data.accounts.playhop_account_data import XSOLLA_DEFAULT_ACCOUNT
from data.accounts.yango_accounts_data import YANGO_DEFAULT_ACCOUNT
from data.infra_const import UA_POSTFIX
from data.services_config_data import ServiceNames, XSOLLA_AUTH_SERVICES
from locators.game_page_locators import GamePageLocators
from locators.main_page_locators import MainPageLocators
from locators.passport_locators import PassportPagesLocators, StaffPassportLocators
from pages.authorization.passport_auth_page import PassportAuthPage
from pages.authorization.xsolla_auth_page import XsollaAuthPage
from pages.authorization.yango_auth_page import YangoAuthPage
from pages.base_pages import BasePage
from pages.passport_popup_pages import PassportPopup
from utilities.login.api_auth import auth_xsolla_with_api, auth_api_tus


@allure.step('Нажатие на кнопку авторизации')
def click_login_button(page: BasePage):
    """Clicks on login button"""
    if page.driver.is_mobile:
        page.element_clickable(MainPageLocators.USER_PASSPORT_CONTROL_NO_LOGIN).click()
        user_passport_menu = PassportPopup(page.driver)
        user_passport_menu.click_login_button()
    else:
        page.find_element_and_click(MainPageLocators.LOGIN_BUTTON)


@allure.step('Авторизация пользователем {yandex_account} (в xsolla: {xsolla_account} | в yango: {yango_account})')
def login_user(
    driver,
    lang='ru',
    full=False,
    yandex_account: YandexAccount = YNDX_DEFAULT_ACCOUNT,
    xsolla_account: XsollaAccount = XSOLLA_DEFAULT_ACCOUNT,
    yango_account: YangoAccount = YANGO_DEFAULT_ACCOUNT,
):
    pre_login_page = BasePage(driver)
    if getattr(driver, 'is_int_service', False):
        if driver.games_service == ServiceNames.YANGO:
            if xsolla_account != XSOLLA_DEFAULT_ACCOUNT:
                pytest.skip(
                    'Временный скип тестов для не дефолтных аккаунтов https://st.yandex-team.ru/GAMESAUTOMATION-1864'
                )
            if full:
                auth_yango_ui(driver, yango_account)
            else:
                auth_api_tus(driver, yango_account)
        elif full:
            login_user_playhop(driver, xsolla_account)
        else:
            auth_xsolla_with_api(driver, xsolla_account)
        driver.add_autotests_user_agent_postfix(UA_POSTFIX)  # иногда после авторизации теряется UA
    else:
        custom_tld = 'ru' if '.ru' in driver.current_url else 'com'
        initial_url = driver.current_url
        if full:
            return login_user_full(driver, lang=lang)
        elif yandex_account.is_tus2:
            auth_api_tus(driver, yandex_account, custom_tld)
        else:
            if (
                'prestable' in driver.current_url
                or 'test' in driver.current_url
                and 'crowdtest' not in driver.current_url
            ):
                auth_url = f'https://passport-test.yandex.{custom_tld}/auth?retpath={initial_url}'
            else:
                auth_url = f'https://passport.yandex.{custom_tld}/auth?retpath={initial_url}'
            driver._post_selenium(
                auth_url,
                data={'login': yandex_account.login, 'passwd': yandex_account.decrypted_password},
                disable_antirobot=True,
            )
            driver.add_autotests_user_agent_postfix(UA_POSTFIX)
            if 'passport' in driver.current_url and driver.find_elements(*PassportPagesLocators.PASSPORT_AUTH_DIALOGUE):
                for _ in range(5):
                    driver.refresh()
                    accounts = driver.find_elements(*PassportPagesLocators.PASSPORT_ACCOUNT_ITEM)
                    if accounts:
                        accounts[0].click()
                        break
                    else:
                        time.sleep(0.5)
                        continue
        if 'passport.yandex-team' in driver.current_url:
            pre_login_page.get_present_element(StaffPassportLocators.LOGIN_FIELD).send_keys('robot-leprechaun')
            pre_login_page.get_present_element(StaffPassportLocators.PASSWORD_FIELD).send_keys(driver.crowd_pwd)
            pre_login_page.get_present_element(StaffPassportLocators.SUBMIT_BUTTON).click()
        time.sleep(1)  # additional wait due to more passport redirects

        if initial_url not in driver.current_url:
            # при запусках с флагами могут теряться флаги после редиректов
            driver.get(initial_url)
        return


def login_user_playhop(driver, account: XsollaAccount):
    BasePage(driver).switch_to_window(-1)
    xsolla_auth_page = XsollaAuthPage(driver)
    xsolla_auth_page.enter_authorization_data(account.login, account.decrypted_password)
    BasePage(driver).switch_to_window(0)
    time.sleep(2)  # additional wait for xsolla auth


@allure.step('Авторизация через попап паспорта')
def login_user_full(driver, lang='ru', distrib=False):
    """Passport login from page header"""

    passport_page = PassportAuthPage(driver)

    login_input_locator = (
        PassportPagesLocators.PASSPORT_LOGIN_INPUT_DISTR if distrib else PassportPagesLocators.PASSPORT_LOGIN_INPUT
    )

    try:
        passport_page.skip_login_by_phone()
        passport_login_input = passport_page.element_clickable(login_input_locator, 15)
    except TimeoutException:
        driver.refresh()
        passport_page.skip_login_by_phone()
        passport_login_input = passport_page.element_clickable(login_input_locator, 15)
    if popup_quick_login_skip := driver.find_elements(*PassportPagesLocators.PASSPORT_POPUP_QUICK_LOGIN_SKIP):
        popup_quick_login_skip[0].click()
        time.sleep(2)
    if account_toggles := driver.find_elements(*PassportPagesLocators.PASSPORT_ACCOUNT_TOGGLES_BUTTON):
        for toggle in account_toggles:
            passport_login_input = passport_page.element_clickable(login_input_locator, 5)
            txt = passport_login_input.get_attribute('placeholder') or passport_login_input.get_attribute('aria-label')
            if 'email' in txt:
                break
            else:
                toggle.click()
    passport_login_input.send_keys(YNDX_DEFAULT_ACCOUNT.login)
    passport_login_button = passport_page.element_clickable(PassportPagesLocators.PASSPORT_LOGIN_BUTTON)
    passport_login_button.click()
    passport_password_input = passport_page.element_clickable(PassportPagesLocators.PASSPORT_PASSWORD_INPUT, 5)
    passport_password_input.send_keys(YNDX_DEFAULT_ACCOUNT.decrypted_password)
    passport_page.element_clickable(PassportPagesLocators.PASSPORT_PASSWORD_BUTTON).click()

    try:
        # Если страница авторизации закрылась, то останавливаем выполнение кода в функции (команда return).
        passport_page.number_of_windows_to_be(1, timeout=5)
        driver.switch_to.window(driver.window_handles[0])
        return
    except TimeoutException:
        # Если страница авторизации не закрылась, то продалжаем выполнение кода
        pass

    try:
        passport_page.skip_additional_passport_screens()
        passport_page.skip_fingerprint_screen()
        passport_page.wait_passport_screen_redirect()

        if merge_dialog_buttons := driver.find_elements(*GamePageLocators.MERGE_DIALOG):
            merge_dialog_buttons[0].click()

        custom_tld = 'ru' if lang == 'ru' else 'com'
        os.environ[f"GAMES_AUTH_SID_{custom_tld}"] = driver.get_cookie_value('Session_id')
        os.environ[f"GAMES_AUTH_SID2_{custom_tld}"] = driver.get_cookie_value('sessionid2')
        os.environ[f"GAMES_AUTH_YID_{custom_tld}"] = driver.get_cookie_value('yandexuid')
    except NoSuchWindowException:
        driver.switch_to.window(driver.window_handles[0])
    except TypeError:
        pass


@allure.step('Авторизация в Yango через UI')
def auth_yango_ui(driver, account: YangoAccount):
    if 'passport' not in driver.current_url:
        click_login_button(BasePage(driver))

    auth_page = YangoAuthPage(driver, account.env)
    auth_page.wait_for_complete_page_load()
    auth_page.enter_phone_num(account.phone)
    auth_page.enter_sms_code(account.phone)
    auth_page.skip_account_selection(account.login)


def check_id_page_url(driver, config, lang: str, origin: str):
    page = BasePage(driver)

    id_env = 'id-test' if config.ENV in ['testing', 'prestable'] else 'id'

    if driver.games_service in XSOLLA_AUTH_SERVICES:
        expected_url = 'useraccount.xsolla.com/profile'
    elif driver.games_service == ServiceNames.YANGO:
        expected_url = f'{id_env}.yango.com/?origin={origin}'
    else:
        tld = 'ru' if lang == 'ru' else 'com'
        expected_url = f'{id_env}.yandex.{tld}/?origin={origin}'

    page.wait_string_in_url(expected_url)
