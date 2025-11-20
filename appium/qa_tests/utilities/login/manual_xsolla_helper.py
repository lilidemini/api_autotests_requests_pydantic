import argparse
import time
from retry import retry
from selenium.common import ElementClickInterceptedException, ElementNotInteractableException
from selenium.webdriver.common.by import By

from locators.passport_locators import PassportPagesLocators
from locators.xsolla_auth_locators import PlayhopXsollaAuthLocators
from pages.authorization.xsolla_auth_page import XsollaAuthPage
from pages.base_pages import BasePage
from locators.main_page_locators import PlayhopMainPageLocators
from data.services_config_data import XSOLLA_AUTH_SERVICES, services
from utilities.infra.browser_helper import BrowserSettings, create_browser


"""
Это максимально простая утилита, которая в локальном запуске браузера регистрирует Xsolla аккаунты в списке переданных сервисов.

Запускается только в локальном браузере.
До запуска скрипта - нужен созданный TUS аккаунт, на который будут регистрироваться Xsolla аккаунты.
Указываем аккаунт с "@ya.ru" для корректной регистрации. Почтовый ящик должен быть пуст (новый аккаунт)


Для запуска из консоли (проверьте, что в настройках PATH ведет к вашей директории с автотестом /Users/your-account/arcadia/games/qa/qa_tests:
python utilities/login/manual_xsolla_helper.py --services playhop allwebgames --tus_login=example@ya.ru --tus_password=example_password --expected_password=example_xsolla_password

Для запуска в PyCharm IDE:
- обязательно проверьте Working directory к проекту автотестов /Users/your-account/arcadia/games/qa/qa_tests
- укажите нужные параметры в Script parameters: https://nda.ya.ru/t/hXQIsEMP7GbHgA , например:
  --services playhop allwebgames --tus_login=example@ya.ru --tus_password=example_password --expected_password=example_xsolla_password
"""


def open_browser():
    settings = BrowserSettings(browser='chrome', local=True, test_name='test_account_registration')
    return create_browser(settings)


def register_account_xsolla(driver, main_url, username, password):
    """
    Метод прокликивает Xsolla форму регистрации в сервисе, а потом закрывает Xsolla-окно
    """
    print(main_url)
    driver.get(main_url)
    time.sleep(2)
    page = BasePage(driver)
    page.get_visible_element(PlayhopMainPageLocators.LOGIN_BUTTON).click()
    page.switch_to_window(-1)
    xsolla_auth_page = XsollaAuthPage(driver)
    xsolla_auth_page.switch_to_frame(xsolla_auth_page.xsolla_frame)
    xsolla_auth_page.find_element_and_click(PlayhopXsollaAuthLocators.XSOLLA_REGISTER_BUTTON)
    xsolla_auth_page.get_visible_element(PlayhopXsollaAuthLocators.XSOLLA_REGISTER_EMAIL_INPUT).send_keys(username)
    xsolla_auth_page.get_visible_element(PlayhopXsollaAuthLocators.XSOLLA_REGISTER_PASSWORD_INPUT).send_keys(password)
    xsolla_auth_page.find_element_and_click(PlayhopXsollaAuthLocators.XSOLLA_CREATE_ACCOUNT_BUTTON)
    time.sleep(3)
    driver.close()
    xsolla_auth_page.switch_to_window(0)


@retry((ElementClickInterceptedException, ElementNotInteractableException), tries=2)
def confirm_email_registration(driver, username, password):
    """
    Метод открывает паспорт Я, если не залогинены - логинимся TUS аккаунтом.
    Открывает последнее письмо, находит там ссылку на Xsolla подтверждение аккаунта, кликает.
    После подтверждения - удаляет письмо.
    """
    driver.get('https://passport.yandex.ru/auth/add/login')
    time.sleep(2)
    passport_page = BasePage(driver)
    if driver.find_elements(*PassportPagesLocators.PASSPORT_LOGIN_INPUT):
        passport_page.get_visible_element(PassportPagesLocators.PASSPORT_LOGIN_INPUT).send_keys(username)
        passport_page.element_clickable(PassportPagesLocators.PASSPORT_PASSWORD_BUTTON).click()
        passport_page.get_visible_element(PassportPagesLocators.PASSPORT_PASSWORD_INPUT).send_keys(password)
        passport_page.element_clickable(PassportPagesLocators.PASSPORT_PASSWORD_BUTTON).click()
        time.sleep(3)

    driver.get('https://mail.yandex.ru/')
    passport_page.get_visible_element(
        (By.XPATH, '//*[@data-testid="messages-list_message-item_link"]'), timeout=10
    ).click()
    passport_page.get_visible_element(
        (By.XPATH, '//*[contains(@class, "MessageViewe")]//a[contains(@href, "xsolla")]'), timeout=10
    ).click()
    time.sleep(5)
    passport_page.switch_to_window(1)
    driver.close()
    passport_page.switch_to_window(0)
    passport_page.get_visible_element((By.XPATH, '//button[@id="delete"]')).click()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Регистрация аккаунта в сервисе')
    parser.add_argument(
        '--services', required=True, nargs='+', help='Список сервисов через пробел (example_service another_service)'
    )
    parser.add_argument('--tus_login', required=True, help='Логин для регистрации')
    parser.add_argument('--tus_password', required=True, help='Логин для регистрации')
    parser.add_argument('--expected_password', required=True, help='Нешифрованный пароль для регистрации')

    args = parser.parse_args()

    for games_service in args.services:
        assert (
            games_service in XSOLLA_AUTH_SERVICES
        ), f'Сервис {games_service} не поддерживается (только Xsolla авторизация)'

        driver = open_browser()

        envs_to_register = ['test', 'prestable', 'production']

        for env in envs_to_register:
            service_config = services[games_service]
            url_base = service_config.url_base
            if 'prestable' in env:
                main_url = f'https://games-prestable.{url_base}'
            elif 'test' in env:
                main_url = f'https://games-test.{url_base}'
            else:
                main_url = f'https://{url_base}'

            register_account_xsolla(driver, main_url, args.tus_login, args.expected_password)
            confirm_email_registration(driver, args.tus_login, args.tus_password)
        driver.quit()

        print(
            f'{games_service}: CREATED XSOLLA ACCOUNT {args.tus_login} '
            f'with password {args.expected_password} in envs {envs_to_register}. '
        )
    print('NOTE: in order to commit password to arc, you still need to encrypt it')
