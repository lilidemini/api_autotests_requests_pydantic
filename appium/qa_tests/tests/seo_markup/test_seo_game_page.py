import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from pages.app_pages import GamesAppPage
from locators.game_page_locators import GamePageLocators
from utilities.common.utils import set_user_agent
from data.user_agents.bots import BOTS_USER_AGENT
from utilities.common.skip_testing_entity import skip_test_for_desktop_int_services
from utilities.seo.seo_helpers import check_for_loading_app_page
from data.games import SEO_TITLE_GAME_PAGE_1212
from locators.app_page_locators import AppPageLocators
from mapping.seo_game_page import (
    test_seo_components_game_page_mapping,
    test_seo_h1_title_game_page_mapping,
    test_middle_layer_displayed_for_googlebot_mapping,
)
from pages.game_pages import GamePage
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST, MAIN_SERVICES


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_seo_components_game_page_mapping)
@allure.severity(severity_level='CRITICAL')
def test_seo_components_game_page(driver, config, lang, opened_1212_game_with_guard):
    soft_assert = SoftAsserts()
    opened_1212_game_with_guard.soft_check_seo_components_game_page(soft_assert, lang=lang)
    soft_assert.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_seo_h1_title_game_page_mapping)
@allure.severity(severity_level='CRITICAL')
def test_seo_h1_title_game_page(driver, config, lang, opened_1212_game_with_guard):
    opened_1212_game_with_guard.open_info_page()
    with allure.step('Проверка H1-заголовка игры в окне "Об игре" на странице игры'):
        h1_title = opened_1212_game_with_guard.get_visible_element(AppPageLocators.GAME_H1_TITLE).text
        assert (
            SEO_TITLE_GAME_PAGE_1212 == h1_title
        ), f' H1-заголовок игры отличается от ожидаемого: {SEO_TITLE_GAME_PAGE_1212}. Текущее значение: {h1_title}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
@allure.description('Проверка значения атрибута loading в картинке гарда и в similar games')
def test_img_loading_guard(driver, config, platform, lang, opened_1212_game_with_guard):
    skip_test_for_desktop_int_services(driver, lang)

    expected_loading_attr_img = 'eager'
    expected_loading_attr_similar = 'lazy'
    app_page_game_img = AppPageLocators.GAME_CARD_IMG_MOBILE if driver.is_mobile else AppPageLocators.GAME_CARD_IMG
    img_info_locator = AppPageLocators.SIMILAR_GAMES_IMG
    game_page = GamePage(driver)
    check_for_loading_app_page(game_page, expected_loading_attr_img, app_page_game_img)
    if not driver.is_mobile:
        game_page.open_info_page()
    check_for_loading_app_page(game_page, expected_loading_attr_similar, img_info_locator)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_middle_layer_displayed_for_googlebot_mapping)
@allure.severity(severity_level='CRITICAL')
def test_middle_layer_displayed_for_googlebot(driver, config):
    set_user_agent(config, driver, BOTS_USER_AGENT['GOOGLEBOT'])
    with allure.step('Открытие страницы игры под User-Agent Googlebot'):
        driver.get(config.start_url(url=config.GAME_URL_MINING_EMPIRE_COM))
        game_page = GamePage(driver)
    with allure.step('Ожидание открытия попапа с информацией об игре'):
        app_page = GamesAppPage(driver)
    app_page.close_app_modal()
    with allure.step('Проверка отображения среднего слоя'):
        game_page.get_visible_element(GamePageLocators.MIDDLE_LAYER_DIALOGUE)
