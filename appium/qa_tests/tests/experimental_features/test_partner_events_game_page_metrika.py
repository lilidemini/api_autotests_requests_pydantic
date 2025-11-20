import allure
import pytest

from pages.currency.balance_modal_element_game_page import BalanceModalElementGamePage
from locators.partners_events_locators import PartnerTooltipLocators
from data.flags import SKIP_GUARD
from data.games import GAME_HEDGIES_APP_ID, GAME_COFFEE_ID
from data.langs_domains import LANG_RU
from data.services_config_data import ServiceNames
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from pages.game_pages import GamePage, GameMenuPopup
from pages.game_coffee_page import GameCoffeePage
from utilities.metrika.request_and_metrika import wait_metrika_request_sent, get_log_by_regex, get_metrika_logs
from utilities.catalogue.prepare_catalogue import prepare_user_for_currency
from utilities.currency.utils import skip_disable_adv_tariffs_choice
from mapping.metrika.partner_events_game_page_metrika_mapping import (
    test_metrika_partner_banner_balance_popup_mapping,
    test_metrika_partner_banner_disable_ads_mapping,
    test_metrika_partner_banner_purchase_in_app_mapping,
    test_partner_tooltip_game_metrika_mapping,
)

metrika_event = 'onShowGamePagePayment'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # только для Яндекса
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_partner_banner_balance_popup_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_partner_banner_balance_popup(driver, config, platform):
    lang = LANG_RU
    prepare_user_for_currency(driver, config, lang, is_login=False)
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(game_id=GAME_HEDGIES_APP_ID, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
    game_page.open_refill_window()
    with allure.step(f'Проверка события {metrika_event} в консоли'):
        wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # только для Яндекса
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_partner_banner_disable_ads_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_partner_banner_disable_ads(driver, config, platform):
    lang = LANG_RU
    prepare_user_for_currency(driver, config, lang, is_login=False)
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(game_id=GAME_HEDGIES_APP_ID, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
    game_page.click_menu_button()
    menu = GameMenuPopup(driver)
    menu.click_disable_ad_button()
    skip_disable_adv_tariffs_choice(driver)
    with allure.step(f'Проверка события {metrika_event} в консоли'):
        wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # только для Яндекса
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_partner_banner_purchase_in_app_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_partner_banner_purchase_in_app(driver, config, platform):
    lang = LANG_RU
    prepare_user_for_currency(driver, config, lang, is_login=False)
    product_id = 'diamond'
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                game_id=GAME_COFFEE_ID,
                draft=True,
                params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            )
        )
        game_page = GameCoffeePage(driver)
    game_page.choose_product_in_game_coffee(product=product_id)
    with allure.step(f'Проверка события {metrika_event} в консоли'):
        wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@allure.description(test_partner_tooltip_game_metrika_mapping)
def test_partner_tooltip_game_metrika(driver, config):
    with allure.step('Переход на страницу игры'):
        driver.get(
            config.start_url(
                url=config.GAME_URL_1212,
                params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            )
        )
        game_page = GamePage(driver)
        game_page.wait_balance_loaded()  # тултип будет отображаться после загрузки баланса
    with allure.step('Проверка наличия тултипа и закрытие его кликом на крестик'):
        game_page.get_visible_element(PartnerTooltipLocators.PARTNER_TOOLTIP)
        game_page.click_through(game_page.get_present_element(PartnerTooltipLocators.CLOSE_BUTTON))
        game_page.wait_element_disappear(PartnerTooltipLocators.PARTNER_TOOLTIP)
    with allure.step('Проверка метрик show & hide'):
        logs = get_metrika_logs(driver)
        assert get_log_by_regex(
            driver, post_data_pattern='type=show/.*block=balance_tooltip', logs=logs
        ), 'Не получили метрику show для тултипа'
        assert get_log_by_regex(
            driver, post_data_pattern='type=hide/.*block=balance_tooltip', logs=logs
        ), 'Не получили метрику hide для тултипа'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@allure.description(test_partner_tooltip_game_metrika_mapping)
def test_partner_tooltip_game_click_metrika(driver, config):
    with allure.step('Переход на страницу игры'):
        driver.get(
            config.start_url(
                url=config.GAME_URL_1212,
                params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            )
        )
        game_page = GamePage(driver)
        game_page.wait_balance_loaded()  # тултип будет отображаться после загрузки баланса
    with allure.step('Проверка метрики click'):
        tooltip_element = game_page.get_visible_element(PartnerTooltipLocators.PARTNER_TOOLTIP)
        game_page.click_through(tooltip_element)
        BalanceModalElementGamePage(driver)
        assert get_log_by_regex(
            driver, post_data_pattern='type=click/.*block=balance_tooltip'
        ), 'Не получили метрику click для тултипа'
