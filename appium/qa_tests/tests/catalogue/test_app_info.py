import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.games import EXAMPLE_GAMES_WITH_ID, GAME_1212_APP_ID
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import MAIN_SERVICES, ServiceNames, DEFAULT_SERVICE_LIST
from locators.app_page_locators import AppPageLocators
from locators.catalogue_page_locators import CataloguePageLocators
from locators.profile_page_locators import GamesProfilePageLocators
from mapping.catalogue.app_info_mapping import test_game_info_icon_in_catalogue_page_mapping
from pages.app_pages import AppPage
from pages.catalogue.catalogue_pages import CataloguePage
from pages.profile_pages import ProfilePage
from utilities.catalogue.utils import (
    get_expected_url_by_places,
    get_game_with_localized_screenshots,
)
from utilities.common.utils import get_expected_lang
from utilities.game.utils import play_some_games
from utilities.login.login_user import login_user


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.severity(severity_level='NORMAL')
@allure.description(test_game_info_icon_in_catalogue_page_mapping)
@pytest.mark.parametrize('place', ['main_feed', 'category_feed', 'tag_feed', 'search_page', 'developer_page'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_game_info_icon_in_catalogue_page(driver, config, platform, place):
    lang = driver.service_config.default_int_lang
    expected_page_url = get_expected_url_by_places(config, place=place, lang=lang)
    with allure.step('Открытие страницы каталога'):
        driver.get(expected_page_url)
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_balance_loaded()  # дождаться загрузки страницы
    with allure.step('Поиск игры из каталога с локализованными скриншотами'):
        game_ids = catalogue_page.get_games_app_ids(config, feed_only=True)
        game_id = get_game_with_localized_screenshots(game_ids)
        game_card = catalogue_page.get_game_card_by_id(game_id)
    app_page = catalogue_page.open_app_page(game_card=game_card)
    soft = SoftAsserts()
    app_page.soft_check_elements_on_app_page(soft)
    soft.assert_all()
    with allure.step('Возвращаемся системной кнопкой в каталог, проверяем, что он не пустой и скроллится'):
        driver.back()
        catalogue_page = CataloguePage(driver)
        catalogue_page.scroll_screens(screens=2, timeout=5)
        catalogue_page.wait_for_complete_page_load()
        catalogue_page.element_clickable(CataloguePageLocators.GAME_CARD)
        catalogue_page.element_clickable(CataloguePageLocators.GAME_CARD_INFO, timeout=5)
    with allure.step('Проверка URL каталога'):
        catalogue_page.wait_url_equal_expected(expected_page_url)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Отображение окна с информацией об игре из страницы профиля')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_app_page_from_profile_page(driver, config, lang, platform):
    expected_profile_url = config.start_url(url=config.PROFILE_URL)

    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
    login_user(driver, lang=lang)
    play_some_games(driver, config, lang, [GAME_1212_APP_ID])
    with allure.step('Открытие страницы с информацией об игре'):
        driver.get(config.start_url(url=expected_profile_url))
        ProfilePage(driver).find_element_and_click(GamesProfilePageLocators.GAME_CARD_INFO, timeout=5)
        app_page = AppPage(driver)
    with allure.step('Проверка ключевых элементов страницы Информации об игре'):
        soft = SoftAsserts()
        app_page.soft_check_elements_on_app_page(soft)
        soft.assert_all()
        app_page.close_app_modal()
    with allure.step('Возвращаемся на страницу профиля'):
        profile_page = ProfilePage(driver)
        profile_page.element_clickable(GamesProfilePageLocators.GAME_CARD, timeout=5)
        profile_page.element_clickable(GamesProfilePageLocators.GAME_CARD_INFO, timeout=5)
    with allure.step('Проверка URL каталога'):
        profile_page.wait_url_equal_expected(expected_profile_url)


@pytest.mark.applicable_services(ServiceNames.PLAYHOP, ServiceNames.ALLWEBGAMES)  # На момент написания теста блок
# отзывов генерится только на Playhop и Allwebgames. Отзывы обновляются каждые 90 дней
@allure.description('Проверка блока "Игроки говорят" в Инфо об игре из каталога')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_check_reviews_summary_in_info(driver, config, lang, platform):
    example_games = EXAMPLE_GAMES_WITH_ID
    is_review_visible = False
    for game in example_games:
        game_name, game_id = game['game'], game['id']
        with allure.step(f'Переход на страницу "Инфо об игре" игры {game_name}'):
            driver.get(config.start_url(lang, app_param=game_id))
            current_page = AppPage(driver)
        is_review_visible = current_page.check_visible_players_say_block(game_name)
        if is_review_visible:
            break
    assert is_review_visible, 'Блок Игроки говорят не найден ни в одной из проверенных игр'


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Отсутствие ссылок для io-игр на страницах инфомарции об игре')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_check_no_links_for_io_games(driver, config, platform):
    lang = get_expected_lang(driver)
    with allure.step('Открываем страницу информации об игре для io-игры с названием в описании'):
        driver.get(config.start_url(lang, app_param=186214))
        app_page = AppPage(driver)
    with allure.step('Получаем контент описания и проверяем, что он не содержит ссылок'):
        game_description = app_page.get_present_element(AppPageLocators.DESCRIPTION_SECTION).get_attribute('outerHTML')
        assert '<a href=' not in game_description, 'Ссылки на io-игры найдены на странице'
