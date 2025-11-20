import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.categories_tags import GAME_CATEGORIES_SEO_URLS, GAME_CATEGORIES_SEO_URLS_DISABLED_JS
from data.games import GAME_1212_APP_ID
from data.langs_domains import DEFAULT_LANGS_WITH_RTL, DEFAULT_LANGS, LANG_RU, LANG_EN
from data.seo_data import (
    PAGE_LOCALE,
    CASUAL_CATEGORY_PAGE_DESCRIPTION,
    ATTENTION_TAG_PAGE_DESCRIPTION,
    TAG_501_ALTERNATE_HREFS,
    SEO_POPULAR_CATEGORY_TITLE_DESC_PAIRS,
    META_HEADER_ON_POPULAR_CATEGORY_PAGE,
)
from data.service_paths import PathKeys
from data.services_config_data import (
    DEFAULT_SERVICE_LIST,
    ServiceNames,
    MAIN_SERVICES,
    INT_SERVICES,
)
from data.testdata import FORBIDDEN_TEXT_SYMBOLS
from data.urls_data import BACKGROUND_IMAGE_URLS
from data.user_agents.bots import BOTS_USER_AGENT, GOOGLEBOT_USER_AGENT_MOBILE
from locators.catalogue_page_locators import (
    CataloguePageLocators,
    PlayhopCataloguePageLocators,
)
from locators.left_menu_page_locators import LeftMenuPageLocators
from locators.main_page_locators import MainPageLocators
from mapping.seo_markup_mapping import (
    test_seo_small_page_has_description_mapping,
    test_utm_labels_in_game_from_catalogue_url_mapping,
    test_check_largest_contentful_paint_mapping,
    test_open_catalogue_page_via_bot_agent_mapping,
    test_check_arcade_category_seo_pages_via_bot_agent_mapping,
    test_check_no_seo_pages_for_small_category_via_bot_agent_mapping,
    test_check_canonical_hrefs_tag_501_by_lang_mapping,
    test_canonical_alternate_hrefs_tag_501_yandex_mapping,
    test_canonical_alternate_hrefs_tag_501_int_services_mapping,
    test_seo_meta_on_popular_category_page_mapping,
    test_hrefs_on_game_card_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.error_pages import ErrorPage
from pages.game_pages import GamePage
from utilities.catalogue.prepare_catalogue import hide_shortcut_popup
from utilities.common.service_configuration import change_tld_paths_configuration
from utilities.common.string_methods import check_symbols_not_in_text, replace_expected_url_path_by_service_config
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import (
    set_user_agent,
    error_with_attach,
    get_expected_url_lang_pairs,
    get_expected_url_lang_pairs_int_services,
    get_expected_lang,
)
from utilities.metrika.request_and_metrika import (
    check_query_params_in_url_and_metrika,
    get_specific_console_log,
)
from utilities.seo.seo_helpers import check_canonical_url_pagination


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('page', ['category', 'tag'])
@allure.description(test_seo_small_page_has_description_mapping)
@allure.severity(severity_level='NORMAL')
def test_seo_small_page_has_description(driver, config, lang, platform, page):
    page_url = {'category': config.EDITORS_CHOICE_URL, 'tag': config.HELLO_KITTY_TAG_URL}
    with allure.step(f'Открытие страницы каталога типа {page}: {page_url[page]}'):
        driver.get(config.start_url(lang=lang, url=page_url[page]))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка отображения заголовка в описании страницы'):
        category_description_title = catalogue_page.get_visible_element(CataloguePageLocators.PAGE_DESCRIPTION_TITLE)
        assert category_description_title.text, 'Найден пустой заголовок страницы в описании'
    with allure.step('Проверка количества блоков описания страницы'):
        description_texts = catalogue_page.find_all_category_description_text()
        assert len(description_texts) > 1, 'Ожидалось больше одного блока в описании страницы'
        for text in description_texts:
            check_symbols_not_in_text(text, FORBIDDEN_TEXT_SYMBOLS)
            assert text, 'Пустое описание страницы'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Категория Популярные: SEO описание содержит кликабельные ссылки на игры')
@allure.severity(severity_level='NORMAL')
def test_seo_popular_description_has_clickable_game_links(driver, config, lang):
    expected_minimum_recommended_games = 1

    with allure.step('Открытие категории "Популярное"'):
        driver.get(config.start_url(lang=lang, url=config.EDITORS_CHOICE_URL))
        hide_shortcut_popup(driver)
        catalogue_page = CataloguePage(driver)
    catalogue_page.scroll_to_bottom()
    with allure.step('Поиск рекомендованных ссылок на игры в описании категории'):
        expected_link_locator = (
            PlayhopCataloguePageLocators.PAGE_DESCRIPTION_TOP_RATED_GAME_LINK
            if config.INT_SERVICE
            else CataloguePageLocators.PAGE_DESCRIPTION_TOP_RATED_GAME_LINK
        )
        recommended_game_links = catalogue_page.get_visible_elements(expected_link_locator)

    with allure.step(f'Проверка, что в описании есть минимум ссылок на игры ({expected_minimum_recommended_games})'):
        actual_game_links_count = len(recommended_game_links)
        assert actual_game_links_count >= expected_minimum_recommended_games, (
            f'Ожидали увидеть допустимый минимум ссылок на игры: {expected_minimum_recommended_games} штук, '
            f'но вместо этого нашли ссылок: {actual_game_links_count} штук'
        )
    with allure.step('Проверка, что клик на каждую ссылку открывает ожидаемую игру'):
        for game_link in recommended_game_links:
            catalogue_page.check_game_link_can_open_by_web_element(game_link)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_utm_labels_in_game_from_catalogue_url_mapping)
@allure.severity(severity_level='NORMAL')
def test_utm_labels_in_game_from_catalogue_url(driver, config):
    utm_parameters = {
        'utm_campaign': 'main',
        'utm_medium': 'yp',
        'utm_term': 'standard',
    }
    with allure.step(f'Открытие страницы каталога с UTM-метками {utm_parameters}'):
        driver.get(config.make_url(config.start_url(), params=utm_parameters))
        catalogue_page = CataloguePage(driver)
    catalogue_page.click_recomended_game()
    catalogue_page.switch_to_window(1)
    GamePage(driver)
    check_query_params_in_url_and_metrika(driver, expected_params=utm_parameters)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('open all categories via bots, check seo description texts')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('game_category', GAME_CATEGORIES_SEO_URLS)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow  # запуск в начале прогона для rate limiter
def test_check_all_seo_description_text_categories_via_bot_agent(driver, config, lang, platform, game_category):
    if platform == 'mobile':
        bots = GOOGLEBOT_USER_AGENT_MOBILE
    elif lang == LANG_RU and platform == 'desktop':
        bots = BOTS_USER_AGENT['YANDEXBOT']
    else:
        bots = BOTS_USER_AGENT['GOOGLEBOT']
    game_category = replace_expected_url_path_by_service_config(driver, game_category)
    set_user_agent(config, driver, bots)
    with allure.step(f'Открываем страницу категории {game_category}'):
        url = ServiceURLBuilder(config).set_lang_query_params(lang=lang).add_path_segment(game_category)
        if lang == 'ar':
            # для RTL проверяем языковую директорию
            url.set_lang_directory(lang)
        driver.get(url.build())
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Проверяем текст заголовка категории {game_category}'):
        title = catalogue_page.get_visible_element(CataloguePageLocators.PAGE_DESCRIPTION_TITLE)
        assert title.text != '', f'Текст заголовка категории {game_category} оказался пуст'
        assert (
            f'{PAGE_LOCALE[lang].lower()}' not in title.text.lower()
        ), 'Текст заголовка категории не должен содержать номер страницы'
    with allure.step(f'Проверяем тексты подзаголовков категории {game_category}'):
        subtitles = catalogue_page.get_visible_elements(CataloguePageLocators.PAGE_DESCRIPTION_SUBTITLE)
        for subtitle in subtitles:
            assert subtitle.text != '', f'Один из текстов подзаголовков категории {game_category} оказался пуст'
    with allure.step(f'Проверяем тексты описаний категории {game_category}'):
        descriptions = catalogue_page.get_visible_elements(CataloguePageLocators.PAGE_DESCRIPTION_TEXT)
        for description in descriptions:
            assert description.text != '', f'Один из текстов описаний категории {game_category} оказался пуст'
        canonical_href = catalogue_page.get_present_element(MainPageLocators.CANONICAL).get_attribute('href')
    check_canonical_url_pagination('yandexbot' not in bots['userAgent'].lower(), 1, canonical_href)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('open all categories via bots, check seo description texts with disabled js')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('game_category', GAME_CATEGORIES_SEO_URLS_DISABLED_JS)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.slow  # запуск в начале прогона для rate limiter
def test_check_all_seo_description_text_categories_via_bot_agent_disable_js(driver, config, lang, game_category):
    bots = BOTS_USER_AGENT['YANDEXBOT'] if lang == LANG_RU else BOTS_USER_AGENT['GOOGLEBOT']
    game_category = replace_expected_url_path_by_service_config(driver, game_category)
    set_user_agent(config, driver, bots)
    with allure.step(f'Открываем страницу категории {game_category}'):
        url = ServiceURLBuilder(config).set_lang_query_params(lang=lang).add_path_segment(game_category).build()
        driver.get(url)
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Проверяем текст заголовка категории {game_category}'):
        title = catalogue_page.get_visible_element(CataloguePageLocators.PAGE_DESCRIPTION_TITLE)
        assert title.text != '', f'Текст заголовка категории {game_category} оказался пуст'
        assert (
            f'{PAGE_LOCALE[lang].lower()}' not in title.text.lower()
        ), 'Текст заголовка категории не должен содержать номер страницы'
    with allure.step(f'Проверяем тексты подзаголовков категории {game_category}'):
        subtitles = catalogue_page.get_visible_elements(CataloguePageLocators.PAGE_DESCRIPTION_SUBTITLE)
        for subtitle in subtitles:
            assert subtitle.text != '', f'Один из текстов подзаголовков категории {game_category} оказался пуст'
    with allure.step(f'Проверяем тексты описаний категории {game_category}'):
        descriptions = catalogue_page.get_visible_elements(CataloguePageLocators.PAGE_DESCRIPTION_TEXT)
        for description in descriptions:
            assert description.text != '', f'Один из текстов описаний категории {game_category} оказался пуст'
        canonical_href = catalogue_page.get_present_element(MainPageLocators.CANONICAL).get_attribute('href')
    check_canonical_url_pagination('yandexbot' not in bots['userAgent'].lower(), 1, canonical_href)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_open_catalogue_page_via_bot_agent_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize(
    'lang, lang_dir, platform, bots',
    [
        ('ru', None, 'desktop', BOTS_USER_AGENT['YANDEXBOT']),
        ('en', None, 'desktop', BOTS_USER_AGENT['GOOGLEBOT']),
        ('en', None, 'desktop', BOTS_USER_AGENT['SEMRUSH']),
        ('ar', 'ar', 'desktop', BOTS_USER_AGENT['GOOGLEBOT']),
        ('de', None, 'desktop', BOTS_USER_AGENT['GOOGLEBOT']),
        ('es', None, 'desktop', BOTS_USER_AGENT['GOOGLEBOT']),
        ('ru', None, 'mobile', GOOGLEBOT_USER_AGENT_MOBILE),
        ('en', None, 'mobile', GOOGLEBOT_USER_AGENT_MOBILE),
        ('ar', 'ar', 'mobile', GOOGLEBOT_USER_AGENT_MOBILE),
        ('de', None, 'mobile', GOOGLEBOT_USER_AGENT_MOBILE),
        ('es', None, 'mobile', GOOGLEBOT_USER_AGENT_MOBILE),
    ],
    ids=[
        'ru_desktop_yandexbot',
        'en_desktop_googlebot',
        'en_desktop_semrush',
        'ar_desktop_googlebot',
        'de_desktop_googlebot',
        'es_desktop_googlebot',
        'ru_mobile_googlebot',
        'en_mobile_googlebot',
        'ar_mobile_googlebot',
        'de_mobile_googlebot',
        'es_mobile_googlebot',
    ],
)
@pytest.mark.slow  # запуск в начале прогона для rate limiter
def test_open_catalogue_page_via_bot_agent(driver, config, lang, lang_dir, bots, platform):
    set_user_agent(config, driver, bots)
    with allure.step('Открываем страницу каталога'):
        catalogue_url = ServiceURLBuilder(config).set_lang_query_params(lang=lang).set_lang_directory(lang_dir).build()
        driver.get(catalogue_url)
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Проверяем наличие страниц пагинации у страницы каталога {catalogue_url}'):
        catalogue_page.get_visible_element(CataloguePageLocators.SEO_PAGINATION)
        seo_page_urls = catalogue_page.get_seo_page_urls()
        for seo_page_url in seo_page_urls:
            with allure.step(f'Проверяем ссылки страниц пагинации у страницы каталога {catalogue_url}'):
                assert '?page=' in seo_page_url, error_with_attach(
                    'Параметра "?page=" не оказалось в ссылке страниц пагинации', seo_page_urls
                )
        canonical_href = catalogue_page.get_present_element(MainPageLocators.CANONICAL).get_attribute('href')
    check_canonical_url_pagination('yandexbot' not in bots['userAgent'].lower(), 1, canonical_href)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('open catalogue page via bots, check seo pagination links with disabled js')
@pytest.mark.skip(reason='Тоггл 1369108 ломает пагинацию для ботов с отключенным JS – GAMES-39421')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('bots', BOTS_USER_AGENT.values())
def test_open_catalogue_page_via_bot_agent_disable_js(driver, config, lang, bots):
    set_user_agent(config, driver, bots)
    with allure.step('Открываем страницу каталога'):
        catalogue_url = ServiceURLBuilder(config).set_lang_query_params(lang=lang).build()
        driver.get(catalogue_url)
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Проверяем наличие страниц пагинации у страницы каталога {catalogue_url}'):
        catalogue_page.get_visible_element(CataloguePageLocators.SEO_PAGINATION)
        seo_page_urls = catalogue_page.get_seo_page_urls()
        for seo_page_url in seo_page_urls:
            with allure.step(f'Проверяем ссылки страниц пагинации у страницы каталога {catalogue_url}'):
                assert 'page=' in seo_page_url, error_with_attach(
                    'Параметра "page=" не оказалось в ссылке страниц пагинации', seo_page_urls
                )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'platform, bots',
    [
        ('desktop', BOTS_USER_AGENT['GOOGLEBOT']),
        ('mobile', GOOGLEBOT_USER_AGENT_MOBILE),
    ],
    ids=['desktop_google_bot', 'mobile_google_bot'],
)
@pytest.mark.parametrize('page', ['category', 'tag'])
@allure.description(test_check_no_seo_pages_for_small_category_via_bot_agent_mapping)
def test_check_no_seo_pages_for_small_category_via_bot_agent(driver, config, bots, platform, page):
    lang = get_expected_lang(driver)
    page_url = {'category': config.EDITORS_CHOICE_URL, 'tag': config.HELLO_KITTY_TAG_URL}
    set_user_agent(config, driver, bots)
    with allure.step(f'Открываем страницу каталога типа {page}: {page_url[page]}'):
        driver.get(ServiceURLBuilder(config, url=page_url[page]).set_lang_query_params(lang=lang).build())
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Проверяем отсутствие страниц пагинации у раздела типа {page} (меньше 54 игр)'):
        catalogue_page.element_invisible(CataloguePageLocators.SEO_PAGINATION)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('open popular category via bots, check no seo pages with disabled js')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('bots', BOTS_USER_AGENT.values())
def test_check_popular_category_no_seo_pages_via_bot_agent_disable_js(driver, config, lang, bots):
    set_user_agent(config, driver, bots)
    with allure.step('Открываем страницу каталога "Популярные"'):
        driver.get(ServiceURLBuilder(config, url=config.EDITORS_CHOICE_URL).set_lang_query_params(lang=lang).build())
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Проверяем, что у категории с малым количеством игр {driver.current_url} нет страниц пагинации'):
        catalogue_page.element_invisible(CataloguePageLocators.SEO_PAGINATION)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_check_arcade_category_seo_pages_via_bot_agent_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'platform, bots',
    [
        ('desktop', BOTS_USER_AGENT['GOOGLEBOT']),
        ('mobile', GOOGLEBOT_USER_AGENT_MOBILE),
    ],
    ids=['desktop_google_bot', 'mobile_google_bot'],
)
def test_check_arcade_category_seo_pages_via_bot_agent(driver, config, lang, platform, bots):
    set_user_agent(config, driver, bots)
    with allure.step('Открываем страницу каталога'):
        driver.get(ServiceURLBuilder(config, url=config.ARCADE_URL).set_lang_query_params(lang=lang).build())
        catalogue_page = CataloguePage(driver)
        with allure.step(f'Проверяем наличие страниц пагинации у категории {driver.current_url}'):
            catalogue_page.get_visible_element(CataloguePageLocators.SEO_PAGINATION)
        seo_page_urls = catalogue_page.get_seo_page_urls()
        for seo_page_url in seo_page_urls:
            with allure.step(f'Проверяем ссылки страниц пагинации у категории {seo_page_url}'):
                assert '?page=' in seo_page_url, error_with_attach(
                    'Параметра "?page=" не оказалось в ссылке страниц пагинации', seo_page_urls
                )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('open arcade category via bots, check seo pages with disabled js')
@pytest.mark.skip(reason='Тоггл 1369108 ломает пагинацию для ботов с отключенным JS – GAMES-39421')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('bots', BOTS_USER_AGENT.values())
def test_check_arcade_category_seo_pages_via_bot_agent_disable_js(driver, config, lang, bots):
    set_user_agent(config, driver, bots)
    with allure.step('Открываем страницу каталога'):
        driver.get(ServiceURLBuilder(config, url=config.ARCADE_URL).set_lang_query_params(lang=lang).build())
        catalogue_page = CataloguePage(driver)
        with allure.step(f'Проверяем наличие страниц пагинации у категории {driver.current_url}'):
            catalogue_page.get_visible_element(CataloguePageLocators.SEO_PAGINATION)
        seo_page_urls = catalogue_page.get_seo_page_urls()
        for seo_page_url in seo_page_urls:
            with allure.step(f'Проверяем ссылки страниц пагинации у категории {seo_page_url}'):
                assert '?page=' in seo_page_url, error_with_attach(
                    'Параметра "?page=" не оказалось в ссылке страниц пагинации', seo_page_urls
                )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Открыть ботом страницу категории с большим значением page')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_check_big_page_category_via_bot_agent(driver, config, lang):
    bots = BOTS_USER_AGENT['YANDEXBOT'] if lang == LANG_RU else BOTS_USER_AGENT['GOOGLEBOT']
    set_user_agent(config, driver, bots)
    with allure.step('Открываем страницу категории new с большим значением page'):
        driver.get(config.start_url(lang=lang, url=config.NEW_CATEGORY, params={'page': 52}))
    with allure.step('Проверяем, что страница каталога открывается с 404 ошибкой'):
        error_page = ErrorPage(driver)
    soft_assert = SoftAsserts()
    error_page.soft_check_404_page(soft_assert)
    soft_assert.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Отсутствие категории "Казино" в меню при параметре маркетинга')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_seo_categories_to_exclude_in_menu(driver, config, lang):
    bots = BOTS_USER_AGENT['YANDEXBOT'] if lang == LANG_RU else BOTS_USER_AGENT['GOOGLEBOT']
    params = {'categories_to_exclude': '135'}
    with allure.step('Открытие страницы каталога под UA бота'):
        set_user_agent(config, driver, bots)
        driver.get(config.start_url(url=config.MAIN_URL, lang=lang, params=params))
        catalogue_page = CataloguePage(driver)
    catalogue_page.expand_all_categories_and_tags()
    with allure.step('Проверка отсутствия категории "Казино"'):
        catalogue_page.element_invisible(LeftMenuPageLocators.CASINO_CATEGORY)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_check_largest_contentful_paint_mapping)
def test_check_largest_contentful_paint(driver, config, platform):
    expected_url_value = BACKGROUND_IMAGE_URLS[driver.games_service][platform]

    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url())
        CataloguePage(driver)
    with allure.step('Выполнение скрипта'):
        driver.execute_script(
            "const observer = new PerformanceObserver((list) => {const entries = list.getEntries(); entries.forEach(("
            "entry) => {console.log('LCP:',entry.url);});}); observer.observe({type:'largest-contentful-paint',"
            "buffered:true});"
        )
    found_log = get_specific_console_log(driver, expected_log='LCP')
    with allure.step(
        'Проверка, что после выполнения скрипта в результатах Largest Contentful Paint (LCP) есть нужный ответ'
    ):
        assert expected_url_value in found_log, error_with_attach(
            f'Не нашли в результатах скрипта url "{expected_url_value}" в значении (см. в аттаче)',
            found_log,
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка описание страницы над футером в категории и теге')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'url, expected_text',
    [('tag/attention_182', ATTENTION_TAG_PAGE_DESCRIPTION), ('category/casual', CASUAL_CATEGORY_PAGE_DESCRIPTION)],
    ids=['tag_page', 'category_page'],
)
def test_check_category_tag_description(driver, config, lang, url, expected_text):
    url = replace_expected_url_path_by_service_config(driver, url)
    with allure.step(f'Открытие страницы {url}'):
        driver.get(
            ServiceURLBuilder(config)
            .add_path_segment(url)
            .add_query_params({'is-robot': 1})
            .set_lang_query_params(lang=lang)
            .build()
        )
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Проверяем текст в description страницы {url}'):
        page_description = catalogue_page.get_visible_element(CataloguePageLocators.PAGE_DESCRIPTION).text
        expected_description = expected_text[driver.games_service][lang]
        assert all(x in page_description for x in expected_description), error_with_attach(
            'Не совпало описание раздела на странице! (см. аттач)', expected_description, page_description
        )


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_canonical_alternate_hrefs_tag_501_yandex_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize(
    'actual_tld, expected_domain, lang, lang_dir',
    [
        ('com', 'com', 'en', None),
        ('kz', 'kz', 'kk', None),
        ('com', 'com.tr', 'tr', 'tr'),
    ],
)
def test_canonical_alternate_hrefs_tag_501_yandex(driver, config, lang, actual_tld, expected_domain, lang_dir):
    default_service_tag_path = driver.service_config.domain_paths_mapping[PathKeys.DEFAULT].tag
    url = (
        ServiceURLBuilder(config)
        .add_path_segment(f'{default_service_tag_path}/501')
        .set_tld(actual_tld)
        .set_lang_directory(lang_dir)
        .build()
    )
    with allure.step(f'Открытие страницу {url}'):
        driver.get(url)
        catalogue_page = CataloguePage(driver)
    with allure.step('Формируем ожидаемую ссылку'):
        expected_url_to_check = (
            ServiceURLBuilder(config)
            .add_path_segment(f'{driver.service_config.paths.tag}/{TAG_501_ALTERNATE_HREFS[lang]}')
            .set_tld(expected_domain)
            .remove_all_query_params()
            .build()
        )
    catalogue_page.check_link_href(expected_url_to_check, MainPageLocators.CANONICAL)
    expected_urls_to_check = get_expected_url_lang_pairs(config, lang, expected_domain)
    catalogue_page.check_alternate_hrefs(expected_urls_to_check, default_service_tag_path, TAG_501_ALTERNATE_HREFS)


@pytest.mark.applicable_services(*INT_SERVICES)
@allure.description(test_canonical_alternate_hrefs_tag_501_int_services_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize(
    'lang, url_params',
    [
        ('en', {'custom_tld': 'com'}),
        ('tr', {'lang_dir': 'tr'}),
        ('de', {}),
        ('es', {}),
    ],
    ids=['en-com_tld', 'tr-lang_dir_to_tld', 'de', 'es'],
)
def test_canonical_alternate_hrefs_tag_501_int_services(driver, config, lang, url_params):
    initial_tag_path = f'{driver.service_config.paths.tag}/501'
    url = ServiceURLBuilder(config).add_path_segment(initial_tag_path)
    if url_params.get('lang_dir'):
        url.set_lang_directory(url_params.get('lang_dir'))
    if url_params.get('custom_tld'):
        url.set_tld(url_params.get('custom_tld'))
    url = url.build()

    with allure.step(f'Открытие страницы {url}'):
        driver.get(url)
        catalogue_page = CataloguePage(driver)
    with allure.step('Формируем ожидаемую ссылку'):
        expected_url_to_check = url.replace(
            initial_tag_path, f'{driver.service_config.paths.tag}/{TAG_501_ALTERNATE_HREFS[lang]}'
        )
        expected_url_to_check = ServiceURLBuilder(config, url=expected_url_to_check).remove_all_query_params().build()

    catalogue_page.check_link_href(expected_url_to_check, MainPageLocators.CANONICAL)
    expected_urls_to_check = get_expected_url_lang_pairs_int_services(driver, config)
    catalogue_page.check_alternate_hrefs(
        expected_urls_to_check, config.service_config.paths.tag, TAG_501_ALTERNATE_HREFS
    )


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_check_canonical_hrefs_tag_501_by_lang_mapping)
@allure.severity(severity_level='NORMAL')
def test_check_canonical_hrefs_tag_501_by_lang(driver, config):
    initial_url = (
        ServiceURLBuilder(config)
        .add_path_segment(f'{driver.service_config.paths.tag}/501')
        .set_lang_query_params('tr')
        .build()
    )
    is_yandex = driver.games_service == ServiceNames.YANDEX
    if is_yandex:
        driver.service_config = change_tld_paths_configuration(driver.service_config, PathKeys.COM_TR)
    expected_lang_path = '' if is_yandex else 'tr'
    expected_domain = 'com.tr' if is_yandex else driver.service_config.main_international_tld
    with allure.step('Открытие страницу каталога с lang=tr'):
        driver.get(initial_url)
        catalogue_page = CataloguePage(driver)
    with allure.step('Формируем ожидаемую ссылку'):
        expected_url_to_check = (
            ServiceURLBuilder(config)
            .add_path_segment(f'{driver.service_config.paths.tag}/{TAG_501_ALTERNATE_HREFS[LANG_EN]}')
            .set_tld(expected_domain)
            .remove_all_query_params()
        )
        if not is_yandex:
            expected_url_to_check.set_lang_directory(expected_lang_path)
        expected_url_to_check = expected_url_to_check.build()
    catalogue_page.check_link_href(expected_url_to_check, MainPageLocators.CANONICAL)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize(
    'bot_ua',
    [
        'SemrushBot',
        'SiteAuditBot',
        'SemrushBot-BA',
        'SemrushBot-SI',
        'SemrushBot-SWA',
        'SplitSignalBot',
        'SemrushBot-OCOB',
    ],
)
@allure.description('Открытие робот-версии каталога для ботов Semrush')
@allure.severity(severity_level='CRITICAL')
def test_seo_semrush_bots_catalogue(driver, config, bot_ua):
    user_agent = {'userAgent': bot_ua}
    set_user_agent(config, driver, user_agent)
    with allure.step('Открытие страницы каталога под UA бота Semrush'):
        driver.get(config.start_url(url=config.MAIN_URL))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверяем наличие страниц пагинации для бота Semrush'):
        catalogue_page.get_visible_element(CataloguePageLocators.SEO_PAGINATION)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_seo_meta_on_popular_category_page_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
def test_seo_meta_on_popular_category_page(driver, config, lang):
    actual_header_locator = CataloguePageLocators.FEED_SECTION_NAME
    expected_header = META_HEADER_ON_POPULAR_CATEGORY_PAGE[driver.games_service][lang]
    expected_title, expected_description = SEO_POPULAR_CATEGORY_TITLE_DESC_PAIRS[driver.games_service][lang]
    with allure.step('Открытие хабовой страницы категорий'):
        driver.get(config.start_url(url=config.EDITORS_CHOICE_URL, lang=lang))
        catalogue_page = CataloguePage(driver)
    catalogue_page.check_seo_text_for_robot(
        actual_header_locator, expected_header, expected_title, expected_description
    )
    seo_title_tag = driver.title
    assert seo_title_tag == expected_title, 'Актуальное значение title (<title>) и ожидаемое различаются!'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_hrefs_on_game_card_mapping)
@allure.severity(severity_level='CRITICAL')
def test_hrefs_on_game_card(driver, config):
    expected_href = ServiceURLBuilder(config).remove_all_query_params().set_game_path(GAME_1212_APP_ID).build()
    with allure.step('Открытие страницы каталога'):
        driver.get(ServiceURLBuilder(config).add_query_params({'game-id': GAME_1212_APP_ID}).build())
        catalogue_page = CataloguePage(driver)
    catalogue_page.check_link_href(expected_href, CataloguePageLocators.GAME_CARD_GRAPHIC_URL)
