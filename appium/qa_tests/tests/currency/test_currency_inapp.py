import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
import random

from pages.currency.no_inapp_purchases_page import NoInAppPurchasesPage
from utilities.game.utils import open_game_coffee_and_prepare_user
from utilities.currency.full_buy import go_to_payment_frame_inapp
from pages.currency.payment_window_xsolla_page import PaymentWindowXsolla
from locators.purchase_dialogue_locators import InAppPurchasedDialogueLocators
from utilities.game.sdk_methods import open_window_in_app_purchase
from data.accounts.games_account_data import (
    YNDX_PURCHASES_1,
    YNDX_PURCHASES_ZERO_BALANCE,
    YNDX_PURCHASES_ZERO_BALANCE_USD,
)
from data.accounts.playhop_account_data import (
    XSOLLA_PURCHASES_1,
    XSOLLA_PURCHASES_ZERO_BALANCE,
    XSOLLA_PURCHASES_ZERO_BALANCE_USD,
)
from data.flags import SKIP_GUARD
from data.games import GAME_COFFEE_ID
from data.inapp_data import PURCHASE_DIAMOND_IN_COFFEE, NOT_ENOUGH_MESSAGE_TEXT, PURCHASE_DIAMOND_500_IN_COFFEE
from data.langs_domains import DEFAULT_LANGS, LANG_RU
from data.services_config_data import MAIN_SERVICES, ServiceNames
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from mapping.currency.currency_inapp_mapping import (
    test_buy_item_modal_mapping,
    test_item_bought_modal_mapping,
    test_check_in_app_refill_popup_sbp_mapping,
    test_expand_arrow_shows_not_enough_balance_message_mapping,
    test_invalid_card_payment_mapping,
)
from pages.game_coffee_page import GameCoffeePage
from pages.currency.payment_window_trust_page import PaymentWindowTrust
from utilities.common.skip_testing_entity import skip_test_by_env
from utilities.common.utils import check_currency_icons, get_expected_lang
from utilities.login.login_user import login_user
from utilities.catalogue.prepare_catalogue import prepare_user_for_currency


@pytest.mark.applicable_services(*MAIN_SERVICES)  # Пока не раскатим новые формы оплаты кодом
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
@allure.description(test_buy_item_modal_mapping)
def test_buy_item_modal(driver, lang, config):
    skip_test_by_env(config, ['prestable', 'games-test'], reason='Only for prod and crowd')

    with allure.step('Открываем каталог и логинимся'):
        driver.get(config.start_url(lang=lang))
        login_user(driver, lang, yandex_account=YNDX_PURCHASES_1, xsolla_account=XSOLLA_PURCHASES_1)
    with allure.step('Открываем игру Coffee'):
        driver.get(
            config.start_url(lang, game_id=GAME_COFFEE_ID, draft=True, params=SKIP_SPLASH_SCREEN_WAIT | SKIP_GUARD)
        )
        game_page = GameCoffeePage(driver)
    with allure.step('Открываем окно покупки'):
        buy_dialogue = game_page.choose_product_in_game_coffee(product=PURCHASE_DIAMOND_IN_COFFEE)
    with allure.step('Проверяем все элементы окна с покупкой блока'):
        soft = SoftAsserts()
        buy_dialogue.soft_check_in_app_purchased_dialogue_elements(soft_assert=soft, trust=True)
        soft.assert_all()
    check_currency_icons(driver)
    buy_dialogue.close()


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_item_bought_modal_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_item_bought_modal(driver, lang, config):
    skip_test_by_env(config, ['prestable', 'games-test'], reason='Only for prod and crowd')
    soft = SoftAsserts()

    with allure.step('Открываем каталог и логинимся'):
        driver.get(config.start_url(lang))
        login_user(
            driver,
            lang,
            yandex_account=YNDX_PURCHASES_1,
            xsolla_account=XSOLLA_PURCHASES_1,
        )
    with allure.step('Открываем игру Coffee'):
        driver.get(
            config.start_url(lang, game_id=GAME_COFFEE_ID, draft=True, params=SKIP_SPLASH_SCREEN_WAIT | SKIP_GUARD)
        )
        game_page = GameCoffeePage(driver)
    buy_dialogue = game_page.choose_product_in_game_coffee(product=PURCHASE_DIAMOND_IN_COFFEE)
    buy_dialogue.click_buy()
    buy_dialogue.check_successful_dialogue_is_visible()
    buy_dialogue.soft_check_in_app_successful_dialogue(soft_assert=soft, trust=True)
    soft.assert_all()
    buy_dialogue.click_back_to_game_btn()


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip trust
@allure.description(test_check_in_app_refill_popup_sbp_mapping)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('is_login', [True, False], ids=['login', 'nologin'])
def test_check_in_app_refill_popup_sbp(driver, config, is_login):
    # TODO: Убрать ограничение, когда решат включить оплату "С баланса телефона" на проде или
    # отключить на тестинге (ответственный @aefremenko95)
    skip_test_by_env(
        config,
        ['prestable', 'games-test'],
        reason='На тестинге и престабле запущен эксперимент оплаты "С баланса телефона"',
    )
    prepare_user_for_currency(driver, config, lang=LANG_RU, is_login=is_login)
    email = f'test{random.randint(0, 999)}@test.ru'
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                game_id=GAME_COFFEE_ID,
                draft=True,
                params=SKIP_GUARD,
            )
        )
        game_page = GameCoffeePage(driver)
    buy_dialogue = game_page.choose_product_in_game_coffee(product=PURCHASE_DIAMOND_IN_COFFEE)
    if not is_login:
        buy_dialogue.fill_email_field(email)
    buy_dialogue.click_buy()
    with allure.step('Ждем появление фрейма Trust'):
        trust_window = PaymentWindowTrust(driver)
    trust_window.check_sbp_option()


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_expand_arrow_shows_not_enough_balance_message_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'is_xsolla, yandex_account, xsolla_account, trust_or_xsolla',
    [
        (
            True,
            YNDX_PURCHASES_ZERO_BALANCE_USD,
            XSOLLA_PURCHASES_ZERO_BALANCE_USD,
            'xsolla',
        ),
        (
            False,
            YNDX_PURCHASES_ZERO_BALANCE,
            XSOLLA_PURCHASES_ZERO_BALANCE,
            'trust',
        ),
    ],
    ids=['xsolla', 'trust'],
)
@pytest.mark.not_for_headless
def test_expand_arrow_shows_not_enough_balance_message(
    driver, config, yandex_account, xsolla_account, is_xsolla, trust_or_xsolla, platform
):
    lang = get_expected_lang(driver)
    with allure.step('Открываем каталог и логинимся'):
        driver.get(config.start_url(lang))
        login_user(driver, lang, yandex_account=yandex_account, xsolla_account=xsolla_account)
    game_page = open_game_coffee_and_prepare_user(driver, config, lang=lang)
    buy_dialogue = open_window_in_app_purchase(game_page, purchase_item=PURCHASE_DIAMOND_500_IN_COFFEE)
    buy_dialogue.click_expand_arrow()
    current_text_message = buy_dialogue.get_present_element(
        InAppPurchasedDialogueLocators.INAPP_DIALOGUE_NOT_ENOUGH_BALANCE_TEXT
    ).text
    buy_dialogue.click_buy()
    PaymentWindowXsolla(driver) if is_xsolla else PaymentWindowTrust(driver)
    total = buy_dialogue.get_payment_frame_currency_amount(is_xsolla=is_xsolla)

    expected_text = NOT_ENOUGH_MESSAGE_TEXT[driver.games_service][lang].format(total=total)

    assert current_text_message == expected_text, (
        f'Ожидался текст "{expected_text}", который должен содержать число "{str(total)}" игровой валюты в попапе'
        f'но получили "{current_text_message}"'
    )


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_invalid_card_payment_mapping)
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_invalid_card_payment(driver, config, platform):
    email = f'test{random.randint(0, 999)}@test.ru'
    lang = get_expected_lang(driver)
    game_page = open_game_coffee_and_prepare_user(driver, config, lang)
    buy_dialogue = game_page.choose_product_in_game_coffee(product=PURCHASE_DIAMOND_IN_COFFEE)
    buy_dialogue.fill_email_field(email)
    buy_dialogue.click_buy()
    payment_system = go_to_payment_frame_inapp(driver, country_code='225')
    payment_system.open_new_card_option()
    payment_system.enter_test_credentials(use_invalid_card=True)
    payment_system.click_pay_button(refill_balance_modal=False)
    with allure.step('Проверяем отображение попапа с ошибкой покупки'):
        driver.switch_to.default_content()
        failed_window = NoInAppPurchasesPage(driver)
    failed_window.click_try_again_and_check_balance_popup()
