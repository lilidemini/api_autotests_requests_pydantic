import json

import allure
import pytest

from data.services_config_data import MAIN_SERVICES
from pages.game_pages import GamePage
from utilities.metrika.request_and_metrika import get_log_by_regex

exp_params = {'flags': json.dumps({'middle_layer_in_game': True})}


@pytest.mark.applicable_services(*MAIN_SERVICES)  # не тестируем эксперименты на 20 доменах
@allure.description('Отправка событий play_heartbeat в среднем слое в игре')
@allure.severity(severity_level='CRITICAL')
def test_middle_layer_in_game_heartbeat(driver, config):
    event_name = 'play_heartbeat'
    expected_pattern = f'type={event_name}(/.+?/|/)app_id=96751/.*/guard=middle_layer/.*/platform_id=desktop_other'

    with allure.step('Открытие среднего слоя на странице игры'):
        driver.get(config.make_url(config.GAME_BUBBLE_HIT, params=exp_params))
        GamePage(driver)
    assert get_log_by_regex(
        driver, post_data_pattern=expected_pattern
    ), f'Должно отправляться событие {event_name} на экране открытой игры'


@pytest.mark.applicable_services(*MAIN_SERVICES)  # не тестируем эксперименты на 20 доменах
@allure.description('Отправка события перехода в категорию из среднего слоя в игре')
@allure.severity(severity_level='CRITICAL')
def test_middle_layer_in_game_category_click(driver, config):
    event_name = 'middle_layer_in_game_category_click'

    with allure.step('Открытие среднего слоя на странице игры'):
        driver.get(config.make_url(config.GAME_BUBBLE_HIT, params=exp_params))
        game_page = GamePage(driver)
    category = game_page.middle_layer_click_category_button()
    expected_pattern = f'type={event_name}(/.+?/|/)app_id=96751/category={category}/.*/platform_id=desktop_other'
    assert get_log_by_regex(
        driver, post_data_pattern=expected_pattern
    ), f'Должно отправляться событие {event_name} после клика по категории игры'
