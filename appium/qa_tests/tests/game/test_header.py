import allure
import pytest

from utilities.common.utils import is_kubr_domain
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames
from locators.game_page_locators import (
    GamePageElements,
    GamePageLocators,
)
from mapping.game.header_mapping import (
    test_header_mapping,
    test_header_open_app_details_mapping,
    test_header_go_to_catalogue_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_header_mapping)
@allure.severity(severity_level='CRITICAL')
def test_header(driver, config, lang, opened_1212_game_with_guard):
    with allure.step('Проверка, что в хедере есть логотип сервиса'):
        opened_1212_game_with_guard.get_visible_element(opened_1212_game_with_guard.service_button_locator)
    if is_kubr_domain(driver):  # название в хедере осталось в гарде на КУБР доменах
        with allure.step('Проверка, что в хедере есть название игры'):
            assert opened_1212_game_with_guard.get_header_game_title_text() != '', 'В хедере нет имени игры'
            opened_1212_game_with_guard.check_header_balance()
            # если название слишком длинное, то оно будет обрезаться многоточием
    with allure.step('Проверка, что в хедере нет рейтинга'):
        opened_1212_game_with_guard.element_invisible(GamePageLocators.HEADER_SCORE)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # Название в шапке есть только в гарде на КУБР доменах
@allure.description(test_header_open_app_details_mapping)
@allure.severity(severity_level='CRITICAL')
def test_header_open_app_details(driver, config, opened_game_with_guard_default_lang):
    opened_game_with_guard_default_lang.click_header_game_title_button()
    opened_game_with_guard_default_lang.element_invisible(GamePageElements.HIDDEN_APP_POPUP)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_header_go_to_catalogue_mapping)
@allure.severity(severity_level='CRITICAL')
def test_header_go_to_catalogue(driver, config, lang, opened_1212_game_with_guard):
    opened_1212_game_with_guard.click_service_logo()
    with allure.step('Переключение на новую вкладку каталога'):
        opened_1212_game_with_guard.switch_to_window(-1)
        CataloguePage(driver)
