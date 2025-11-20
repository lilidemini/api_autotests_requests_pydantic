import allure
import pytest

from utilities.common.url_builder import ServiceURLBuilder
from data.games import GAME_1212_APP_ID
from data.langs_domains import DEFAULT_LANGS, LANG_RU, LANG_EN
from data.seo_data import (
    PAGE_LOCALE,
    PAGINATION_CATEGORIES,
    SEO_ARCADE_PAGINATION_TITLE_DESC_PAIRS,
    SEO_CATEGORIES_TRANSLATIONS,
)
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames
from data.user_agents.bots import BOTS_USER_AGENT
from locators.catalogue_page_locators import CataloguePageLocators
from locators.main_page_locators import MainPageLocators
from mapping.seo_pagination_mapping import (
    test_seo_no_pagination_on_app_page_mapping,
    test_seo_no_false_pagination_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage
from pages.error_pages import ErrorPage
from utilities.common.string_methods import replace_expected_url_path_by_service_config
from utilities.common.utils import set_user_agent, get_expected_lang
from utilities.seo.seo_helpers import check_canonical_url_pagination, skip_yandexbot_for_not_kubr_lang
from utilities.catalogue.utils import open_catalogue_page_by_place, get_expected_url_by_places


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Отсутствие пагинации для пользователей при скролле и соответствие SEO-тегов')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('path', PAGINATION_CATEGORIES + [''])
def test_no_pagination_for_users(driver, config, platform, path):
    lang = LANG_RU if driver.games_service == ServiceNames.YANDEX else LANG_EN
    page_word = PAGE_LOCALE[lang].lower()
    path = replace_expected_url_path_by_service_config(driver, path)
    with allure.step('Открываем страницу каталога обычным пользователем'):
        driver.get(ServiceURLBuilder(config).add_path_segment(path).build())
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_for_complete_page_load()
    with allure.step('Медленно скроллим несколько экранов и проверяем, что пагинация отсутствует'):
        catalogue_page.slow_scroll_screens()
        canonical_href = catalogue_page.get_present_element(MainPageLocators.CANONICAL, timeout=6).get_attribute('href')
        check_canonical_url_pagination(False, '', canonical_href)
    title, description = catalogue_page.get_seo_meta_values()
    with allure.step('Проверяем отсутствие seo-тегов для пагинации'):
        assert page_word not in description.lower(), f'meta description страницы не должен содержать "{page_word}"'
        assert page_word not in title.lower(), f'title страницы не должен содержать "{page_word}"'
        if path in PAGINATION_CATEGORIES:
            h1_title = catalogue_page.get_visible_element(CataloguePageLocators.PAGE_DESCRIPTION_TITLE).text
            assert page_word not in h1_title.lower(), f'Заголовок H1 страницы не должен содержать "{page_word}"'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка SEO-тега canonical url при пагинации для роботов')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('path', PAGINATION_CATEGORIES)
@pytest.mark.parametrize(
    'bot_ua',
    [BOTS_USER_AGENT['GOOGLEBOT'], BOTS_USER_AGENT['YANDEXBOT'], BOTS_USER_AGENT['SEMRUSH'], None],
    ids=['googlebot', 'yandexbot', 'semrushbot', 'normal_user'],
)
@pytest.mark.parametrize('page_num', [1, 2])
def test_seo_canonical_url(driver, config, path, bot_ua, page_num):
    path = replace_expected_url_path_by_service_config(driver, path)
    if bot_ua:
        set_user_agent(config, driver, bot_ua)

    with allure.step(f'Открываем каталог "{path}" на странице {page_num}'):
        driver.get(
            ServiceURLBuilder(config)
            .remove_all_query_params()  # TODO удалить после фикса GAMES-39734 - GAMESAUTOMATION-1977
            .add_path_segment(path)
            .add_query_params(page=page_num)
            .build()
        )
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Проверяем canonical URL для страницы {page_num}'):
        canonical_href = catalogue_page.get_present_element(MainPageLocators.CANONICAL).get_attribute('href')
        is_page_expected = True if not bot_ua else 'yandexbot' not in bot_ua['userAgent'].lower()
        check_canonical_url_pagination(is_page_expected=is_page_expected, page_num=page_num, canonical=canonical_href)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка SEO мета-тегов при пагинации для роботов')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('bot_ua', BOTS_USER_AGENT.values())
@pytest.mark.parametrize('path', PAGINATION_CATEGORIES)
def test_meta_tags_pagination(driver, config, lang, bot_ua, path):
    skip_yandexbot_for_not_kubr_lang(lang, bot_ua)

    page_num = 2
    category_word = SEO_CATEGORIES_TRANSLATIONS[path][driver.games_service][lang]
    expected_title, expected_description = SEO_ARCADE_PAGINATION_TITLE_DESC_PAIRS[driver.games_service][lang]
    expected_title = expected_title.format(page_name=category_word, num=page_num)
    expected_description = expected_description.format(page_name=category_word, num=page_num)

    set_user_agent(config, driver, bot_ua)
    path = replace_expected_url_path_by_service_config(driver, path)
    with allure.step(f'Открываем каталог "{path}" на странице {page_num}'):
        driver.get(
            ServiceURLBuilder(config)
            .remove_all_query_params()  # TODO удалить после фикса GAMES-39734 - GAMESAUTOMATION-1977
            .add_path_segment(path)
            .set_lang_query_params(lang=lang)
            .add_query_params(page=page_num)
            .build()
        )
        catalogue_page = CataloguePage(driver)
    title, description = catalogue_page.get_seo_meta_values()
    with allure.step(f'Проверяем наличие SEO мета тегов для страницы пагинации {page_num}'):
        assert title == expected_title, 'Текст в meta title не совпал с ожидаемым'
        assert description == expected_description, 'Текст в meta description не совпал с ожидаемым'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка SEO тегов H1 в блоке описания категории при пагинации для роботов')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('bot_ua', BOTS_USER_AGENT.values())
@pytest.mark.parametrize('path', PAGINATION_CATEGORIES)
def test_seo_category_header_pagination(driver, config, lang, bot_ua, path):
    skip_yandexbot_for_not_kubr_lang(lang, bot_ua)
    path = replace_expected_url_path_by_service_config(driver, path)
    set_user_agent(config, driver, bot_ua)
    page_num = 2
    page_word = PAGE_LOCALE[lang]

    with allure.step(f'Открываем каталог "{path}" на странице {page_num}'):
        driver.get(
            ServiceURLBuilder(config)
            .remove_all_query_params()  # TODO удалить после фикса GAMES-39734 - GAMESAUTOMATION-1977
            .add_path_segment(path)
            .set_lang_query_params(lang=lang)
            .add_query_params(page=page_num)
            .build()
        )
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Проверяем содержание блока-описания для страницы пагинации {page_num}'):
        h1_in_header = catalogue_page.get_visible_element(CataloguePageLocators.FEED_CATEGORY_HEADER_TITLE).text
        h1_in_description = catalogue_page.get_visible_element(CataloguePageLocators.PAGE_DESCRIPTION_TITLE).text

        assert h1_in_header in h1_in_description, 'Название категорий должно совпадать в заголовке фида и в описании'
        assert h1_in_description.endswith(
            f' — {page_word} {page_num}'
        ), 'Текст заголовка в описании не совпал с ожидаемым'
        assert (
            len(catalogue_page.get_visible_elements(CataloguePageLocators.PAGE_DESCRIPTION)) == 1
        ), 'В описании должен быть только заголовок!'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Изменение SEO тегов пагинации при переходе в другую категорию без полной перезагрузки страницы')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('bot_ua', BOTS_USER_AGENT.values())
def test_seo_pagination_transitions(driver, config, lang, bot_ua):
    skip_yandexbot_for_not_kubr_lang(lang, bot_ua)
    set_user_agent(config, driver, bot_ua)
    page_num = 2
    page_word = PAGE_LOCALE[lang].lower()
    category_path = f'{driver.service_config.paths.category}/arcade'

    with allure.step(f'Открываем страницу {page_num} каталога "{category_path}"'):
        driver.get(
            ServiceURLBuilder(config)
            .add_path_segment(category_path)
            .set_lang_query_params(lang=lang)
            .add_query_params(page=page_num)
            .build()
        )
        catalogue_page = CataloguePage(driver)
    title_old, description_old = catalogue_page.get_seo_meta_values()
    with allure.step('Запоминаем значения тегов'):
        h1_in_description_old = catalogue_page.get_visible_element(
            CataloguePageLocators.PAGE_DESCRIPTION_TITLE, timeout=10
        ).text
        canonical_href_old = catalogue_page.get_present_element(MainPageLocators.CANONICAL).get_attribute('href')
    catalogue_page.open_random_category()
    title_new, description_new = catalogue_page.get_seo_meta_values()
    with allure.step('Проверяем, что значения тегов изменились'):
        h1_in_description_new = catalogue_page.get_visible_element(CataloguePageLocators.PAGE_DESCRIPTION_TITLE).text
        canonical_href_new = catalogue_page.get_present_element(MainPageLocators.CANONICAL).get_attribute('href')

        assert (
            title_old != title_new and page_word not in title_new.lower()
        ), 'meta title после перехода в категорию не должен содержать номер страницы'
        assert (
            description_old != description_new and page_word not in description_new.lower()
        ), 'meta description после перехода в категорию не должен содержать номер страницы'
        assert (
            h1_in_description_old != h1_in_description_new and page_word not in h1_in_description_new.lower()
        ), 'H1 в описании после перехода в категорию не должен содержать номер страницы'
        assert (
            canonical_href_old != canonical_href_new and '?page=' not in canonical_href_new
        ), 'canonical url не должен содержать параметр пагинации'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_seo_no_pagination_on_app_page_mapping)
@allure.severity(severity_level='CRITICAL')
def test_seo_no_pagination_on_app_page(driver, config):
    main_url = config.MAIN_URL_COM
    set_user_agent(config, driver, BOTS_USER_AGENT['GOOGLEBOT'])
    with allure.step('Открытие игры'):
        driver.get(
            ServiceURLBuilder(config, url=main_url)
            .set_lang_directory('ar')
            .set_game_path(GAME_1212_APP_ID)
            .add_query_params(draft=True)
            .build()
        )
        game_page = GamePage(driver)
    with allure.step('Проверка отсутствия страниц пагинации'):
        game_page.element_invisible(CataloguePageLocators.SEO_PAGINATION_PAGE)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_seo_no_false_pagination_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('place', ['category_feed', 'tag_feed', 'promo_page'])
def test_seo_no_false_pagination(driver, config, place):
    if place == 'promo_page' and driver.games_service == ServiceNames.PLAYHOP:
        pytest.skip('На Playhop нет промо-страницы')
    lang = get_expected_lang(driver)
    params = {'page': 150}
    expected_url = get_expected_url_by_places(config, place, lang=lang, params=params)
    set_user_agent(config, driver, BOTS_USER_AGENT['GOOGLEBOT'])
    catalogue_page = open_catalogue_page_by_place(driver, config, place, lang=lang, params=None)
    with allure.step('Проверяем, что пагинация отображается'):
        catalogue_page.get_visible_element(CataloguePageLocators.SEO_PAGINATION_PAGE)
    catalogue_page = open_catalogue_page_by_place(driver, config, place, lang=lang, params=params)
    with allure.step('Проверяем, что получили страницу ошибки 404'):
        catalogue_page.wait_url_equal_expected(expected_url)
        ErrorPage(driver)
