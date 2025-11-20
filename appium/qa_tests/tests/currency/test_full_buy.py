import random

import allure
import pytest

from utilities.experimental_features.partner_events_utils import disable_partner_tooltip
from data.flags import SKIP_GUARD
from data.inapp_data import PURCHASE_DIAMONDS_IN_COFFEE
from data.langs_domains import LANG_RU, LANG_EN
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from pages.game_coffee_page import GameCoffeePage
from data.games import GAME_COFFEE_ID
from utilities.currency.utils import change_user_balance
from pages.catalogue.catalogue_pages import CataloguePage
from data.accounts.playhop_account_data import XSOLLA_FULL_BUY_PURCHASES
from pages.currency.balance_modal_element_game_page import BalanceModalElementGamePage
from utilities.common.skip_testing_entity import skip_test_for_crowd_or_prod_env
from utilities.metrika.request_and_metrika import wait_metrika_request_sent
from data.services_config_data import MAIN_SERVICES
from data.accounts.games_account_data import YNDX_FULL_BUY_PURCHASES
from locators.external_elements_locators import ExternalElementsLocators
from locators.purchase_dialogue_locators import ItemPurchasedLocators
from utilities.common.utils import get_expected_lang
from utilities.login.login_user import login_user
from utilities.api_helpers.admin_autotests_handlers import AdminAutotestsAPIHelper
from utilities.currency.full_buy import (
    select_purchase_and_buy,
    assert_dialogue_successful_purchase,
    assert_recovery_code,
    open_game_set_user_homeland,
    screenshot_check_for_success_buy_dialogue,
    set_user_homeland,
)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Игра: отображение разной валюты в окне пополнения (под установленный homeland)')
@pytest.mark.not_for_headless
@pytest.mark.parametrize(
    'country_code, currency', (('983', '₺'), ('123', '€'), ('84', '$'), ('225', '₽')), ids=('TRY', 'EUR', 'USD', 'RUB')
)
def test_homeland_currency_in_refill_window_game_page(driver, config, country_code, currency):
    skip_test_for_crowd_or_prod_env(config)
    lang = get_expected_lang(driver)
    game_page = open_game_set_user_homeland(driver, config, country_code, currency, custom_tld=lang)
    with allure.step('Проверка отображения формы покупок согласно валюте'):
        game_page.open_balance_refill()
        refill_popup = BalanceModalElementGamePage(driver)
    with allure.step('Проверка валюты для кода Homeland'):
        assert currency in refill_popup.get_title_text(), (
            f'Для кода Homeland {country_code} ожидали валюту {currency} '
            f'в заголовке попапа, но получили: "{refill_popup.get_title_text()}"'
        )
    refill_popup.get_packs()
    with allure.step('Проверка валюты в пакетах'):
        currency_packs = [x.provide.text for x in refill_popup.packs]
        assert currency_packs, 'Не нашли пакеты с портальной валютой в попапе, проверьте тесты'
        assert all(
            currency in pack for pack in currency_packs
        ), f'Не все паки портальной валюты содержат ожидаемую валюту "{currency}"'


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Каталог: покупка разной валюты из окна пополнения баланса')
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'country_code, currency',
    [('225', '₽'), ('84', '＄'), ('123', '€')],
    ids=['RUB_Xsolla/Trust_RU', 'USD_Xsolla_RU/PLAYHOP_COM', 'EUR_Xsolla_COM'],
)
@pytest.mark.parametrize('purchase', ['pack', 'custom'])
def test_buy_portal_currency_nologin(driver, country_code, currency, purchase, config, platform):
    if 'prestable' not in config.MAIN_URL and '-test' not in config.MAIN_URL:
        pytest.skip('Only for testing/prestable')
    # Для плейхопа нужен только com, остальная логика осталась без изменений
    custom_tld = (
        driver.service_config.main_international_tld if country_code == '123' or driver.is_int_service else 'ru'
    )
    lang = LANG_RU if country_code != '123' else LANG_EN
    event = '{"ecommerce":[{"promoClick"'
    open_game_set_user_homeland(driver, config, country_code, currency, custom_tld)
    with allure.step('Переходим в попап пополнения янов'):
        driver.get(config.start_url(custom_tld))
        catalogue_page = CataloguePage(driver)
        disable_partner_tooltip(driver, lang)
        yans_popup = catalogue_page.open_balance_popup()
        refill_popup = yans_popup.open_modal_balance(is_login=False)
    will_get_yans = select_purchase_and_buy(driver, purchase, refill_popup, country_code)
    assert_dialogue_successful_purchase(driver, will_get_yans)
    assert_recovery_code(driver)
    screenshot_check_for_success_buy_dialogue(refill_popup, custom_tld, platform, is_login=False)
    with allure.step('Закрытие диалогового окна'):
        refill_popup.get_visible_element(ItemPurchasedLocators.BALANCE_REFILLED_CLOSE_BUTTON).click()
    with allure.step('Проверка отображения корректного текущего баланса в шапке'):
        catalogue_page.element_invisible(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_SPINNER, timeout=15)
        yans_amount = catalogue_page.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_AMOUNT)
        assert will_get_yans == yans_amount.text, (
            f'Не получили ожидаемое купленное количество янов {will_get_yans} в шапке каталога: '
            f'получили "{yans_amount.text}"'
        )
    with allure.step('Проверка отображения корректного текущего баланса в попапе пополнения янов'):
        catalogue_page.scroll_to_web_element(
            catalogue_page.get_present_element(ExternalElementsLocators.PORTAL_CURRENCY), align_to_top=True
        )
        balance_popup = catalogue_page.open_balance_popup()
        yans_popup_amount_text = balance_popup.get_amount_yans_text()
        assert will_get_yans in yans_popup_amount_text, (
            f'Не получили ожидаемое количество янов {will_get_yans} в попапе пополнения янов: '
            f'получили "{yans_popup_amount_text}"'
        )
    with allure.step('Проверка отображения корректного текущего баланса в модалке пополнения янов'):
        refill_popup = balance_popup.open_modal_balance(is_login=False)
        assert will_get_yans in refill_popup.get_balance_text(), (
            f'Не получили ожидаемое количество янов {will_get_yans} балансе модалки пополнения янов: '
            f'получили "{refill_popup.get_balance_text()}"'
        )
    # Только для Яндекса. Возможно полечится тут - GAMES-32483
    if not driver.is_int_service:
        wait_metrika_request_sent(driver, in_url=event, in_post_data=event)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Игра: покупка валюты из окна пополнения баланса')
@pytest.mark.not_for_headless
@pytest.mark.parametrize(
    'country_code, currency',
    [('225', '₽'), ('84', '＄'), ('123', '€')],
    ids=['RUB_Xsolla/Trust_RU', 'USD_Xsolla_RU/PLAYHOP_COM', 'EUR_Xsolla_COM'],
)
@pytest.mark.parametrize('purchase', ('pack', 'custom'))
def test_buy_portal_currency_nologin_game_page(driver, purchase, config, country_code, currency):
    skip_test_for_crowd_or_prod_env(config)
    # Для плейхопа нужен только com, остальная логика осталась без изменений
    custom_tld = (
        driver.service_config.main_international_tld if country_code == '123' or driver.is_int_service else 'ru'
    )
    event = '{"ecommerce":[{"promoClick"'
    game_page = open_game_set_user_homeland(
        driver, config, homeland=country_code, currency=currency, custom_tld=custom_tld
    )
    with allure.step('Переходим в попап пополнения янов'):
        game_page.open_balance_refill()
        refill_popup = BalanceModalElementGamePage(driver)
    will_get_yans = select_purchase_and_buy(driver, purchase, refill_popup, country_code)
    assert_dialogue_successful_purchase(driver, will_get_yans)
    assert_recovery_code(driver)
    # Только для Яндекса. Возможно полечится тут - GAMES-32483
    if not driver.is_int_service:
        wait_metrika_request_sent(driver, in_url=event, in_post_data=event)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Пополнение ＄ валюты в RU каталоге, внутриигровая покупка и проверка уменьшения валюты')
@pytest.mark.not_for_headless
def test_buy_ingame_nologin_game_page(driver, config):
    skip_test_for_crowd_or_prod_env(config)
    homeland, event, currency_amount = '84', '{"ecommerce":[{"currencyCode":"RUB","purchase"', random.randint(50, 100)

    with allure.step('Переходим на страницу игры'):
        driver.get(config.start_url(game_id=GAME_COFFEE_ID, draft=True, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GameCoffeePage(driver)
    set_user_homeland(driver, config, homeland)
    change_user_balance(driver, config, is_login=False, currency_amount=currency_amount, currency_code='USD')
    buy_dialogue = game_page.choose_product_in_game_coffee(product=PURCHASE_DIAMONDS_IN_COFFEE)
    price_of_item = buy_dialogue.get_price_value()
    buy_dialogue.click_buy()
    buy_dialogue.click_back_to_game_btn()
    with allure.step('Проверка, что количество валюты стало меньше после покупки'):
        game_page.element_invisible(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_SPINNER, timeout=15)
        yans_amount = game_page.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_AMOUNT)
        actual_yans = int(yans_amount.text)
        expected_yans = currency_amount - int(price_of_item)
        assert (
            actual_yans == expected_yans
        ), f'Фактическое значение {actual_yans} отличается от ожидаемого {expected_yans}'
    wait_metrika_request_sent(driver, in_url=event, in_post_data=event)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Каталог: покупка ₽ валюты из RU окна пополнения баланса залогином')
@pytest.mark.xdist_group(name='buy_yans')
@pytest.mark.slow
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('purchase', ['pack', 'custom'])
def test_buy_yans_login_catalogue_page(driver, config, platform, purchase):
    skip_test_for_crowd_or_prod_env(config)
    account = XSOLLA_FULL_BUY_PURCHASES if driver.is_int_service else YNDX_FULL_BUY_PURCHASES

    custom_tld = driver.service_config.main_international_tld if driver.is_int_service else 'ru'
    country_code = '225'
    helper = AdminAutotestsAPIHelper(config)
    xsolla_id = account.login if driver.is_int_service else None
    helper.patch_yans_amount(0, login=account.login, pure_bonus_balance=0, xsolla_id=xsolla_id)

    with allure.step('Переходим в каталог'):
        driver.get(config.start_url())
    login_user(
        driver,
        yandex_account=YNDX_FULL_BUY_PURCHASES,
        xsolla_account=XSOLLA_FULL_BUY_PURCHASES,
    )
    disable_partner_tooltip(driver, lang=LANG_RU)
    refill_popup = CataloguePage(driver).open_balance_popup().open_modal_balance(is_login=True)
    will_get_yans = select_purchase_and_buy(driver, purchase, refill_popup, country_code, is_login=True)
    assert_dialogue_successful_purchase(driver, will_get_yans)
    screenshot_check_for_success_buy_dialogue(refill_popup, custom_tld, platform, is_login=True)
