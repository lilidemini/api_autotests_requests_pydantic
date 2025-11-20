import random
import time

import allure
import pytest

from data.langs_domains import INT_LANGS
from data.locations import GERMANY_FAKEGEO
from data.services_config_data import DEFAULT_SERVICE_LIST, NON_GEO_RESTRICTED_SERVICES
from locators.external_elements_locators import ExternalElementsLocators
from mapping.international.proxy_catalogue_xsolla_mapping import (
    test_catalogue_payment_methods_login_xsolla_mapping,
    test_eu_only_catalogue_payment_methods_nologin_xsolla_mapping,
    test_balance_refill_modal_packs_costs_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.currency.payment_window_xsolla_page import PaymentWindowXsolla
from utilities.common.utils import get_random_string_with_letters_digits
from utilities.currency.full_buy import enter_email_for_nologin
from utilities.currency.utils import check_prices_are_equal, check_currencies_are_equal

MIN_AMOUNT_VALUE, MAX_AMOUNT_VALUE = 5, 100000


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', INT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False)], ids=['login'])
@allure.description(test_catalogue_payment_methods_login_xsolla_mapping)
@allure.severity(severity_level='NORMAL')
def test_catalogue_payment_methods_login_xsolla(driver, config, lang, is_login, use_igames_cookie, refill_popup):
    custom_amount = random.randint(MIN_AMOUNT_VALUE, MAX_AMOUNT_VALUE)
    with allure.step('Проверка, что поле Email не отображается'):
        refill_popup.element_invisible(ExternalElementsLocators.BALANCE_REFILL_EMAIL_INPUT)
    with allure.step('Вводим случайное число в допустимом пределе и кликаем на стрелочку ->'):
        refill_popup.send_data_into_custom(custom_amount)
        refill_popup.element_clickable(ExternalElementsLocators.BALANCE_REFILL_ACTIVE_ARROW).click()
    price_value_header, price_currency_header = refill_popup.get_price_components_from_header(lang, custom_amount)
    with allure.step('Инициализация Xsolla'):
        xsolla_window = PaymentWindowXsolla(driver)
        xsolla_window.switch_to_payment_methods_widget()
        price_value_xsolla, price_currency_xsolla = xsolla_window.get_total(lang)
    check_prices_are_equal(price_value_header, price_value_xsolla, custom_amount)


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_eu_only_catalogue_payment_methods_nologin_xsolla_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_eu_only_catalogue_payment_methods_nologin_xsolla(driver, config, platform):
    euro_sign = '€'
    lang = driver.service_config.default_int_lang
    currency = 'EUR'

    with allure.step('Открытие каталога с европейским фейкгео'):
        driver.get(config.start_url(lang=lang, params={'fakegeo': GERMANY_FAKEGEO}))
    currency_popup = CataloguePage(driver).open_balance_popup()
    refill_popup = currency_popup.open_modal_balance(is_login=False)
    with allure.step('Получаем активный пакет'):
        active_pack = refill_popup.get_active_pack()
    price_value_pack, price_currency_pack = active_pack.get_pack_price(lang)
    price_value_header, price_currency_header = refill_popup.get_price_components_from_header(
        lang=lang, price_value=price_value_pack, currency=currency
    )
    enter_email_for_nologin(driver, email=f'autoproxy{get_random_string_with_letters_digits(length=10)}@yandex.com')
    with allure.step('Инициализация Xsolla'):
        xsolla_window = PaymentWindowXsolla(driver)
        xsolla_window.switch_to_payment_methods_widget()
    price_value_xsolla, price_currency_xsolla = xsolla_window.get_total(lang)
    check_prices_are_equal(price_value_header, price_value_xsolla, price_value_pack)
    check_currencies_are_equal(price_currency_header, price_currency_xsolla, price_currency_pack, euro_sign)
    xsolla_window.check_payment_methods_more()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.parametrize('lang', INT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка методов оплаты ксоллы в игре')
@allure.severity(severity_level='NORMAL')
def test_game_payment_methods_login_xsolla(driver, config, platform, lang, game_by_authorized_user):
    game_refill_popup = game_by_authorized_user.open_refill_window()
    pack_price = game_refill_popup.get_active_pack_price()
    header_price = game_refill_popup.get_title_price_text()

    if driver.is_mobile:
        game_refill_popup.click_next_button()
    game_refill_popup.xsolla = PaymentWindowXsolla(driver)
    game_refill_popup.xsolla.switch_to_payment_methods_widget()
    game_refill_popup.xsolla.check_default_payment_method_is_card()
    game_refill_popup.xsolla.check_payment_methods_list()
    game_refill_popup.xsolla.check_payment_methods_more()
    game_refill_popup.check_prices(pack_price=pack_price, header_price=header_price)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', INT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False), (False, False)], ids=['login', 'nologin'])
@allure.description(test_balance_refill_modal_packs_costs_mapping)
def test_balance_refill_modal_packs_costs(driver, config, lang, is_login, use_igames_cookie, refill_popup):
    refill_popup.get_packs()
    with allure.step('Проверка пакетов внутри модалки пополнения баланса'):
        for pack in refill_popup.packs:
            with allure.step(f'Рассматриваем пакет {pack.provide.text}'):
                assert (
                    pack.driver.get_attribute('class') == ExternalElementsLocators.BALANCE_REFILL_PACK[1]
                ), f'Пакет не содержит класс {ExternalElementsLocators.BALANCE_REFILL_PACK[1]}'
                pack.click()
                assert 'balance-refill__pack_active' in pack.driver.get_attribute(
                    'class'
                ), 'Пакет неактивен после нажатия по нему'
                popup_title = refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_TITLE)
                assert (
                    pack.provide.text in popup_title.text
                ), f'В заголовке отсутствует стоимость пакета, текст заголовка {popup_title.text}'
                assert (
                    pack.recieve.text in popup_title.text
                ), f'В заголовке отсутствует количество янов, текст заголовка {popup_title.text}'
                time.sleep(1.5)  # для дополнительной паузы между кликами по пакетам
