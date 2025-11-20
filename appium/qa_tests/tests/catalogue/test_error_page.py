import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import get_expected_lang
from utilities.common.string_methods import replace_expected_url_path_by_service_config
from data.langs_domains import DEFAULT_LANGS_WITH_RTL, DEFAULT_LANGS
from utilities.common.skip_testing_entity import skip_some_pages_for_distrib_services, skip_test_for_old_browsers
from data.games import DELETED_APP_ID_404, EXAMPLE_GAME_ALL_LANGS
from data.page_elements import ERROR_404_PAGE_TEXTS
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames, DISTRIB_SERVICES, MAIN_SERVICES
from locators.catalogue_page_locators import CataloguePageLocators
from locators.error_page_locators import ErrorPageLocators
from locators.main_page_locators import MainPageLocators
from data.error_page_data import TOP_GAMES_TAG_URLS
from mapping.catalogue.error_page_mapping import (
    test_404_page_mapping,
    test_404_page_top_games_mapping,
    test_404_page_similar_games_mapping,
    test_404_by_deleted_game_mapping,
    test_404_page_after_auth_mapping,
    test_elements_present_on_error_pages_mapping,
    test_400_error_search_page_mapping,
    test_404_page_open_game_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.error_pages import ErrorPage
from pages.game_pages import GamePage
from utilities.login.login_user import login_user, click_login_button


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'url_path, url_query_param',
    [
        ('app/167734', None),
        ('app/123123123', None),
        ('dsadsa3', None),
        ('tag/hh_999', None),
        ('category/meonlyme', None),
        ('developer', {'name': 'nosdfnosif'}),
        ('search', {'app': '0'}),
    ],
    ids=[
        'deleted_game',
        'non_existent_game',
        'non_existent_page',
        'non_existent_tag',
        'non_existent_category',
        'non_existent_developer',
        'non_existent_search_page',
    ],
)
@allure.description(test_elements_present_on_error_pages_mapping)
@allure.severity(severity_level='NORMAL')
def test_elements_present_on_error_pages(driver, lang, url_path, platform, config, url_query_param):
    expected_path = replace_expected_url_path_by_service_config(driver, url_path)
    url = (
        ServiceURLBuilder(config)
        .add_path_segment(expected_path)
        .set_lang_query_params(lang)
        .add_query_params(url_query_param)
        .build()
    )
    with allure.step('Открываем страницу с ошибкой'):
        driver.get(url)
    with allure.step('Проверяем что отображаются основные элементы страницы ошибки + хедер, футер, сайдбар'):
        error_page = ErrorPage(driver)
        soft_assert = SoftAsserts()
        error_page.soft_check_header_elements(soft_assert)
        error_page.soft_check_sidebar(soft_assert)
        error_page.soft_check_404_page(soft_assert)
        error_page.soft_check_footer(soft_assert)
        soft_assert.assert_all()


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_404_page_mapping)
@allure.severity(severity_level='NORMAL')
def test_404_page(driver, config, lang, platform):
    error_page_texts = ERROR_404_PAGE_TEXTS[lang]
    with allure.step('Переходим на несуществующую страницу'):
        driver.get(config.start_url(lang, url=config.URL_404))
        error_page = ErrorPage(driver)
    with allure.step('Проверяем текст Заголовка, описания ошибки и заголовок блока с каруселью'):
        soft = SoftAsserts()
        soft.assert_true(
            error_page_texts[0] in error_page.get_visible_element(ErrorPageLocators.TITLE).text,
            f'Не получили ожидаемый заголовок 404 страницы: "{error_page.get_visible_element(ErrorPageLocators.TITLE).text}"',
        )
        soft.assert_true(
            error_page_texts[1] in error_page.get_visible_element(ErrorPageLocators.DESCRIPTION).text,
            f'Не получили ожидаемое описание 404 страницы: "{error_page.get_visible_element(ErrorPageLocators.DESCRIPTION).text}"',
        )
        soft.assert_true(
            error_page_texts[3] in error_page.get_visible_element(ErrorPageLocators.FEED_HEADER).text,
            f'Не получили ожидаемый заголовок блока на 404 странице: "{error_page.get_visible_element(ErrorPageLocators.FEED_HEADER).text}"',
        )
        soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_404_page_top_games_mapping)
@allure.severity(severity_level='NORMAL')
def test_404_page_top_games(driver, config, lang, platform):
    with allure.step('Переходим на несуществующую страницу'):
        driver.get(config.start_url(lang, url=config.URL_404))
        error_page = ErrorPage(driver)
    error_page.check_top_games_block(lang=lang)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка перехода в категорию Топ-игры со страницы 404')
@allure.severity(severity_level='NORMAL')
def test_404_page_top_games_feed_header_click(driver, config, lang, platform):
    expected_url = TOP_GAMES_TAG_URLS[lang]
    with allure.step('Переходим на несуществующую страницу'):
        driver.get(config.start_url(lang, url=config.URL_404))
        error_page = ErrorPage(driver)
    with allure.step('Проверяем, что по клику на тайтл "Топ-игры" - перешли на тег "Топ-игры"'):
        error_page.get_visible_element(ErrorPageLocators.FEED_HEADER).click()
        error_page.wait_string_in_url(expected_url)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('name', ['arcade', 'editors_choice', 'tag', 'header_logo', 'all_games'])
@allure.description('Проверка перехода на страницы каталога из 404 страницы')
@allure.severity(severity_level='NORMAL')
def test_404_page_click(driver, config, name):
    lang = get_expected_lang(driver)
    skip_some_pages_for_distrib_services(driver, name)
    with allure.step('Инициализация страницы 404'):
        driver.get(config.start_url(lang=lang, url=config.URL_404))
        error_page = ErrorPage(driver)
    error_page.open_sidebar_if_needed()
    catalogue_page = error_page.change_catalogue_page(new_page=name)
    with allure.step('Проверка, что после перехода страница каталога не пустая'):
        catalogue_page.scroll_screens(2)
        catalogue_page.get_visible_element(CataloguePageLocators.FEED_GROUP, 10)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка страницы 404 для ru-домена с языковой директорией')
@allure.severity(severity_level='NORMAL')
def test_404_deleted_lang(driver, config, platform):
    # Тест только для Яндекса, так как на международных сервисах языковые поддиректории доступны
    with allure.step('Открываем каталог с удаленной языковой директорией fr'):
        driver.get(ServiceURLBuilder(config).set_lang_directory('fr').build())
    with allure.step('Проверяем, что оказались на странице 404'):
        ErrorPage(driver)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_404_by_deleted_game_mapping)
@allure.severity(severity_level='NORMAL')
def test_404_by_deleted_game(driver, config, lang):
    with allure.step('Инициализация страницы 404'):
        driver.get(config.start_url(lang=lang, game_id=DELETED_APP_ID_404))
        error_page = ErrorPage(driver)
    error_page.check_restricted_404_page_components(lang)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: applicable only in proxy_module_tests.py
@pytest.mark.parametrize('lang', ['ru'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_404_page_similar_games_mapping)
@allure.severity(severity_level='NORMAL')
def test_404_page_similar_games(driver, config, lang, platform, opened_restricted_game):
    opened_restricted_game.check_top_games_block(lang=lang)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Отсутствие страницы категории "Казино" при параметре маркетинга')
@allure.severity(severity_level='CRITICAL')
def test_categories_to_exclude_by_direct_link(driver, config, lang, platform):
    params = {'categories_to_exclude': '135'}
    error_texts = ERROR_404_PAGE_TEXTS[lang]
    with allure.step('Открытие заблокированной страницы категории "Казино"'):
        driver.get(config.start_url(url=config.CASINO_URL, lang=lang, params=params))
    with allure.step('Проверка отображения 404 страницы'):
        error_page = ErrorPage(driver)
        assert (
            error_texts[0] in error_page.get_visible_element(ErrorPageLocators.TITLE).text
        ), 'Не нашли тайтл 404 страницы'
        assert (
            error_texts[1] in error_page.get_visible_element(ErrorPageLocators.DESCRIPTION).text
        ), 'Не нашли описание 404 страницы'
        assert (
            error_texts[3] in error_page.get_visible_element(ErrorPageLocators.FEED_HEADER).text
        ), 'Не нашли заголовок блока Популярные'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.description(test_404_page_after_auth_mapping)
@allure.severity(severity_level='NORMAL')
def test_404_page_after_auth(driver, config, lang, platform):
    with allure.step('Открытие 404 страницы'):
        driver.get(config.start_url(lang, url=config.URL_404))
        error_page = ErrorPage(driver)
        click_login_button(error_page)
    login_user(driver, lang, full=True)
    with allure.step('Возвращение на 404 страницу с аватаром пользователя вместо кнопки "Войти"'):
        ErrorPage(driver)
        error_page.get_visible_element(CataloguePageLocators.HEADER_USER_PIC)
        error_page.element_invisible(MainPageLocators.LOGIN_BUTTON)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_400_error_search_page_mapping)
@allure.severity(severity_level='NORMAL')
def test_400_error_search_page(driver, config, lang, platform):
    skip_test_for_old_browsers(driver, message='Избыточная проверка на старых браузерах')  # и флаки с ошибкой 200

    driver.get(config.start_url(lang, url=config.SEARCH_URL, params={'query': 'x'}))
    catalogue_page = CataloguePage(driver)
    catalogue_page.wait_url_does_not_include('/search')
    catalogue_page.wait_string_in_url(config.start_url(lang))
    catalogue_page.search_games(EXAMPLE_GAME_ALL_LANGS)
    catalogue_page.search_results = catalogue_page.get_search_feed_cards()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_404_page_open_game_mapping)
@allure.severity(severity_level='NORMAL')
def test_404_page_open_game(driver, config, platform):
    lang = get_expected_lang(driver)
    with allure.step('Переходим на несуществующую страницу'):
        driver.get(config.start_url(lang, url=config.URL_404))
        error_page = ErrorPage(driver)
    with allure.step('Открываем игру из блока "Топ-игры"'):
        cards = error_page.get_game_cards()
        current_window = error_page.get_current_windows()
        cards[10].click()  # Взял 10ую позицию, так как на первых показывается промо игра, а у нее другая ютмка
        error_page.new_window_opened(current_window)
    with allure.step('Переключаемся на страницу игры и проверяем UTM-метку'):
        error_page.switch_to_window(-1)
        game_page = GamePage(driver)
        game_page.wait_string_in_url('utm_source=error-page')


@pytest.mark.applicable_services(*MAIN_SERVICES)  # на 20ке плохо подбираются промо в топ-играх
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Открытие промо игры со страницы 404')
@allure.severity(severity_level='NORMAL')
def test_404_page_open_game_with_promo(driver, config, platform):
    lang = get_expected_lang(driver)
    with allure.step('Переходим на несуществующую страницу'):
        driver.get(config.start_url(lang, url=config.URL_404))
        error_page = ErrorPage(driver)
    with allure.step('Открываем игру из блока "Топ-игры"'):
        current_window = error_page.get_current_windows()
        error_page.get_game_with_promo_badge_with_retries().click()
        error_page.new_window_opened(current_window)
    with allure.step('Переключаемся на страницу игры и проверяем UTM-метку'):
        error_page.switch_to_window(-1)
        game_page = GamePage(driver)
        game_page.wait_string_in_url('utm_source=game_promo_catalog')
