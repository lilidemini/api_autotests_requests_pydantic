import allure
import pytest

from data.langs_domains import LANG_RU
from data.services_config_data import MAIN_SERVICES, ServiceNames
from locators.passport_locators import PassportMenuLocators
from mapping.promocodes.promocodes_mapping import (
    test_metrika_promocodes_modal_open_sidebar_mapping,
    test_metrika_promocodes_modal_open_game_menu_mapping,
    test_metrika_promocodes_modal_open_query_param_mapping,
    test_metrika_promocodes_modal_open_user_popup_mapping,
    test_metrika_promocodes_modal_background_close_mapping,
    test_metrika_promocodes_modal_button_close_mapping,
    test_metrika_promocodes_modal_success_validation_mapping,
    test_metrika_promocodes_modal_unsuccess_validation_mapping,
    test_metrika_promocodes_modal_active_state_cancel_mapping,
    test_metrika_promocodes_modal_active_state_activate_mapping,
    test_metrika_promocodes_modal_success_state_show_mapping,
    test_metrika_promocodes_modal_success_state_game_click_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.promocodes_page import Promocodes
from utilities.login.login_user import login_user
from utilities.metrika.request_and_metrika import wait_metrika_request_sent


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@allure.description(test_metrika_promocodes_modal_open_sidebar_mapping)
@pytest.mark.parametrize('lang', [LANG_RU])
def test_metrika_promocodes_modal_open_sidebar(driver, config, lang):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    catalogue_page.open_sidebar_if_needed()
    catalogue_page.click_promocodes_button_in_catalogue_sidebar()
    wait_metrika_request_sent(driver, in_post_data='type=promocodes_modal_open/trigger=leftMenu')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@allure.description(test_metrika_promocodes_modal_open_game_menu_mapping)
@pytest.mark.parametrize('lang', [LANG_RU])
def test_metrika_promocodes_modal_open_game_menu(driver, config, lang, opened_game_skip_guard):
    opened_game_skip_guard.click_menu_button()
    opened_game_skip_guard.click_promocodes_button_in_game_page_menu()
    wait_metrika_request_sent(driver, in_post_data='type=promocodes_modal_open/trigger=gameMenu')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@allure.description(test_metrika_promocodes_modal_open_query_param_mapping)
@pytest.mark.parametrize('lang', [LANG_RU])
def test_metrika_promocodes_modal_open_query_param(driver, config, lang):
    with allure.step('Открытие страницы каталога с модальным окном промокодов'):
        driver.get(config.start_url(lang=lang, params={'promocode': 123}))
    wait_metrika_request_sent(driver, in_post_data='type=promocodes_modal_open/trigger=queryParam')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@allure.description(test_metrika_promocodes_modal_open_user_popup_mapping)
@pytest.mark.parametrize('lang', [LANG_RU])
def test_metrika_promocodes_modal_open_user_popup(driver, config, lang):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    login_user(driver)
    catalogue_page.get_visible_element(PassportMenuLocators.USER_CONTROL).click()
    catalogue_page.click_promocodes_button_in_catalogue_balance_badge()
    wait_metrika_request_sent(driver, in_post_data='type=promocodes_modal_open/trigger=userPopup')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@allure.description(test_metrika_promocodes_modal_background_close_mapping)
@pytest.mark.parametrize('lang', [LANG_RU])
def test_metrika_promocodes_modal_background_close(driver, config, lang):
    with allure.step('Открытие страницы каталога с модальным окном промокодов'):
        driver.get(config.start_url(lang=lang, params={'promocode': 123}))
        promocodes_modal = Promocodes(driver)
    promocodes_modal.click_promocodes_modal_background_close_button()
    wait_metrika_request_sent(driver, in_post_data='type=promocodes_modal_close/trigger=modalBackgroundClick')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@allure.description(test_metrika_promocodes_modal_button_close_mapping)
@pytest.mark.parametrize('lang', [LANG_RU])
def test_metrika_promocodes_modal_button_close(driver, config, lang):
    with allure.step('Открытие страницы каталога с модальным окном промокодов'):
        driver.get(config.start_url(lang=lang, params={'promocode': 123}))
        promocodes_modal = Promocodes(driver)
    promocodes_modal.click_promocodes_modal_close_button()
    wait_metrika_request_sent(driver, in_post_data='type=promocodes_modal_close/trigger=modalButtonClose')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_promocodes_modal_success_validation_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_promocodes_modal_success_validation(driver, config, open_activation_valid_promocode_modal):
    wait_metrika_request_sent(driver, in_post_data='type=promocodes_modal_success_validation')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_promocodes_modal_unsuccess_validation_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_promocodes_modal_unsuccess_validation(driver, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    catalogue_page.open_sidebar_if_needed()
    catalogue_page.expand_all_categories_and_tags()
    catalogue_page.click_promocodes_button_in_catalogue_sidebar()
    promocodes_modal = Promocodes(driver)
    promocodes_modal.enter_promocode('123')
    promocodes_modal.click_promocodes_using_button()
    wait_metrika_request_sent(driver, in_post_data='type=promocodes_modal_unsuccess_validation')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_promocodes_modal_active_state_cancel_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_promocodes_modal_active_state_cancel(driver, config, open_activation_valid_promocode_modal):
    open_activation_valid_promocode_modal.click_promocodes_cancel_button()
    wait_metrika_request_sent(driver, in_post_data='type=promocodes_modal_active_state_cancel')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_promocodes_modal_active_state_activate_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_promocodes_modal_active_state_activate(driver, config, open_activation_valid_promocode_modal):
    open_activation_valid_promocode_modal.click_promocodes_activate_button()
    wait_metrika_request_sent(driver, in_post_data='type=promocodes_modal_active_state_activate')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_promocodes_modal_success_state_show_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_promocodes_modal_success_state_show(driver, config, open_activation_valid_promocode_modal):
    open_activation_valid_promocode_modal.click_promocodes_activate_button()
    wait_metrika_request_sent(driver, in_post_data='type=promocodes_modal_success_state_show')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_promocodes_modal_success_state_game_click_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_promocodes_modal_success_state_game_click(driver, config, open_activation_valid_promocode_modal):
    open_activation_valid_promocode_modal.click_promocodes_activate_button()
    open_activation_valid_promocode_modal.click_promocodes_open_game_button()
    wait_metrika_request_sent(driver, in_post_data='type=promocodes_modal_success_state_game_click')
