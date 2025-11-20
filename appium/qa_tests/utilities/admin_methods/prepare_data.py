import time

from locators.admin_dev_page_locators import AdminNewDevPageLocators
from data.accounts.admin_account_data import ADMIN_OLD_DEV
from locators.external_elements_locators import UtilityLocators
from pages.base_pages import BasePage
from utilities.infra.config_data import Config
from utilities.api_helpers.base_client import APIHelper
from utilities.api_helpers.helpers import get_auth_cookies
from utilities.login.login_user import login_user


def get_admin_app_data(driver, admin_url):
    url = f'{admin_url}api/applications?page-size=15&page-number=0&filter-mode=and&order-by=changed:desc'
    driver._get_selenium(url)
    page = BasePage(driver)

    import json

    json_data = json.loads(page.get_present_element(UtilityLocators.PREFORMATTED_TEXT_ELEMENT).text)
    app_count = json_data.get('records-count', 0)
    return app_count, json_data


def create_developer_and_get_csrf(driver):
    page = BasePage(driver)
    if driver.find_elements(*AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_TIP):
        page.get_present_element(AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_TEXT_INPUT_CONTROL).send_keys(
            f'{ADMIN_OLD_DEV.login}-{time.time()}'
        )
        page.get_present_element(AdminNewDevPageLocators.DEV_ACCOUNT_CREATE_PAGE_BUTTON_CREATE).click()
        time.sleep(2)
    csrf = page.get_present_element(AdminNewDevPageLocators.CSRF_TOKEN_META).get_attribute('content')
    return csrf


def admin_tests_prepare_data(driver, configuration):
    config = Config(
        sw_oauth=configuration.getoption('sw_oauth'),
        env=configuration.getoption('games_env', None),
        local=configuration.getoption('games_local', None),
        custom=configuration.getoption('custom_url', None),
        admin_token=configuration.getoption('admin_token', None),
    )
    driver.get(config.ADMIN_URL)
    login_user(driver, yandex_account=ADMIN_OLD_DEV)
    driver.get(config.ADMIN_URL)
    csrf = create_developer_and_get_csrf(driver)

    amount_already, json_data = get_admin_app_data(driver, admin_url=config.ADMIN_URL)

    expected_app_count = 20
    max_api_fails = 15  # чтобы ограничить количество попыток создать приложение в случае проблем с API

    api_helper = APIHelper(config)
    auth_cookies = get_auth_cookies(driver)

    if amount_already < expected_app_count:
        for i in range(expected_app_count + max_api_fails):
            success_added = api_helper.prepare_admin_application(csrf, auth_cookies)
            if not success_added:
                max_api_fails -= 1
            else:
                amount_already, json_data = get_admin_app_data(driver, admin_url=config.ADMIN_URL)

            if amount_already >= expected_app_count or max_api_fails == 0:
                break

    return json_data
