import random
import re
import time

import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.langs_domains import DEFAULT_LANGS
from data.langs_domains import DEFAULT_LANGS_WITH_RTL, INT_LANGS
from data.page_elements import YOUR_BALANCE_TEXT
from data.purchase_dialog_modal import TOOLTIP_TEXT
from data.services_config_data import DEFAULT_SERVICE_LIST, MAIN_SERVICES, ServiceNames
from locators.game_page_locators import GamePagePurchaseModalLocators
from mapping.currency.currency_game_page_mapping import (
    test_currency_element_game_page_login_mapping,
    test_balance_popup_game_page_authorized_mapping,
    test_balance_refill_modal_login_packs_costs_game_page_mapping,
    test_balance_refill_modal_game_page_custom_amount_lower_than_minimal_amount_mapping,
    test_balance_refill_modal_game_page_custom_amount_minimal_amount_mapping,
    test_balance_refill_modal_game_page_custom_amount_more_than_max_amount_mapping,
    test_currency_balance_in_refill_popup_mapping,
    test_payment_methods_login_xsolla_mapping,
)
from pages.currency.balance_modal_element_game_page import BalanceModalElementGamePage
from pages.currency.balance_modal_tooltip_element_game_page import BalanceModalTooltipElementGamePage
from pages.currency.email_no_login_game_page import EmailNoLoginGamePage
from pages.currency.payment_window_xsolla_page import PaymentWindowXsolla
from utilities.common.string_methods import normalize_string
from utilities.common.utils import check_currency_icons, clear_input, get_expected_lang
from utilities.currency.utils import skip_disable_adv_tariffs_choice, prepare_refill_header_text
from utilities.login.login_user import login_user

MIN_AMOUNT_VALUE, MAX_AMOUNT_VALUE = 5, 100000


@pytest.mark.sanity
@pytest.mark.not_for_headless
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@allure.description('Проверка баланса в шапке игры')
def test_currency_element_game_page(driver, config, lang, opened_game_with_guard):
    opened_game_with_guard.wait_balance_loaded()
    portal_currency_amount = opened_game_with_guard.get_balance_value()
    assert portal_currency_amount == 0, f'Не получили ожидаемое значение баланса 0 в шапке: "{portal_currency_amount}"'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@allure.description(test_currency_element_game_page_login_mapping)
def test_currency_element_game_page_login(driver, config, lang, opened_game_with_guard):
    login_user(driver)
    opened_game_with_guard.wait_balance_loaded()
    portal_currency_amount = opened_game_with_guard.get_balance_value()
    opened_game_with_guard.check_portal_currency_amount_not_zero(portal_currency_amount)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@allure.description('Проверка элементов электронной почты')
def test_balance_popup_game_page_unauthorized(driver, lang, config, opened_game_skip_guard):
    opened_game_skip_guard.open_balance_popup()
    with allure.step('Проверка элементов ввода электронной почты'):
        EmailNoLoginGamePage(driver)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@allure.description(test_balance_popup_game_page_authorized_mapping)
def test_balance_popup_game_page_authorized(driver, lang, config, game_by_authorized_user):
    soft_assert = SoftAsserts()
    refill_popup = game_by_authorized_user.open_balance_popup()
    refill_popup.soft_check_no_auth_options_present(soft_assert)
    soft_assert.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.slow
@allure.description(test_balance_refill_modal_login_packs_costs_game_page_mapping)
def test_balance_refill_modal_login_packs_costs_game_page(driver, lang, config, game_by_authorized_user):
    refill_popup = game_by_authorized_user.open_balance_popup()
    refill_popup.check_packs_texts()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description('Проверка паков для неавторизованных пользователей')
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
def test_balance_refill_modal_nologin_packs_costs_game_page(
    driver, config, is_login, opened_game_skip_guard_default_lang
):
    refill_popup = opened_game_skip_guard_default_lang.open_balance_popup()
    refill_popup.check_packs_texts()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_balance_refill_modal_game_page_custom_amount_no_amount(driver, lang, config, game_by_authorized_user):
    refill_popup = game_by_authorized_user.open_balance_popup()
    refill_popup.send_input_to_custom_field(11111111)
    clear_input(refill_popup.get_custom_input_element(), default_pause=1)
    refill_popup.click_title()
    refill_popup.element_invisible(
        GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_CUSTOM_ARROW_ACTIVE
    )
    assert '...' in refill_popup.get_title_text(), f'В фактическом заголовке {refill_popup.get_title_text()} нет "..."'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@allure.description(test_balance_refill_modal_game_page_custom_amount_lower_than_minimal_amount_mapping)
def test_balance_refill_modal_game_page_custom_amount_lower_than_minimal_amount(
    driver, lang, config, game_by_authorized_user
):
    refill_popup = game_by_authorized_user.open_balance_popup()
    refill_popup.send_input_to_custom_field(1)
    with allure.step('Очистка поля ввода валюты'):
        clear_input(refill_popup.get_custom_input_element(), default_pause=1)
        refill_popup.click_title()
    with allure.step('Проверка, что стрелочка -> не отображается после очистки поля ввода валюты'):
        game_by_authorized_user.element_invisible(
            GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_CUSTOM_ARROW
        )
    with allure.step(f'Проверка заголовка {refill_popup.get_title_text()}'):
        assert (
            '...' in refill_popup.get_title_text()
        ), f'В фактическом заголовке {refill_popup.get_title_text()} нет "..."'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_balance_refill_modal_game_page_custom_amount_minimal_amount_mapping)
def test_balance_refill_modal_game_page_custom_amount_minimal_amount(driver, lang, config, game_by_authorized_user):
    min_amount = str(MIN_AMOUNT_VALUE)
    expected_text = prepare_refill_header_text(driver, lang, min_amount)
    with allure.step('Клик на кнопку с портальной валютой'):
        refill_popup = game_by_authorized_user.open_balance_popup()
    with allure.step(f'Ввод минимального количества валюты {min_amount}'):
        refill_popup.send_input_to_custom_field(min_amount)
        refill_popup = BalanceModalElementGamePage(driver)
    with allure.step(f'Проверка, что в поле ввелось минимальное число {min_amount}'):
        actual_min_amount = refill_popup.get_custom_input_element().get_attribute('value')
        assert actual_min_amount == str(
            min_amount
        ), f'Фактический {actual_min_amount} не совпал с ожидаемым {min_amount}'
    with allure.step(f'Проверка, что в платежном фрейме есть минимальное число {min_amount}'):
        header_text = normalize_string(refill_popup.get_title_text())
        assert header_text == expected_text, f'Ожидаемый заголовок {expected_text}, полученный заголовок {header_text}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_balance_refill_modal_game_page_custom_amount_more_than_max_amount_mapping)
def test_balance_refill_modal_game_page_custom_amount_more_than_max_amount(
    driver, lang, config, game_by_authorized_user
):
    max_amount = str(MAX_AMOUNT_VALUE)
    expected_text = prepare_refill_header_text(driver, lang, max_amount)
    refill_popup = game_by_authorized_user.open_balance_popup()
    refill_popup.send_input_to_custom_field(111111)
    assert refill_popup.get_custom_input_element().get_attribute('value') == max_amount, (
        f'Поле "Другое количество" не содержит ожидаемого значения "{max_amount}": '
        f'получили "{refill_popup.get_custom_input_element().get_attribute("value")}"'
    )
    header_text = normalize_string(refill_popup.get_title_text())
    assert header_text == expected_text, f'Ожидаемый заголовок {expected_text}, полученный заголовок {header_text}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
def test_balance_refill_modal_game_page_custom_amount_zero_amount(driver, lang, config, game_by_authorized_user):
    refill_popup = game_by_authorized_user.open_balance_popup()
    refill_popup.send_input_to_custom_field(0)
    assert '...' in refill_popup.get_title_text(), f'В фактическом заголовке {refill_popup.get_title_text()} нет "..."'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
def test_balance_refill_modal_game_page_custom_amount_usual_amount(driver, lang, config, game_by_authorized_user):
    refill_popup = game_by_authorized_user.open_balance_popup()
    custom_amount = random.randint(refill_popup.get_custom_input_min_amount(), 15000)
    refill_popup.send_input_to_custom_field(custom_amount)
    refill_popup.get_visible_element(
        GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_CUSTOM_ARROW
    ).click()
    refill_popup = BalanceModalElementGamePage(driver)
    assert str(custom_amount) in refill_popup.get_title_text().replace(' ', '').replace('\xa0', ''), (
        f'Заголовок попапа не содержит ожидаемого значения "{str(custom_amount)}": '
        f'получили "{refill_popup.get_title_text()}"'
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_balance_refill_modal_game_page_tooltips(driver, lang, config, game_by_authorized_user):
    time_to_wait = 2
    expected_tooltip_text = TOOLTIP_TEXT[driver.games_service][lang]
    popup_locator = GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL
    with allure.step('Авторизация, открытие страницы игры и открытие попапа пополнения баланса'):
        refill_popup = game_by_authorized_user.open_balance_popup()
        game_by_authorized_user.scroll_up_in_scrollable_popup(popup_locator=popup_locator)
    with allure.step('Получаем тултип из пака'):
        tooltip_packs = BalanceModalTooltipElementGamePage(driver).text
        time.sleep(time_to_wait)  # ожидание необходимо для того, чтобы появился тултип профита при следующем открытии
        # модалки
    with allure.step('Получаем тултип из стрелочки инпута'):
        refill_popup.send_data_into_custom(value_to_send=1)
        tooltip_arrow = BalanceModalTooltipElementGamePage(driver).text
    refill_popup.close()
    with allure.step('Открываем окно пополнения баланса и получаем тултип профита'):
        game_by_authorized_user.open_balance_popup()
        game_by_authorized_user.scroll_up_in_scrollable_popup(popup_locator=popup_locator)
        tooltip_profit = BalanceModalTooltipElementGamePage(driver).text
    tooltip_texts = [tooltip_packs, tooltip_arrow, tooltip_profit]
    assert tooltip_texts == expected_tooltip_text, f'Получили тултипы {tooltip_texts}, ожидали {expected_tooltip_text}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.description('Проверка иконок в платежном окне по кнопке валюты из игры')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('is_login', [True], ids=['login'])
def test_game_play_purchase_dialog_currency_background_image_url(
    driver, config, is_login, opened_game_skip_guard_default_lang
):
    opened_game_skip_guard_default_lang.wait_balance_loaded()
    check_currency_icons(driver)
    opened_game_skip_guard_default_lang.open_balance_popup()
    check_currency_icons(driver)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@allure.description('Проверка иконок в окне отключения рекламы по кнопке из меню игры')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('is_login', [True], ids=['login'])
def test_menu_game_open_disable_ads_currency_background_image_url(
    driver, config, is_login, opened_game_skip_guard_default_lang
):
    opened_game_skip_guard_default_lang.wait_balance_loaded()
    opened_game_skip_guard_default_lang.click_disable_adv()
    skip_disable_adv_tariffs_choice(driver)
    check_currency_icons(driver)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', INT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_payment_methods_login_xsolla_mapping)
@allure.severity(severity_level='NORMAL')
def test_payment_methods_login_xsolla(driver, config, platform, lang, game_by_authorized_user):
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
@pytest.mark.slow
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('is_login', [True], ids=['login'])
@allure.description(test_currency_balance_in_refill_popup_mapping)
def test_currency_balance_in_refill_popup(driver, platform, config, is_login, opened_game_skip_guard_default_lang):
    lang = get_expected_lang(driver)

    opened_game_skip_guard_default_lang.open_refill_window()
    refill_popup = BalanceModalElementGamePage(driver)
    with allure.step('Проверка видимости элемента "Ваш баланс Х"'):
        your_balance = refill_popup.get_visible_element(GamePagePurchaseModalLocators.BALANCE_REFILL_CURRENT).text
    with allure.step('Проверка текста элемента "Ваш баланс"'):
        your_balance_text = re.sub(r'\d+', '', your_balance).strip()  # Сначала убираем цифры в строке, потом пробелы
        assert (
            your_balance_text == YOUR_BALANCE_TEXT[lang]
        ), f'Текст элемента не совпадает. Ожидаемый текст {YOUR_BALANCE_TEXT[lang]}, фактический текст {your_balance_text}'
    with allure.step('Проверка видимости счетчика портальной валюты'):
        portal_currency_amount = opened_game_skip_guard_default_lang.get_visible_element(
            GamePagePurchaseModalLocators.BALANCE_REFILL_CURRENCY_VALUE
        ).text
    opened_game_skip_guard_default_lang.check_portal_currency_amount_not_zero(portal_currency_amount)
