import allure
import pytest

from utilities.common.utils import get_expected_lang
from data.accounts.games_account_data import YNDX_EUR_ACCOUNT, YNDX_NO_YANS
from data.accounts.playhop_account_data import XSOLLA_NULL_BALANCE
from data.services_config_data import MAIN_SERVICES, ServiceNames
from locators.passport_locators import PassportMenuLocators
from locators.profile_page_locators import GamesProfilePageLocators
from locators.purchase_dialogue_locators import PurchaseDialogueLocators
from mapping.metrika.catalogue_purchase_mapping import (
    test_metrika_catalogue_profile_disable_ad_button_authorized_mapping,
    test_metrika_purchase_open_and_opened_catalogue_in_balance_mapping,
    test_metrika_purchase_open_and_opened_catalogue_without_balance_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.passport_popup_pages import PassportPopup
from pages.profile_pages import ProfilePage
from utilities.login.login_user import login_user
from utilities.metrika.request_and_metrika import (
    wait_metrika_request_sent,
    check_multiple_logs_by_regex,
    get_metrika_logs,
)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_catalogue_profile_disable_ad_button_authorized_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_catalogue_profile_disable_ad_button_authorized(driver, config):
    with allure.step('Открытие страницы профиля'):
        driver.get(config.make_url(config.PROFILE_URL))
    login_user(driver, yandex_account=YNDX_EUR_ACCOUNT)
    profile_page = ProfilePage(driver)
    with allure.step('Клик в кнопку отключения рекламы'):
        adv_disable_button = profile_page.get_visible_element(GamesProfilePageLocators.ADV_DISABLE_BUTTON)
        adv_disable_button.click()
    wait_metrika_request_sent(driver, in_url='no_ads_catalog_profile_purchase_button_click')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description('Проверка события no_ads_catalog_profile_purchase_button_click')
@allure.severity(severity_level='NORMAL')
def test_metrika_catalogue_profile_disable_ad_button_not_auth(driver, config):
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    with allure.step('Клик в кнопку отключения рекламы'):
        adv_disable_button = profile_page.get_visible_element(GamesProfilePageLocators.ADV_DISABLE_BUTTON)
        adv_disable_button.click()
    wait_metrika_request_sent(driver, in_url='no_ads_catalog_profile_purchase_button_click')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.slow
@allure.description(test_metrika_purchase_open_and_opened_catalogue_in_balance_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_purchase_open_and_opened_catalogue_in_balance(driver, config):
    disable_adv_one_day_currency = 20

    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=get_expected_lang(driver)))
        catalogue_page = CataloguePage(driver)
    login_user(driver)
    currency_amount = catalogue_page.wait_currency_loading()
    with allure.step('Нажимаем на аватарку игрока в залогине'):
        profile_menu = catalogue_page.get_visible_element(PassportMenuLocators.USER_CONTROL)
        profile_menu.click()
        passport_popup = PassportPopup(driver)
    passport_popup.click_disable_adv_button(one_day=True)
    logs = get_metrika_logs(driver)
    wait_metrika_request_sent(driver, in_post_data='purchases_purchase_open', logs=logs)
    if currency_amount >= disable_adv_one_day_currency:
        with allure.step('Клик на кнопку "Пополнить баланс"'):
            balance_refill = passport_popup.get_visible_element(
                PurchaseDialogueLocators.PURCHASE_DIALOGUE_BALANCE_REFILL
            )
            balance_refill.click()
    wait_metrika_request_sent(driver, in_post_data='purchases_purchase_opened', logs=logs)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_metrika_purchase_open_and_opened_catalogue_without_balance_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_purchase_open_and_opened_catalogue_without_balance(driver, config):
    purchase_events = ['purchases_purchase_open', 'purchases_purchase_opened']
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    login_user(
        driver,
        yandex_account=YNDX_NO_YANS,
        xsolla_account=XSOLLA_NULL_BALANCE,
    )
    with allure.step('Нажимаем на аватарку игрока в залогине'):
        profile_menu = catalogue_page.get_visible_element(PassportMenuLocators.USER_CONTROL)
        profile_menu.click()
        passport_popup = PassportPopup(driver)
    passport_popup.click_disable_adv_button()
    check_multiple_logs_by_regex(driver, pattern='type={}', events_to_check=purchase_events)
