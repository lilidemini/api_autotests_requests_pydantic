import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.flags import SKIP_GUARD
from data.games import GAME_1212_APP_ID
from pages.game_pages import GamePlayPopup
from pages.catalogue.catalogue_pages import CataloguePage
from data.langs_domains import DEFAULT_LANGS
from data.legal_documents import FOOTER_LEGAL_DOCUMENTS_PLAYHOP
from data.locations import USA_WASHINGTON_FAKEGEO
from data.page_elements import GAME_SHARE_ITEMS
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames, MAIN_SERVICES, INT_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.app_page_locators import AppPageLocators
from locators.external_elements_locators import ExternalElementsLocators
from locators.game_page_locators import (
    GamePageLocators,
    PlayhopGamePageLocators,
)
from mapping.game.menu_mapping import (
    test_menu_button_mapping,
    test_menu_description_mapping,
    test_menu_icon_click_mapping,
    test_menu_rate_mapping,
    test_menu_share_mapping,
    test_menu_shortcut_mapping,
    test_menu_claim_mapping,
    test_menu_open_catalogue_mapping,
    test_open_menu_text_exists_verification_mapping,
)
from pages.game_pages import (
    GamePage,
    GameMenuPopup,
)
from pages.app_pages import AppPage
from utilities.common.string_methods import compare_lists, get_troubleshooting_expected_url


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_menu_button_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_menu_button(driver, lang, config, platform, opened_game_with_leaderboard):
    url = config.start_url(
        lang, game_id=GAME_1212_APP_ID, params=SKIP_SPLASH_SCREEN_WAIT | SKIP_GUARD, metrika_debug=True
    )
    with allure.step('Проверка меню хедера'):
        opened_game_with_leaderboard.click_menu_button()
        game_menu = GameMenuPopup(driver)
        soft = SoftAsserts()
        game_menu.soft_check_elements_on_game_menu_popup(soft_assert=soft)
        soft.assert_all()
        opened_game_with_leaderboard.get_visible_element(GamePageLocators.GAME_MENU)
        opened_game_with_leaderboard.get_visible_element(GamePageLocators.MENU_GAME_DATA)
        game_menu.check_rate_game_button_in_menu(lang)
        opened_game_with_leaderboard.click_menu_button()
        opened_game_with_leaderboard.element_invisible(GamePageLocators.MENU_GAME_DATA, 5)
        assert url in driver.current_url, f'Не открыта ожидаемая ссылка игры "{url}"'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_menu_description_mapping)
@allure.severity(severity_level='CRITICAL')
def test_menu_description(driver, lang, config):
    params = {'fakegeo': USA_WASHINGTON_FAKEGEO} if lang == 'en' else None
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, url=config.GAME_WITH_LB_URL, params=params))
        game_page = GamePage(driver)
        game_page.guard_dialogue = GamePlayPopup(driver)
    guard_developer_name = game_page.guard_dialogue.get_publisher_name()
    game_page.close_guard_dialogue()
    game_page.click_menu_button()
    game_page.menu = GameMenuPopup(driver)
    with allure.step('Проверка названия игры'):
        assert game_page.menu.get_title_text() == game_page.get_header_game_title_text(), (
            f'название игры из меню {game_page.menu.get_title_text()} не совпало с названием '
            f'из заголовка {game_page.get_header_game_title_text()}'
        )
    with allure.step('Проверка имени разработчика и количества игроков'):
        menu_new_game_data = game_page.get_visible_element(game_page.menu.menu_new_game_data_locator)
        assert (
            menu_new_game_data.text == guard_developer_name
        ), f'имя разработчика из меню {menu_new_game_data.text} не совпало с именем из гарда {guard_developer_name}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_menu_icon_click_mapping)
@allure.severity(severity_level='CRITICAL')
def test_menu_icon_click(driver, config, lang, opened_game_skip_guard):
    opened_game_skip_guard.click_menu_button()
    menu = GameMenuPopup(driver)
    menu.click_game_icon()
    with allure.step('Ожидание #info в URL'):
        opened_game_skip_guard.wait_string_in_url('#info', 5)
    app_page = AppPage(driver)
    app_page.check_game_info_popup_context()


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip нет кнопки рейтинга
@pytest.mark.parametrize('lang', ['ru'])  # TODO add 'en' param when GAMES-20461 fixed
@allure.description(test_menu_rate_mapping)
@allure.severity(severity_level='CRITICAL')
def test_menu_rate(driver, config, lang, opened_game_skip_guard):
    opened_game_skip_guard.click_menu_button()
    menu = GameMenuPopup(driver)
    menu.click_rate_game()
    with allure.step('Проверка блока с отзывами'):
        opened_game_skip_guard.check_app_context(AppPageLocators.FEEDBACK_SECTION)
        opened_game_skip_guard.get_visible_element(AppPageLocators.FEEDBACK_SECTION)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', GAME_SHARE_ITEMS.keys())
@allure.description(test_menu_share_mapping)
@allure.severity(severity_level='CRITICAL')
def test_menu_share(driver, config, lang, opened_game_skip_guard):
    opened_game_skip_guard.click_menu_button()
    menu = GameMenuPopup(driver)
    with allure.step('Проверка ссылок в "Поделиться" в меню хедера'):
        menu.click_share_game()
        menu.get_visible_element(GamePageLocators.MENU_SHARE_GAME)
        menu.get_visible_element(GamePageLocators.MENU_SHARE_ITEMS)
        share_items = driver.find_elements(*GamePageLocators.MENU_SHARE_ITEMS)
        compare_lists(GAME_SHARE_ITEMS[lang], [x.text for x in share_items])


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_menu_shortcut_mapping)
@allure.severity(severity_level='CRITICAL')
def test_menu_shortcut(driver, config, lang, opened_game_skip_guard):
    opened_game_skip_guard.click_menu_button()
    menu = GameMenuPopup(driver)
    menu.click_add_shortcut()
    with allure.step('Проверка, что меню с кнопкой "Добавить на рабочий стол" схлопнулось'):
        menu.element_invisible(GamePageLocators.MENU_ADD_SHORTCUT)


@pytest.mark.applicable_services(*INT_SERVICES)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Тест на отсутствие кнопки рейтинга в меню игры на сервисах не Яндекс')
@allure.severity(severity_level='CRITICAL')
def test_internal_services_no_rating_button_in_menu(driver, config, platform, opened_game_default_lang):
    opened_game_default_lang.click_menu_button()
    with allure.step('Проверка, что кнопки "Rate game" нет в меню игры на Playhop'):
        menu = GameMenuPopup(driver)
        menu.element_invisible(PlayhopGamePageLocators.MENU_RATE_GAME)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_open_menu_text_exists_verification_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_open_menu_text_exists_verification(driver, config, lang, platform, opened_game_skip_guard):
    with allure.step('Проверка, что в меню нет пустых строк'):
        opened_game_skip_guard.element_invisible(
            ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_SPINNER, timeout=15
        )
        opened_game_skip_guard.click_menu_button()
        menu = GameMenuPopup(driver)
        rows_menu = menu.get_menu_rows()
        for element in rows_menu:
            assert element.text != '', 'Нашли в меню игры пустые строки'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_menu_open_catalogue_mapping)
@allure.severity(severity_level='CRITICAL')
def test_menu_open_catalogue(driver, config, lang, opened_game_skip_guard):
    opened_game_skip_guard.click_menu_button()
    menu = GameMenuPopup(driver)
    with allure.step('Проверка что перешли в каталог после клика по кнопке "Открыть каталог" в меню'):
        menu.click_open_catalogue_button()
        opened_game_skip_guard.switch_to_window(-1)
        CataloguePage(driver)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_menu_claim_mapping)
@allure.severity(severity_level='CRITICAL')
def test_menu_claim(driver, config, lang, opened_game_skip_guard):
    opened_game_skip_guard.click_menu_button()
    menu = GameMenuPopup(driver)
    with allure.step('Проверка ссылки после перехода по кнопке "Сообщить о проблеме"'):
        menu.click_claim_button()
        opened_game_skip_guard.switch_to_window(-1)
        if config.INT_SERVICE:
            opened_game_skip_guard.wait_string_in_url(FOOTER_LEGAL_DOCUMENTS_PLAYHOP['Technical Support'].url, 5)
        else:
            opened_game_skip_guard.wait_string_in_url(get_troubleshooting_expected_url(lang), 5)
