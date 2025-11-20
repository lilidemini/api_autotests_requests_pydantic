import allure
import pytest

from data.langs_domains import DEFAULT_LANGS, INT_LANGS
from data.services_config_data import ServiceNames, MAIN_SERVICES
from mapping.metrika.game_header_mapping import (
    test_metrika_action_logo_mapping,
    test_metrika_action_app_page_mapping,
    test_metrika_header_fullscreen_mapping,
    test_metrika_get_link_lang_directory_com_from_header_logo_mapping,
)
from pages.game_pages import GamePage
from utilities.metrika.request_and_metrika import wait_metrika_request_sent


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Tests game page menu click on Open catalog metrika request')
@allure.severity(severity_level='CRITICAL')
def test_metrika_game_info(driver, config, lang, opened_game_skip_guard):
    opened_game_skip_guard.click_header_game_title_button()
    wait_metrika_request_sent(driver, in_post_data='game_info')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_action_logo_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_action_logo(driver, config, lang, platform, opened_game_with_guard):
    metrika_event = 'logo'
    opened_game_with_guard.click_service_logo()
    with allure.step('Переключение на новую вкладку каталога'):
        opened_game_with_guard.switch_to_window(-1)
    wait_metrika_request_sent(driver, in_url=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_metrika_action_app_page_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_action_app_page(driver, config, lang, opened_game):
    metrika_event = 'app-page'
    opened_game.click_header_game_title_button()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_header_fullscreen_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_header_fullscreen(driver, config, lang, platform, opened_game_with_guard):
    metrika_event = '"borrowParams":{"header":{"action":"fullscreen"}}'
    opened_game_with_guard.click_fullscreen_button()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_metrika_get_link_lang_directory_com_from_header_logo_mapping)
@pytest.mark.parametrize('lang', [*INT_LANGS, 'pt'])
def test_metrika_get_link_lang_directory_com_from_header_logo(driver, config, lang):
    expected_href = f'/{driver.service_config.domain_postfix}?utm_source=game_header_logo'

    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, url=config.PLAY_URL))
        game_page = GamePage(driver)
    href = game_page.get_href_from_header_logo()
    with allure.step(f'Проверка что в ссылке в лого в гарде href = "{expected_href}"'):
        assert expected_href in href, f'href не равен ожидаемому, фактически получили - {href}'
