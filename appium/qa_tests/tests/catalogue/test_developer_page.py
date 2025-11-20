import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.developer_data import MIN_GAMES_FOR_16_ICONS_IN_LOGO
from data.langs_domains import DEFAULT_LANGS, LANG_EN, INT_LANGS
from data.seo_data import SEO_DEVELOPER_PAGE_TITLE, SEO_DEVELOPERS_NAME
from data.services_config_data import DEFAULT_SERVICE_LIST
from locators.app_page_locators import AppPageLocators
from locators.catalogue_page_locators import CataloguePageLocators
from mapping.developer_page_mapping import (
    test_developer_page_from_app_info_mapping,
    test_developer_page_from_game_info_mapping,
    test_developer_page_logo_with_icons_mapping,
    test_developer_page_no_logo_mapping,
    test_elements_present_on_developer_page_with_logo_mapping,
    test_developer_name_for_search_mapping,
)
from pages.app_pages import AppPage
from pages.developer_pages import DeveloperPage
from pages.game_pages import GamePage
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import get_expected_lang


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_elements_present_on_developer_page_with_logo_mapping)
@allure.severity(severity_level='NORMAL')
def test_elements_present_on_developer_page_with_logo(driver, lang, platform, config):
    url = config.start_url(url=config.DEVELOPER_URL, lang=lang)
    with allure.step('Открываем страницу разработчика с параметром вида /developer?name='):
        driver.get(url)
        dev_page = DeveloperPage(driver)
    with allure.step('Выполняем проверку элементов страницы'):
        soft_assert = SoftAsserts()
        dev_page.soft_check_header_elements(soft_assert)
        dev_page.soft_check_sidebar(soft_assert)
        dev_page.soft_check_developer_page(soft_assert)
        dev_page.soft_check_developer_page_rating(soft_assert)
        dev_page.soft_check_footer(soft_assert)
        soft_assert.assert_all()
        dev_page.assert_developer_icon_is_present()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_developer_page_from_app_info_mapping)
@allure.severity(severity_level='CRITICAL')
def test_developer_page_from_app_info(driver, platform, config):
    lang = get_expected_lang(driver)
    with allure.step('Открытие страницы информации об игре'):
        driver.get(config.start_url(lang=lang, app_param=156592))
        app_page = AppPage(driver)
    with allure.step('Переход на страницу разработчика'):
        app_page.get_visible_element(AppPageLocators.DEVELOPER).click()
        soft_assert = SoftAsserts()
        dev_page = DeveloperPage(driver)
        dev_page.soft_check_developer_page(soft_assert)
        dev_page.assert_developer_icon_is_present()
        soft_assert.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_developer_page_from_game_info_mapping)
@allure.severity(severity_level='CRITICAL')
def test_developer_page_from_game_info(driver, lang, platform, config):
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang=lang, game_id=156592))
        game_page = GamePage(driver)
    game_page.open_developer_page_from_guard()
    with allure.step('Проверка корректности страницы разработчика'):
        dev_page = DeveloperPage(driver)
        soft_assert = SoftAsserts()
        dev_page.soft_check_developer_page(soft_assert)
        dev_page.assert_developer_icon_is_present()
        soft_assert.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка элементов страницы разработчика без лого')
@allure.severity(severity_level='NORMAL')
def test_elements_present_on_developer_page_with_no_logo(driver, lang, platform, config):
    with allure.step('Открываем страницу разработчика с параметром вида /developer?name='):
        driver.get(config.start_url(lang=lang, url=config.DEVELOPER_URL_WITHOUT_LOGO))
        dev_page = DeveloperPage(driver)
    with allure.step('Выполняем проверку элементов страницы'):
        soft_assert = SoftAsserts()
        dev_page.soft_check_header_elements(soft_assert)
        dev_page.soft_check_sidebar(soft_assert)
        dev_page.soft_check_developer_page(soft_assert)
        dev_page.soft_check_footer(soft_assert)
        soft_assert.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('name', ['arcade', 'editors_choice', 'tag', 'header_logo', 'all_games'])
@allure.description('Проверка перехода со страницы разработчика на другие страницы каталога')
@allure.severity(severity_level='NORMAL')
def test_developer_page_click_catalogue(driver, config, name):
    lang = get_expected_lang(driver)
    with allure.step('Открытие страницы разработчика'):
        driver.get(config.start_url(lang=lang, url=config.DEVELOPER_URL))
        developer_page = DeveloperPage(driver)
    developer_page.open_sidebar_if_needed()
    catalogue_page = developer_page.change_catalogue_page(new_page=name)
    with allure.step('Проверка адаптивного фида'):
        catalogue_page.scroll_screens(2)
        catalogue_page.get_visible_element(CataloguePageLocators.FEED_GROUP, 10)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_developer_page_logo_with_icons_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_developer_page_logo_with_icons(driver, config, platform):
    with allure.step(f'Открытие страницы разработчика с числом игр больше или равно {MIN_GAMES_FOR_16_ICONS_IN_LOGO}'):
        driver.get(config.start_url(url=config.DEVELOPER_URL_MANY_GAMES_2))
        developer_page = DeveloperPage(driver)
    assert (
        developer_page.get_developer_games_count() >= MIN_GAMES_FOR_16_ICONS_IN_LOGO
    ), f'У разработчика ожидалось число игр больше или равно {MIN_GAMES_FOR_16_ICONS_IN_LOGO}'
    developer_page.assert_developer_icon_is_present()
    developer_page.assert_games_icons_count()

    with allure.step(f'Открытие страницы разработчика с общим числом игр меньше {MIN_GAMES_FOR_16_ICONS_IN_LOGO}'):
        driver.get(config.start_url(url=config.DEVELOPER_URL_FEW_GAMES))
        developer_page = DeveloperPage(driver)
    assert (
        MIN_GAMES_FOR_16_ICONS_IN_LOGO >= developer_page.get_developer_games_count() > 1
    ), f'У разработчика ожидалось число игр меньше или равно {MIN_GAMES_FOR_16_ICONS_IN_LOGO} и больше 1'
    developer_page.assert_developer_icon_is_present()
    developer_page.assert_games_icons_count()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_developer_page_no_logo_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_developer_page_no_logo(driver, config, platform):
    with allure.step('Открытие страницы разработчика с одной игрой'):
        driver.get(config.start_url(url=config.DEVELOPER_URL_ONE_GAME))
        developer_page = DeveloperPage(driver)
    assert developer_page.get_developer_games_count() == 1, 'Ожидалось наличие у разработчика только одной игры'
    developer_page.assert_developer_icon_is_not_present()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_developer_name_for_search_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize(
    'developer_id',
    [64146, 47753, 64440],
    ids=['eng_name', 'special_symbols', 'ru_name'],
)
def test_developer_name_for_search(driver, config, developer_id):
    with allure.step('Определение имени разработчика в зависимости от языка платформы'):
        lang = get_expected_lang(driver)
        developer_name = (
            SEO_DEVELOPERS_NAME[developer_id][LANG_EN] if lang in INT_LANGS else SEO_DEVELOPERS_NAME[developer_id][lang]
        )  # для не ru-локалей делается латинизация имени разработчика
        developer_name_for_search = f'{SEO_DEVELOPER_PAGE_TITLE[lang]}{developer_name}'
    with allure.step(f'Открытие страницы разработчика {developer_name}'):
        url = ServiceURLBuilder(config).add_path_segment(f'developer/{developer_id}').build()
        driver.get(url)
        DeveloperPage(driver)
    with allure.step('Получение данных микроразметки на странице разработчика'):
        data = driver.execute_script("return document.querySelector('script[type=\"application/ld+json\"]').innerText;")
    with allure.step('Проверка наличия имени разработчика в микроразметке'):
        assert developer_name_for_search in data, f'Ожидалось наличие у разработчика {developer_name_for_search}'
