import random

import allure
import pytest

from data.accounts.base_accounts_data import YandexAccount, XsollaAccount
from data.accounts.playhop_account_data import (
    XSOLLA_PURCHASE_6,
    XSOLLA_PURCHASE_USD_6,
    XSOLLA_PURCHASE_USD_7,
    XSOLLA_PURCHASE_7,
)
from data.accounts.games_account_data import (
    YNDX_PURCHASES_6_FULL_BUY,
    YNDX_PURCHASES_6_USD_FULL_BUY,
    YNDX_PURCHASES_7_USD_FULL_BUY,
    YNDX_PURCHASES_7_FULL_BUY,
)
from utilities.currency.utils import change_user_balance
from pages.game_coffee_page import GameCoffeePage
from locators.game_page_locators import GamePageElements
from mapping.currency.full_buy_in_app_mapping import (
    test_pre_selected_pack_user_balance_more_than_zero_mapping,
    test_select_pack_user_balance_more_than_zero_mapping,
)
from utilities.currency.utils import get_expected_currency_sign
from data.profile import ADV_DISABLED_FOR_3_DAYS
from pages.profile_pages import ProfilePage
from utilities.currency.full_buy import set_user_homeland
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from utilities.login.login_user import login_user
from pages.game_pages import GamePage
from utilities.game.sdk_methods import open_window_in_app_purchase
from data.flags import SKIP_GUARD
from data.games import GAME_COFFEE_ID
from utilities.game.utils import open_game_coffee_and_prepare_user
from data.inapp_data import (
    PURCHASE_DIAMONDS_IN_COFFEE,
    PURCHASE_DIAMOND_500_IN_COFFEE,
    PURCHASE_DIAMOND_1000_IN_COFFEE,
    PURCHASE_DIAMOND_IN_COFFEE,
    PURCHASE_35_GOLD_IN_HEDGIES,
)
from utilities.common.skip_testing_entity import skip_test_for_crowd_or_prod_env
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import MAIN_SERVICES, ServiceNames


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'product_id, expected_coins_amount, country_code, expected_purchase_price, expected_currency_sign',
    [
        (PURCHASE_DIAMOND_IN_COFFEE, '4', '225', 5, '₽'),
        (PURCHASE_DIAMOND_1000_IN_COFFEE, '0', '225', 1000, '₽'),
        (PURCHASE_DIAMOND_IN_COFFEE, '28', '84', 1.02, '$'),
        (PURCHASE_DIAMOND_1000_IN_COFFEE, '0', '84', 35, '$'),
    ],
    ids=[
        'less_than_min_purchase_trust',
        'more_than_min_purchase_trust',
        'less_than_min_purchase_xsolla',
        'more_than_min_purchase_xsolla',
    ],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.severity(severity_level='NORMAL')
@allure.description('Покупка инап предмета, при балансе пользователя равным нулю')
def test_full_buy_item_user_balance_equals_zero_no_login(
    driver,
    lang,
    config,
    product_id,
    expected_coins_amount,
    country_code,
    platform,
    expected_purchase_price,
    expected_currency_sign,
):
    expected_result = f'"productID":"{product_id}",'
    email = f'test{random.randint(0, 999)}@test.ru'
    skip_test_for_crowd_or_prod_env(config)
    game_page = open_game_coffee_and_prepare_user(driver, config, lang, country_code=country_code)

    buy_dialogue = game_page.choose_product_in_game_coffee(product=product_id)
    buy_dialogue.fill_email_field(email)
    buy_dialogue.assert_buy_button(expected_purchase_price, expected_currency_sign, lang)
    buy_dialogue.buy_in_app_item(country_code=country_code)
    game_page.switch_to_frame(GamePageElements.GAME_FRAME)
    game_page.get_bought_item_result_in_game_coffee(
        expected_purchase_item=expected_result, expected_currency_amount=expected_coins_amount
    )


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'country_code, expected_purchase_price',
    [('225', 50), ('84', 1.75)],
    ids=['trust_custom_pack', 'xsolla_custom_pack'],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.severity(severity_level='NORMAL')
@allure.description(test_pre_selected_pack_user_balance_more_than_zero_mapping)
def test_pre_selected_pack_user_balance_more_than_zero(
    driver,
    config,
    lang,
    country_code,
    expected_purchase_price,
    platform,
):
    skip_test_for_crowd_or_prod_env(config)

    expected_result = f'"productID":"{PURCHASE_DIAMOND_500_IN_COFFEE}",'
    email = f'test{random.randint(0, 999)}@test.ru'
    expected_coins_amount, expected_currency_sign = '0', get_expected_currency_sign(country_code=country_code).get(
        'symbol'
    )

    game_page = open_game_coffee_and_prepare_user(driver, config, lang, country_code=country_code, currency_amount=450)

    buy_dialogue = game_page.choose_product_in_game_coffee(product=PURCHASE_DIAMOND_500_IN_COFFEE)
    buy_dialogue.fill_email_field(email)
    buy_dialogue.assert_buy_button(expected_purchase_price, expected_currency_sign, lang)
    buy_dialogue.buy_in_app_item(country_code=country_code)
    game_page.switch_to_frame(GamePageElements.GAME_FRAME)
    game_page.get_bought_item_result_in_game_coffee(
        expected_purchase_item=expected_result, expected_currency_amount=expected_coins_amount
    )


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'country_code, expected_purchase_price',
    [('225', 700), ('84', 24.5)],
    ids=['trust_selected_pack', 'xsolla_selected_pack'],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.severity(severity_level='NORMAL')
@allure.description(test_select_pack_user_balance_more_than_zero_mapping)
def test_select_pack_user_balance_more_than_zero(driver, config, lang, country_code, expected_purchase_price, platform):
    skip_test_for_crowd_or_prod_env(config)

    expected_result = f'"productID":"{PURCHASE_DIAMOND_1000_IN_COFFEE}",'
    email = f'test{random.randint(0, 999)}@test.ru'
    expected_coins_amount, expected_currency_sign = '200', get_expected_currency_sign(country_code=country_code).get(
        'symbol'
    )

    game_page = open_game_coffee_and_prepare_user(driver, config, lang, country_code=country_code, currency_amount=450)

    buy_dialogue = game_page.choose_product_in_game_coffee(product=PURCHASE_DIAMOND_1000_IN_COFFEE)
    buy_dialogue.choose_pack(pack_position=1)
    buy_dialogue.fill_email_field(email)
    buy_dialogue.assert_buy_button(expected_purchase_price, expected_currency_sign, lang)
    buy_dialogue.buy_in_app_item(country_code=country_code)
    game_page.switch_to_frame(GamePageElements.GAME_FRAME)
    game_page.get_bought_item_result_in_game_coffee(
        expected_purchase_item=expected_result, expected_currency_amount=expected_coins_amount
    )


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'product_id, country_code, expected_coins_amount, currency_amount',
    [
        (PURCHASE_DIAMONDS_IN_COFFEE, '225', '5', 15),
        (PURCHASE_DIAMONDS_IN_COFFEE, '84', '5', 15),
    ],
    ids=[
        'trust',
        'xsolla',
    ],
)
@allure.description('Покупка предмета, при балансе пользователя меньше, чем х2 стоимость игры')
def test_full_buy_in_app_with_balance_less_than_x2_item_price(
    driver, config, lang, product_id, country_code, expected_coins_amount, currency_amount
):
    expected_result = f'"productID":"{product_id}",'
    skip_test_for_crowd_or_prod_env(config)
    game_page = open_game_coffee_and_prepare_user(
        driver, config, lang, country_code=country_code, currency_amount=currency_amount
    )

    buy_dialogue = game_page.choose_product_in_game_coffee(product=product_id)
    buy_dialogue.click_buy()
    buy_dialogue.check_successful_dialogue_is_visible()
    buy_dialogue.close(success_modal=True)
    game_page.switch_to_frame(GamePageElements.GAME_FRAME)
    game_page.get_bought_item_result_in_game_coffee(
        expected_purchase_item=expected_result, expected_currency_amount=expected_coins_amount
    )


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Покупка секси оффера (60 янов + отключение рекламы на 3 дня)')
@pytest.mark.parametrize(
    'country_code, expected_yans_amount',
    [
        ('225', '60'),
        ('84', '60'),
    ],
    ids=[
        'trust',
        'xsolla',
    ],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
@pytest.mark.not_for_headless
@pytest.mark.slow
def test_full_buy_sexy_offer(
    driver,
    config,
    platform,
    country_code,
    expected_yans_amount,
    temporary_account,
    opened_game_skip_guard_default_lang,
    is_login,
):
    skip_test_for_crowd_or_prod_env(config)
    user_account = temporary_account
    login_user(driver, yandex_account=user_account)
    set_user_homeland(driver, config, homeland=country_code, login=user_account.login)
    game_page = GamePage(driver)
    in_app_dialogue = open_window_in_app_purchase(game_page, purchase_item=PURCHASE_35_GOLD_IN_HEDGIES)
    with allure.step('Проверяем что отображается два подарка (секси оффер)'):
        assert in_app_dialogue.get_gifts_count() == 2, 'Два подарка не отображаются!'
    in_app_dialogue.buy_in_app_item(country_code=country_code)
    with allure.step(f'Сверяем баланс после покупки (на счету ожидаемые {expected_yans_amount} янов)'):
        currency_amount = game_page.get_amount_currency_balance()
        assert (
            expected_yans_amount == currency_amount
        ), f'В шапке не достаточно баланса после покупки, ожидали - {expected_yans_amount}, получили - {currency_amount}'
    with allure.step('Проверяем что не отображается стики реклама'):
        game_page.check_no_sticky_is_displayed()
    with allure.step('Проверяем отображение таймера отключенной рекламы'):
        driver.get(config.start_url(url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
        profile_page.expand_ad_disable_block_mobile()
        assert (
            ADV_DISABLED_FOR_3_DAYS == profile_page.get_adv_already_disables_counter_text()
        ), 'Не совпал текст в окне отключения рекламы'


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'country_code, expected_purchase_price, yandex_account, xsolla_account',
    [
        ('225', 50, YNDX_PURCHASES_6_FULL_BUY, XSOLLA_PURCHASE_6),
        ('84', 1.75, YNDX_PURCHASES_6_USD_FULL_BUY, XSOLLA_PURCHASE_USD_6),
    ],
    ids=[
        'first_pack_trust',
        'first_pack_xsolla',
    ],
)
@pytest.mark.slow
@allure.severity(severity_level='NORMAL')
@allure.description('Покупка превыбранного пака в инапах, при балансе пользователя выше нуля (залогин)')
@pytest.mark.xdist_group(name='login_pre_selected_pack')
def test_purchase_preselected_pack_with_balance_and_login(
    driver,
    config,
    lang,
    country_code,
    expected_purchase_price,
    yandex_account: YandexAccount,
    xsolla_account: XsollaAccount,
):
    skip_test_for_crowd_or_prod_env(config)
    expected_result = f'"productID":"{PURCHASE_DIAMOND_500_IN_COFFEE}",'
    expected_currency_sign, expected_currency_code = get_expected_currency_sign(country_code=country_code).values()
    user_login = xsolla_account.login if driver.is_int_service else yandex_account.login
    change_user_balance(
        driver,
        config,
        yandex_login=user_login,
        xsolla_email=user_login,
        currency_amount=450,
        currency_code=expected_currency_code,
    )

    with allure.step('Открываем каталог и логинимся'):
        driver.get(config.start_url(lang))
        login_user(
            driver,
            lang,
            yandex_account=yandex_account,
            xsolla_account=xsolla_account,
        )
    with allure.step('Открываем страницу игры'):
        driver.get(
            config.start_url(game_id=GAME_COFFEE_ID, draft=True, lang=lang, params=SKIP_SPLASH_SCREEN_WAIT | SKIP_GUARD)
        )
    game_page = GameCoffeePage(driver)
    buy_dialogue = game_page.choose_product_in_game_coffee(product=PURCHASE_DIAMOND_500_IN_COFFEE)
    buy_dialogue.assert_buy_button(expected_purchase_price, expected_currency_sign, lang)
    buy_dialogue.buy_in_app_item(country_code=country_code)
    game_page.switch_to_frame(GamePageElements.GAME_FRAME)
    game_page.get_bought_item_result_in_game_coffee(
        expected_purchase_item=expected_result, expected_currency_amount='0'
    )


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'country_code, expected_purchase_price, yandex_account, xsolla_account',
    [
        ('225', 700, YNDX_PURCHASES_7_FULL_BUY, XSOLLA_PURCHASE_7),
        ('84', 24.5, YNDX_PURCHASES_7_USD_FULL_BUY, XSOLLA_PURCHASE_USD_7),
    ],
    ids=[
        'second_pack_trust',
        'second_pack_xsolla',
    ],
)
@pytest.mark.slow
@allure.severity(severity_level='NORMAL')
@allure.description('Покупка второго пака в инапах, при балансе пользователя выше нуля (залогин)')
@pytest.mark.xdist_group(name='login_select_second_pack')
def test_purchase_selected_pack_with_balance_and_login(
    driver,
    config,
    lang,
    country_code,
    expected_purchase_price,
    yandex_account: YandexAccount,
    xsolla_account: XsollaAccount,
):
    skip_test_for_crowd_or_prod_env(config)
    expected_result = f'"productID":"{PURCHASE_DIAMOND_1000_IN_COFFEE}",'
    expected_currency_sign, expected_currency_code = get_expected_currency_sign(country_code=country_code).values()
    user_login = xsolla_account.login if driver.is_int_service else yandex_account.login
    change_user_balance(
        driver,
        config,
        yandex_login=user_login,
        xsolla_email=user_login,
        currency_amount=450,
        currency_code=expected_currency_code,
    )

    with allure.step('Открываем каталог и логинимся'):
        driver.get(config.start_url(lang))
        login_user(
            driver,
            lang,
            yandex_account=yandex_account,
            xsolla_account=xsolla_account,
        )
    with allure.step('Открываем страницу игры'):
        driver.get(
            config.start_url(game_id=GAME_COFFEE_ID, draft=True, lang=lang, params=SKIP_SPLASH_SCREEN_WAIT | SKIP_GUARD)
        )
    game_page = GameCoffeePage(driver)
    buy_dialogue = game_page.choose_product_in_game_coffee(product=PURCHASE_DIAMOND_1000_IN_COFFEE)
    buy_dialogue.choose_pack(pack_position=1)
    buy_dialogue.assert_buy_button(expected_purchase_price, expected_currency_sign, lang)
    buy_dialogue.buy_in_app_item(country_code=country_code)
    game_page.switch_to_frame(GamePageElements.GAME_FRAME)
    game_page.get_bought_item_result_in_game_coffee(
        expected_purchase_item=expected_result, expected_currency_amount='200'
    )
