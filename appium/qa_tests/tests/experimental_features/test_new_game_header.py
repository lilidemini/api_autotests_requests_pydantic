import json
from urllib.parse import unquote_plus

import allure
import pytest

from pages.app_pages import AppPage
from utilities.metrika.request_and_metrika import check_multiple_logs_by_regex
from pages.experimental.new_game_navigation_page import NewGameNavigationPage
from pages.catalogue.catalogue_pages import CataloguePage
from utilities.metrika.request_and_metrika import wait_metrika_request_sent
from data.services_config_data import MAIN_SERVICES

exp_params = {'flags': json.dumps({'new_game_desktop_header': True}, separators=(',', ':'))}


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Отправка события type=traffic после клика в лого в новой шапке')
@allure.severity(severity_level='CRITICAL')
def test_new_game_header_logo_traffic(driver, config):
    base_url = config.make_url(config.GAME_BUBBLE_HIT, params=exp_params)
    event_name = f'type=traffic/HTTP_REFERER={unquote_plus(base_url)}/'

    with allure.step('Открытие страницы игры с новой шапкой'):
        driver.get(base_url)
        game_page = NewGameNavigationPage(driver)
    with allure.step('Записываем ожидаемое поле url для события type=traffic'):
        logo_href = game_page.get_href_from_header_logo()
        event_name += f'url={logo_href}'
    game_page.click_service_logo()
    game_page.switch_to_window(-1)
    CataloguePage(driver).wait_for_complete_page_load()
    wait_metrika_request_sent(driver, in_url=event_name, in_post_data=event_name)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Отправка события type=click после клика по элементам новой шапки')
@allure.severity(severity_level='CRITICAL')
def test_new_game_header_click_events(driver, config):
    base_url = config.make_url(config.GAME_BUBBLE_HIT, params=exp_params)
    pattern = 'type=click(/.+?/|/)elem={}'
    events_by_element = ['play_game_header_logo', 'header_game_info_button', 'play_game_header_fullscreen']

    with allure.step('Открытие страницы игры с новой шапкой'):
        driver.get(base_url)
        game_page = NewGameNavigationPage(driver)
    game_page.click_service_logo()
    game_page.switch_to_window(0)
    with allure.step('Клик по названию игры в шапке и закрытие game-info'):
        game_page.open_info_from_header()
        AppPage(driver).close_app_modal()
    game_page.click_fullscreen_button()
    check_multiple_logs_by_regex(driver, pattern=pattern, events_to_check=events_by_element)
