import allure
import pytest

from data.accounts.games_account_data import YNDX_WITHOUT_ADS
from data.flags import SKIP_GUARD
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import ServiceNames, MAIN_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from mapping.metrika.game_purchase_mapping import (
    test_metrika_purchase_open_mapping,
    test_metrika_purchases_purchase_close_mapping,
    test_metrika_purchases_purchase_change_event_mapping,
    test_metrika_purchase_email_entered_event_mapping,
    test_metrika_successful_ingame_purchase_mapping,
    test_metrika_purchase_cancel_mapping,
)
from pages.currency.balance_modal_element_game_page import BalanceModalElementGamePage
from pages.currency.email_no_login_game_page import EmailNoLoginGamePage
from pages.game_pages import GamePage
from utilities.common.utils import get_random_string_with_letters_digits
from utilities.game.utils import skip_merge_dialogue
from utilities.login.login_user import login_user
from utilities.metrika.request_and_metrika import (
    wait_metrika_request_sent,
    get_metrika_logs,
    check_multiple_logs_by_regex,
)
from utilities.metrika.utils import get_request_and_check_site_info


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка события "dialog_type:balance"')
@allure.severity(severity_level='NORMAL')
def test_metrika_action_balance(driver, config, lang, platform, opened_game):
    state_open_event = '"purchase":{"state":"open"'
    dialog_type_event = '"dialog_type":"balance"'
    opened_game.open_refill_window()
    logs = get_metrika_logs(driver)
    wait_metrika_request_sent(driver, in_url=state_open_event, in_post_data=state_open_event, logs=logs)
    wait_metrika_request_sent(driver, in_url=dialog_type_event, in_post_data=dialog_type_event, logs=logs)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_purchase_open_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_purchase_open(driver, config, lang, platform, opened_game):
    metrika_event = '"purchase":{"state":"open"'
    purchase_events = ['purchases_purchase_open', 'purchases_purchase_opened']
    opened_game.open_refill_window()
    logs = get_metrika_logs(driver)
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event, logs=logs)
    check_multiple_logs_by_regex(driver, pattern='{}', events_to_check=purchase_events, logs=logs)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_metrika_purchases_purchase_close_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
def test_metrika_purchases_purchase_close(driver, config, opened_game_skip_guard_default_lang):
    pattern = 'purchases_purchase_close'
    opened_game_skip_guard_default_lang.click_header_balance()
    with allure.step('Инициализация попапа пополнения баланса'):
        purchase_modal = BalanceModalElementGamePage(driver)
    purchase_modal.close()
    get_request_and_check_site_info(driver, in_url=pattern)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_metrika_purchase_cancel_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_purchase_cancel(driver, config, lang, opened_game):
    metrika_event = '"purchase":{"state":"cancel"'
    opened_game.click_header_balance()
    with allure.step('Инициализация попапа пополнения баланса'):
        purchase_modal = BalanceModalElementGamePage(driver)
    purchase_modal.close()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_metrika_purchases_purchase_change_event_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
def test_metrika_purchases_purchase_change_event(driver, config, opened_game_skip_guard_default_lang):
    pattern = 'purchases_purchase_package_change'
    opened_game_skip_guard_default_lang.click_header_balance()
    with allure.step('Инициализация попапа пополнения баланса'):
        refill_popup = BalanceModalElementGamePage(driver)
    refill_popup.get_packs()
    with allure.step('Клик по первому паку'):
        pack_element = refill_popup.packs[0]
        pack_element.click()
    get_request_and_check_site_info(driver, in_url=pattern)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_metrika_purchase_email_entered_event_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_purchase_email_entered_event(driver, config, opened_game_skip_guard):
    metrika_event = 'purchase_email_entered'
    opened_game_skip_guard.click_header_balance()
    with allure.step('Инициализация попапа пополнения баланса'):
        refill_popup = BalanceModalElementGamePage(driver)
    with allure.step('Проверка, что в модальном окне отобразилось поле для ввода эл. почты'):
        BalanceModalElementGamePage(driver)
        refill_popup.email_element = EmailNoLoginGamePage(driver)
    with allure.step('Ввод адреса эл.почты'):
        valid_email = f'auto{get_random_string_with_letters_digits(length=13)}@ya.ru'
        refill_popup.email_element.get_email_input_element().send_keys(valid_email)
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # special account only for yandex
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.slow
@allure.description(test_metrika_successful_ingame_purchase_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_successful_ingame_purchase(driver, config, lang):
    balance_events = ['purchases_purchase_close', 'purchases_purchase_open', 'success_purchase_transaction']
    with allure.step('Открытие каталога'):
        driver.get(config.start_url(lang))
    login_user(driver, lang=lang, yandex_account=YNDX_WITHOUT_ADS)
    with allure.step('Открываем страницу игры 1212'):
        driver.get(
            config.start_url(
                lang, url=config.GAME_URL_1212, metrika_debug=True, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT
            )
        )
    with allure.step('Инициализация страницы игры'):
        game_page = GamePage(driver)
    skip_merge_dialogue(driver)
    game_page.losing_and_buying_1212()
    check_multiple_logs_by_regex(driver, pattern='type={}', events_to_check=balance_events)
