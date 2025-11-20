import allure
import pytest

from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import MAIN_SERVICES, DISTRIB_SERVICES, ServiceNames
from locators.app_page_locators import AppPageLocators
from locators.catalogue_page_locators import CataloguePageLocators
from locators.game_page_locators import GamePageElements
from mapping.metrika.app_page_mapping import (
    test_metrika_rtx_close_game_page_mapping,
    test_metrika_game_page_event_mapping,
    test_metrika_game_page_click_mapping,
    test_metrika_rtx_open_game_page_mapping,
)
from pages.app_pages import AppPage
from pages.catalogue.catalogue_pages import CataloguePage
from utilities.catalogue.prepare_catalogue import hide_shortcut_popup
from utilities.metrika.request_and_metrika import (
    get_log_by_regex,
    wait_metrika_request_sent,
    get_metrika_logs,
)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@allure.description('Проверка события "tag_click" на тачах')
@allure.severity(severity_level='CRITICAL')
def test_mobile_metrika_game_tag_click(driver, config):
    with allure.step('Открытие info страницы игры в каталоге'):
        driver.get(config.start_url(url=config.GAME_INFO_1212))
    hide_shortcut_popup(driver)
    app_page = AppPage(driver)
    with allure.step('Клик на тег'):
        tag = app_page.get_visible_element(AppPageLocators.GAME_PAGE_TAG, 15)
        app_page.scroll_to_click(tag)
    metrika_event = f'"tag":"{tag.text}","appVersion":'
    logs = get_metrika_logs(driver)
    wait_metrika_request_sent(driver, logs=logs, in_url='tag_click')
    wait_metrika_request_sent(driver, logs=logs, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_metrika_game_page_click_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_game_page_click(driver, lang, config):
    expected_pattern = r'type=click(?=.*/elem=info)'
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    catalogue_page.click_game_info()
    assert get_log_by_regex(driver, expected_pattern), f'Искомый паттерн {expected_pattern} не найден в логах'


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_metrika_rtx_open_game_page_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_rtx_open_game_page(driver, lang, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    catalogue_page.click_game_info()
    wait_metrika_request_sent(driver, in_post_data='open_game_page')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES, *DISTRIB_SERVICES)
@allure.description(test_metrika_rtx_close_game_page_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_rtx_close_game_page(driver, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    catalogue_page.click_game_info()
    with allure.step('Закрытие попапа с информацией об игре'):
        close_button = catalogue_page.get_visible_element(GamePageElements.GAME_CLOSE_BUTTON)
        close_button.click()
    wait_metrika_request_sent(driver, in_post_data='close_game_page')


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@allure.description(test_metrika_game_page_event_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_game_page_event(driver, config):
    expected_pattern = r'type=click(?=.*/elem=iplay_direct)'
    with allure.step('Открытие каталога'):
        driver.get(config.start_url())
        CataloguePage(driver)
    with allure.step('Клик на значок "i" в любой карточке игры'):
        game_info = driver.find_elements(*CataloguePageLocators.GAME_CARD_INFO)
        game_info[0].click()
        app_page = AppPage(driver)
    app_page.click_play_button()
    assert get_log_by_regex(
        driver, expected_pattern, retries=5, time_between_retries=5, in_url=expected_pattern
    ), f'Искомый паттерн {expected_pattern} не найден в логах'  # Добавлены несколько попыток и ожидание, так как инициализация логов кликдемона может занять достаточно много времени (секунд до 20)
