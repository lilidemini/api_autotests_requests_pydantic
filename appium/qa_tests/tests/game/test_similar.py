import time

import allure
import pytest

from data.clid_gclid import BEELINE_CLID
from data.flags import SKIP_GUARD
from data.games import GAME_HEDGIES_APP_ID
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.game_page_locators import (
    SimilarGamesLocators,
    GamePageElements,
)
from mapping.game.similar_mapping import (
    test_similar_games_close_button_mapping,
    test_similar_games_not_visible_with_clid_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import (
    GamePage,
    GamesSimilarGames,
)
from utilities.common.local_storage import LocalStorage
from utilities.common.url_builder import ServiceURLBuilder


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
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
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Переход в каталог по кнопке "Все игры"')
@allure.severity(severity_level='CRITICAL')
def test_similar_games_all_games_button(driver, config, lang, opened_game_skip_guard):
    opened_game_skip_guard.wait_for_game_to_load()
    with allure.step('Нажимаем кнопку Все игры'):
        similar_games_obj = GamesSimilarGames(driver)
        all_games_button = similar_games_obj.element_clickable(SimilarGamesLocators.SIMILAR_GAMES_ALL_GAMES_BUTTON)
        all_games_button.click()
    with allure.step('Проверяем что открылась главная'):
        opened_game_skip_guard.number_of_windows_to_be(2, timeout=3)
        opened_game_skip_guard.switch_to_window(-1)
    with allure.step('Проверка что перешли на главную каталога'):
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_url_does_not_include('redir-data', timeout=5.0)  # вырезаемые данные из урла
        catalogue_page.wait_url_does_not_include('utm', timeout=2.0)  # вырезаемые данные из урла
        expected_base_url = config.MAIN_URL if lang == 'ru' else config.MAIN_URL_COM
        expected_base_url = ServiceURLBuilder(config, url=expected_base_url).remove_all_query_params().build()
        assert (
            expected_base_url == driver.current_url
        ), f'После перехода на главную страницу каталога - в ссылке {driver.current_url} присутствуют лишние параметры'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка размеров игрового iframe после закрытия блока похожих и возврата из фулскрина')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
def test_similar_games_after_fullscreen_mode(driver, config, opened_game_skip_guard_default_lang):
    time_to_wait = 2  # нужна пауза в 2 секунды, чтобы браузер успел поменять размер окна
    opened_game_skip_guard_default_lang.wait_for_game_to_load()
    iframe = opened_game_skip_guard_default_lang.get_visible_element(GamePageElements.GAME_FRAME)
    with allure.step('Получаем размер iframe с открытыми похожими'):
        iframe_height_with_simillar = iframe.size['height']
    with allure.step('Закрываем плашку с похожими'):
        similar_games_obj = GamesSimilarGames(driver)
        close_button = similar_games_obj.element_clickable(SimilarGamesLocators.SIMILAR_GAMES_CLOSE_BUTTON)
        close_button.click()
        time.sleep(time_to_wait)
    with allure.step('Получаем размер iframe c закрытыми похожими'):
        iframe_height_without_simillar = iframe.size['height']
    with allure.step('Включаем и выключаем режим фулскрина'):
        opened_game_skip_guard_default_lang.click_fullscreen_button()
        time.sleep(time_to_wait)
        opened_game_skip_guard_default_lang.click_fullscreen_button()
        time.sleep(time_to_wait)
    with allure.step('Сравниваем размеры iframe'):
        iframe_height_after_fullscreen = iframe.size['height']
        assert (
            iframe_height_after_fullscreen == iframe_height_without_simillar
        ), f'После закрытия похожих, размеры iframe до режима фулскрина {iframe_height_without_simillar}px, и после режима фулскрина {iframe_height_after_fullscreen}px должны совпадать'
        assert (
            iframe_height_with_simillar < iframe_height_without_simillar
        ), f'Размер iframe без блока похожих {iframe_height_without_simillar}px, должен быть больше чем размер iframe с блоком похожих {iframe_height_with_simillar}px'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_similar_games_not_visible_with_clid_mapping)
@allure.severity(severity_level='CRITICAL')
def test_similar_games_not_visible_with_clid(driver, config):
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                game_id=GAME_HEDGIES_APP_ID, params={'clid': BEELINE_CLID, **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT}
            )
        )
        game_page = GamePage(driver)
        game_page.wait_for_game_to_load()
    game_page.wait_element_not_to_appear(SimilarGamesLocators.SIMILAR_GAMES_AREA)
