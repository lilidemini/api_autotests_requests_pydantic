import allure
import pytest

from data.games import GAME_HEDGIES_APP_ID
from data.langs_domains import INT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST
from locators.game_page_locators import SimilarGamesLocators
from mapping.international.proxy_game_page_mapping import (
    test_similar_games_close_button_mapping,
    test_similar_games_click_game_tile_mapping,
)
from pages.game_pages import SimilarGames, GamesSimilarGames
from utilities.common.local_storage import LocalStorage


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', INT_LANGS)
@allure.description(test_similar_games_close_button_mapping)
@allure.severity(severity_level='CRITICAL')
def test_similar_games_close_button(driver, config, lang, opened_game_skip_guard):
    ls = LocalStorage(driver)
    opened_game_skip_guard.wait_for_game_to_load()
    with allure.step('Закрываем плашку с похожими'):
        similar_games_obj = GamesSimilarGames(driver)
        close_button = similar_games_obj.element_clickable(SimilarGamesLocators.SIMILAR_GAMES_CLOSE_BUTTON)
        close_button.click()
    with allure.step('Проверяем что похожие исчезли'):
        similar_games_obj.element_invisible(SimilarGamesLocators.SIMILAR_GAMES_CLOSE_BUTTON)
        ls_similar_param = ls.get('yandexGames_similar_games_close')
        assert (
            ls_similar_param == f'["{GAME_HEDGIES_APP_ID}"]'
        ), 'В параметре yandexGames_similar_games_close неправильный id игры'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', INT_LANGS)
@allure.description(test_similar_games_click_game_tile_mapping)
@allure.severity(severity_level='CRITICAL')
def test_similar_games_click_game_tile(driver, config, lang, opened_game_skip_guard):
    opened_game_skip_guard.wait_for_game_to_load()
    with allure.step('Нажимаем на первую игру в похожих'):
        similar_games_obj = SimilarGames(driver)
        tiles_list = similar_games_obj.get_tiles_list()
        tiles_list[0].click()
        opened_game_skip_guard.switch_to_window(-1)
        expected_utm = 'similar_games'
    with allure.step(f'Проверка {expected_utm} в URL'):
        assert 'utm_source=' in driver.current_url, f'в фактическом URL нет utm метки: "{driver.current_url}""'
        assert expected_utm in driver.current_url, f'в фактическом URL нет "{expected_utm}": "{driver.current_url}"'
