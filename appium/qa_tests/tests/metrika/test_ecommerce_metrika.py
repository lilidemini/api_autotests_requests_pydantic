import allure
import pytest

from mapping.metrika.ecommerce_metrika_mapping import (
    test_game_refill_popup_mapping,
    test_catalogue_refill_popup_mapping,
    test_catalogue_open_game_info_mapping,
    test_catalogue_open_game_mapping,
)
from pages.currency.balance_modal_element_game_page import BalanceModalElementGamePage
from utilities.catalogue.prepare_catalogue import hide_shortcut_popup
from data.langs_domains import DEFAULT_LANGS
from utilities.metrika.request_and_metrika import get_metrika_logs, wait_metrika_request_sent
from data.services_config_data import ServiceNames
from pages.game_pages import GamePage


@pytest.mark.applicable_services(
    ServiceNames.YANDEX
)  # будет расширено после задачи https://st.yandex-team.ru/GAMES-32483, пока что автотесты стабильны только на яндексе
@pytest.mark.parametrize('is_login', [True, False], ids=['login', 'nologin'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_catalogue_open_game_mapping)
def test_catalogue_open_game(driver, platform, config, lang, is_login, open_catalogue_page):
    pattern = '"ecommerce":[{"currencyCode":"RUB","event"'
    catalogue_event, game_event = pattern.replace('event', 'click'), pattern.replace('event', 'detail')
    logs = get_metrika_logs(driver)
    open_catalogue_page.open_random_game()
    wait_metrika_request_sent(driver, in_url=catalogue_event, in_post_data=catalogue_event, logs=logs)
    open_catalogue_page.switch_to_window(1)
    GamePage(driver)
    wait_metrika_request_sent(driver, in_url=game_event, in_post_data=game_event, logs=logs)


@pytest.mark.applicable_services(
    ServiceNames.YANDEX
)  # будет расширено после задачи https://st.yandex-team.ru/GAMES-32483, пока что автотесты стабильны только на яндексе
@pytest.mark.parametrize('is_login', [True, False], ids=['login', 'nologin'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_catalogue_open_game_info_mapping)
def test_catalogue_open_game_info(driver, platform, config, lang, is_login, open_catalogue_page):
    catalogue_game_info_event = '"ecommerce":[{"currencyCode":"RUB","click"'
    open_catalogue_page.click_game_info()
    wait_metrika_request_sent(driver, in_url=catalogue_game_info_event, in_post_data=catalogue_game_info_event)


@pytest.mark.applicable_services(
    ServiceNames.YANDEX
)  # будет расширено после задачи https://st.yandex-team.ru/GAMES-32483, пока что автотесты стабильны только на яндексе
@pytest.mark.not_for_headless
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False), (False, True)], ids=['login', 'nologin'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_catalogue_refill_popup_mapping)
def test_catalogue_refill_popup(driver, platform, config, lang, is_login, use_igames_cookie, refill_popup):
    events = ['"add"', '"promoView"']
    refined_events = ['{"ecommerce":[{' + event for event in events]
    refill_popup.select_random_pack()
    refill_popup.close()
    logs = get_metrika_logs(driver)
    for event in refined_events:
        wait_metrika_request_sent(driver, in_url=event, logs=logs, in_post_data=event)


@pytest.mark.applicable_services(
    ServiceNames.YANDEX
)  # будет расширено после задачи https://st.yandex-team.ru/GAMES-32483, пока что автотесты стабильны только на яндексе
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
@allure.description(test_game_refill_popup_mapping)
def test_game_refill_popup(driver, config, lang, platform, opened_game_skip_guard):
    events = ['"currencyCode":"RUB","detail"', '"promoView"']
    if not driver.is_mobile:  # добавить событие "add" для тачей после фикса GAMES-32483
        events.append('"add"')
    hide_shortcut_popup(driver)
    game_page = GamePage(driver)
    with allure.step('Переходим в попап пополнения янов'):
        game_page.open_balance_refill()
        refill_popup = BalanceModalElementGamePage(driver)
    with allure.step('Ввод количества валюты 1234'):
        refill_popup.send_data_into_custom(value_to_send=1234)
    refill_popup.close()
    logs = get_metrika_logs(driver)
    for event in events:
        event_to_find = '{"ecommerce":[{' + event
        wait_metrika_request_sent(driver, in_url=event_to_find, logs=logs, in_post_data=event_to_find)
