import allure
import pytest

from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import ServiceNames, MAIN_SERVICES
from locators.game_page_locators import GamePageLocators
from mapping.metrika.game_menu_mapping import (
    test_metrika_menu_game_rate_mapping,
    test_metrika_menu_game_icon_click_mapping,
    test_metrika_menu_game_share_mapping,
    test_metrika_menu_game_claim_mapping,
    test_metrika_menu_click_mapping,
    test_metrika_menu_game_open_catalogue_mapping,
    test_metrika_disable_ad_button_mapping,
    test_metrika_leaderboard_mapping,
    test_metrika_instruction_mapping,
    test_metrika_hide_menu_header_mapping,
    test_metrika_popup_menu_click_logo_button_event_mapping,
)
from pages.game_pages import GameMenuPopup
from utilities.currency.utils import skip_disable_adv_tariffs_choice
from utilities.metrika.request_and_metrika import wait_metrika_request_sent


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # rate game only in yandex
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_menu_game_rate_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_menu_game_rate(driver, config, platform, opened_game_default_lang):
    metrika_event = 'rating-button'
    opened_game_default_lang.click_menu_button()
    with allure.step('Инициализация попапа меню'):
        game_menu = GameMenuPopup(driver)
    game_menu.click_rate_game()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@allure.description(test_metrika_menu_game_icon_click_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_metrika_menu_game_icon_click(driver, config, lang, platform, opened_game):
    metrika_event = 'game-icon'
    opened_game.click_menu_button()
    with allure.step('Инициализация попапа меню'):
        game_menu = GameMenuPopup(driver)
    game_menu.click_game_icon()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@allure.description(test_metrika_menu_game_share_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
def test_metrika_menu_game_share(driver, config, opened_game_skip_guard_default_lang):
    metrika_event = 'share-button'
    opened_game_skip_guard_default_lang.click_menu_button()
    with allure.step('Инициализация попапа меню'):
        opened_game_skip_guard_default_lang.menu = GameMenuPopup(driver)
    opened_game_skip_guard_default_lang.menu.click_share_game()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@allure.description(test_metrika_menu_game_claim_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_metrika_menu_game_claim(driver, config, platform, opened_game_default_lang):
    metrika_event = 'claim-button'
    opened_game_default_lang.click_menu_button()
    with allure.step('Инициализация попапа меню'):
        game_menu = GameMenuPopup(driver)
    game_menu.click_claim_button()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_menu_click_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_metrika_menu_click(driver, config, platform, opened_game_default_lang):
    opened_game_default_lang.click_menu_button()
    wait_metrika_request_sent(driver, in_post_data='menu')


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@allure.description(test_metrika_menu_game_open_catalogue_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_metrika_menu_game_open_catalogue(driver, config, lang, platform, opened_game):
    metrika_event = 'catalog-button'
    opened_game.click_menu_button()
    with allure.step('Инициализация попапа меню'):
        game_menu = GameMenuPopup(driver)
    game_menu.click_open_catalogue_button()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # rate game only in yandex
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', ['ru'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Отправка события "action":"show-review"')
@allure.severity(severity_level='NORMAL')
def test_metrika_action_show_review(driver, config, lang, platform, opened_game):
    metrika_event = '"action":"show-review"'
    opened_game.click_menu_button()
    game_menu = GameMenuPopup(driver)
    with allure.step('Клик на кнопку "Оценить игру"'):
        game_menu.find_element_and_click(GamePageLocators.MENU_RATE_GAME, 6)
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_hide_menu_header_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_hide_menu_header(driver, config, lang, platform, opened_game):
    metrika_event = '"popupMenuClick":"hide-menu-header"'
    opened_game.click_menu_button()
    with allure.step('Инициализация попапа меню'):
        GameMenuPopup(driver)
    opened_game.click_menu_button()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Проверка события hide-menu-header')
@allure.severity(severity_level='NORMAL')
def test_metrika_hide_menu_overlay(driver, config, lang, opened_game):
    metrika_event = '"popupMenuClick":"hide-menu-header"'
    opened_game.click_menu_button()
    with allure.step('Инициализация попапа меню'):
        game_menu = GameMenuPopup(driver)
    game_menu.click_game_menu_overlay()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_popup_menu_click_logo_button_event_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
def test_metrika_popup_menu_click_logo_button_event(driver, config, opened_game_skip_guard_default_lang):
    expected_event = '"popupMenuClick":"logo-button"'
    opened_game_skip_guard_default_lang.click_menu_button()
    with allure.step('Проверка, что в меню есть элемент с лого сервиса'):
        logo_button = opened_game_skip_guard_default_lang.get_visible_element(GamePageLocators.LOGO)
    with allure.step('Клик на лого'):
        current_tabs = opened_game_skip_guard_default_lang.get_current_windows()
        logo_button.click()
    with allure.step('Проверка, что открылась новая вкладка'):
        opened_game_skip_guard_default_lang.new_window_opened(current_tabs)
    with allure.step('Возвращение на вкладку с игрой'):
        opened_game_skip_guard_default_lang.switch_to_window(0)
    wait_metrika_request_sent(driver, in_post_data=expected_event, in_url=expected_event)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_disable_ad_button_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_disable_ad_button(driver, config, lang, platform, opened_game):
    metrika_event = '"popupMenuClick":"disable-ads-button"'
    opened_game.click_menu_button()
    with allure.step('Инициализация попапа меню'):
        game_menu = GameMenuPopup(driver)
    game_menu.click_disable_ad_button()
    skip_disable_adv_tariffs_choice(driver)
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # выключили лидерборды для международных сервисов
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_leaderboard_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_leaderboard(driver, config, lang, platform, opened_game_with_leaderboard):
    metrika_event = '"popupMenuClick":"leaderboard-button"'
    opened_game_with_leaderboard.click_menu_button()
    with allure.step('Инициализация попапа меню'):
        game_menu = GameMenuPopup(driver)
    game_menu.click_leaderboard()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_instruction_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_instruction(driver, config, lang, platform, opened_game):
    metrika_event = '"popupMenuClick":"instruction-button"'
    opened_game.click_menu_button()
    with allure.step('Инициализация попапа меню'):
        game_menu = GameMenuPopup(driver)
    game_menu.click_how_to_play()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)
