import json

import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.flags import SKIP_GUARD
from data.games import GAME_BATTLE_FOT_THE_GALAXY_APP_ID
from data.services_config_data import MAIN_SERVICES
from pages.app_pages import AppPage
from pages.catalogue.catalogue_pages import CataloguePage
from pages.experimental.new_game_navigation_page import NewGameNavigationPage
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import get_rsya_adv_mocks_dict
from utilities.game.utils import check_fullscreen

# Флаги обновлены под https://ab.yandex-team.ru/testid/1382624
EXP_PARAMS = get_rsya_adv_mocks_dict() | {
    'flags': json.dumps(
        {
            'new_game_navigation': True,
            'new_game_desktop_header': True,
            'middle_layer_in_game': True,
            'new_game_navigation_simplified': True,
        }
    )
}


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Наличие основных блоков страницы игры в новой навигации')
@allure.severity(severity_level='NORMAL')
def test_new_game_navigation_open_game_page(driver, config):
    with allure.step('Открытие страницы игры с флагом new_game_navigation'):
        driver.get(config.start_url(game_id=GAME_BATTLE_FOT_THE_GALAXY_APP_ID, params=EXP_PARAMS))
        game_page = NewGameNavigationPage(driver)
    soft_assert = SoftAsserts()
    game_page.soft_check_new_navigation_blocks(soft_assert)
    game_page.soft_check_new_navigation_sticky_block(soft_assert)
    game_page.soft_check_new_navigation_sidebar(soft_assert)
    game_page.soft_check_new_navigation_header(soft_assert, is_middle_layer=True)
    soft_assert.assert_all()


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Функциональность элементов шапки страницы игры в новой навигации')
@allure.severity(severity_level='NORMAL')
def test_new_game_navigation_header(driver, config):
    with allure.step('Открытие страницы игры с флагом new_game_navigation'):
        driver.get(config.start_url(game_id=GAME_BATTLE_FOT_THE_GALAXY_APP_ID, params=EXP_PARAMS | SKIP_GUARD))
        game_page = NewGameNavigationPage(driver)
    soft_assert = SoftAsserts()
    game_page.soft_check_new_navigation_header(soft_assert, is_middle_layer=False)
    soft_assert.assert_all()
    with allure.step('Кликабельность лого сервиса в шапке новой навигации'):
        current_tabs = game_page.get_current_windows()
        game_page.click_service_logo()
        game_page.new_window_opened(current_tabs)
        game_page.switch_to_window(-1)
        game_page.wait_string_in_url(ServiceURLBuilder(config).remove_all_query_params().build())
        CataloguePage(driver)
        game_page.switch_to_window(0)
    with allure.step('Проверка кликабельности тайтла игры в шапке'):
        game_page.open_info_from_header()
        AppPage(driver).close_app_modal()
    with allure.step('Кликабельность кнопки пополнения баланса'):
        game_page.open_refill_window()


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Элементы стики-блока и отключение рекламы на странице игры в новой навигации')
@allure.severity(severity_level='NORMAL')
def test_new_game_navigation_sticky(driver, config):
    with allure.step('Открытие страницы игры с флагом new_game_navigation'):
        driver.get(config.start_url(game_id=GAME_BATTLE_FOT_THE_GALAXY_APP_ID, params=EXP_PARAMS))
        game_page = NewGameNavigationPage(driver)
    soft_assert = SoftAsserts()
    game_page.soft_check_new_navigation_sticky_block(soft_assert)
    with allure.step('Проверка скрытия стики блока в новой навигации'):
        game_page.init_sdk_on_game_page()
        game_page.execute_sdk_script('ysdk.adv.hideBannerAdv()')
        game_page.check_no_sticky_disable_adv_button()
        game_page.check_no_sticky_is_displayed()
    with allure.step('Проверка появления стики блока в новой навигации'):
        game_page.execute_sdk_script('ysdk.adv.showBannerAdv()')
        game_page.soft_check_new_navigation_sticky_block(soft_assert)
        soft_assert.assert_all()
    game_page.close_guard_dialogue()
    game_page.click_disable_adv().click_close_button()


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Видимость и раскрытие сайдбара на странице игры в новой навигации')
@allure.severity(severity_level='NORMAL')
def test_new_game_navigation_sidebar(driver, config):
    with allure.step('Открытие страницы игры с флагом new_game_navigation'):
        driver.get(config.start_url(game_id=GAME_BATTLE_FOT_THE_GALAXY_APP_ID, params=EXP_PARAMS))
        game_page = NewGameNavigationPage(driver)
    game_page.new_navigation_hover_sidebar()
    game_page.new_navigation_check_sidebar()
    game_page.new_navigation_sidebar_open_new_category()


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Отсутствие сайдбара и футера внутри игры в новой навигации')
@allure.severity(severity_level='NORMAL')
def test_new_game_navigation_no_sidebar_and_footer_in_game(driver, config):
    with allure.step('Открытие страницы игры с флагом new_game_navigation'):
        driver.get(config.start_url(game_id=GAME_BATTLE_FOT_THE_GALAXY_APP_ID, params=EXP_PARAMS | SKIP_GUARD))
        game_page = NewGameNavigationPage(driver)
    game_page.new_navigation_check_no_sidebar()
    game_page.new_navigation_check_no_footer()


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Проверка кнопок меню футера в новой навигации')
@allure.severity(severity_level='NORMAL')
def test_new_game_navigation_header_menu(driver, config):
    with allure.step('Открытие страницы игры с флагом new_game_navigation'):
        driver.get(config.start_url(game_id=GAME_BATTLE_FOT_THE_GALAXY_APP_ID, params=EXP_PARAMS | SKIP_GUARD))
        game_page = NewGameNavigationPage(driver)
        game_page.wait_for_complete_page_load()
    game_page.click_menu_button()
    game_menu = game_page.get_menu_container()
    soft = SoftAsserts()
    game_page.soft_check_elements_on_game_menu_popup(soft_assert=soft)
    soft.assert_all()
    game_page.click_menu_button()
    game_page.wait_for_staleness(game_menu)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Проверка кнопки фулскрина в новой навигации')
@allure.severity(severity_level='NORMAL')
def test_new_game_navigation_fullscreen_button(driver, config):
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(game_id=GAME_BATTLE_FOT_THE_GALAXY_APP_ID, params=EXP_PARAMS | SKIP_GUARD))
        game_page = NewGameNavigationPage(driver)
    check_fullscreen(driver, is_fullscreen=False)

    game_page.click_fullscreen_button()
    check_fullscreen(driver, is_fullscreen=True)

    game_page.click_fullscreen_button()
    check_fullscreen(driver, is_fullscreen=False)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Проверка кнопки "Все игры" на среднем слое в новой навигации')
@allure.severity(severity_level='NORMAL')
def test_new_game_navigation_all_games_btn(driver, config):
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(game_id=GAME_BATTLE_FOT_THE_GALAXY_APP_ID, params=EXP_PARAMS))
        game_page = NewGameNavigationPage(driver)
    game_page.click_all_games_btn()
    game_page.wait_url_does_not_include(f'/{driver.service_config.paths.app}/{GAME_BATTLE_FOT_THE_GALAXY_APP_ID}')


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Проверка элементов среднего слоя в новой навигации')
@allure.severity(severity_level='NORMAL')
def test_new_game_navigation_middle_layer(driver, config):
    soft_assert = SoftAsserts()
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(game_id=GAME_BATTLE_FOT_THE_GALAXY_APP_ID, params=EXP_PARAMS))
        game_page = NewGameNavigationPage(driver)
    game_page.soft_check_middle_layer(soft_assert)
    soft_assert.assert_all()
