import re

import allure
import pytest

from data.langs_domains import DEFAULT_LANGS, LANG_RU
from data.metrics_const import DOMAIN_FONTS
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames, MAIN_SERVICES, DISTRIB_SERVICES
from data.urls_data import BACKGROUND_IMAGE_URLS
from locators.catalogue_page_locators import CataloguePageLocators
from locators.left_menu_page_locators import LeftMenuPageLocators
from mapping.metrika.catalogue_mapping import (
    test_metrika_tag_click_mapping,
    test_metrika_show_catalogue_mapping,
    test_mobile_metrika_catalogue_open_game_click_events_mapping,
    test_metrika_catalogue_clck_click_to_domain_mapping,
    test_metrika_categories_click_mapping,
    test_metrika_get_background_image_using_early_hints_mapping,
    test_metrika_categories_click_hub_page_mapping,
)
from pages.base_pages import BasePage
from pages.catalogue.catalogue_pages import CataloguePage
from pages.promo_pages import PromosPage
from utilities.catalogue.prepare_catalogue import hide_shortcut_popup
from utilities.catalogue.utils import get_lang_for_domain
from utilities.common.skip_testing_entity import skip_test_by_env
from utilities.common.utils import get_category_name_from_url, insert_data_into_locator, get_expected_lang
from utilities.metrika.request_and_metrika import (
    wait_metrika_request_sent,
    metrika_multiple_objects_click,
    get_log_by_regex,
    get_console_logs,
    get_specific_console_log,
    check_multiple_logs_by_regex,
    check_event_fields,
)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_tag_click_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_metrika_tag_click(driver, lang, config):
    with allure.step('Открытие страницы разработчика'):
        driver.get(config.start_url(lang, url=config.DEVELOPER_URL))
        developer_page = BasePage(driver)
    developer_page.open_sidebar_if_needed()
    with allure.step('Клик на тег'):
        tag = developer_page.get_visible_element(LeftMenuPageLocators.TAG_CLICKABLE, 15)
        developer_page.scroll_to_click(tag)
    wait_metrika_request_sent(driver, 'tag_click')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_categories_click_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_metrika_categories_click(driver, config, lang, platform):
    with allure.step('Открытие каталога'):
        driver.get(config.start_url(lang=lang))
        hide_shortcut_popup(driver)
        catalogue_page = CataloguePage(driver)
    catalogue_page.open_random_category()
    wait_metrika_request_sent(driver, 'category_click')


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_metrika_categories_click_hub_page_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_metrika_categories_click_hub_page(driver, config, lang, platform):
    with allure.step('Открытие каталога'):
        driver.get(config.start_url(url=config.HUB_CATEGORY_PAGE_URL))
        hide_shortcut_popup(driver)
        catalogue_page = CataloguePage(driver)
    catalogue_page.open_random_category_hub_page()
    wait_metrika_request_sent(driver, 'category_click')


@allure.description('Отправка метрики "promo_card_click"')
@allure.severity(severity_level='NORMAL')
@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip нет промо
def test_metrika_promo_card_click(driver, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    with allure.step('Клик на промо категорию'):
        promo_category = catalogue_page.get_element_from_sidebar(LeftMenuPageLocators.PROMOS_CATEGORY)
        promo_category.click()
        promo_page = PromosPage(driver)
    promo_cards = promo_page.get_promo_cards_elements()
    metrika_multiple_objects_click(driver, promo_cards, 'promo_card_click')


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_show_catalogue_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_show_catalogue(driver, lang, config, platform):
    expected_pattern = r'type=show(?=.*/item=game)'
    # Про positive lookahead проверки в регулярках можно почитать в комментарии к тесту test_mobile_metrika_catalogue_open_game_click_events
    fields_to_check = [
        'app_id',
        'block',
        'block_index',
        'card',
        'col',
        'item',
        'page',
        'wrapper',
        'request_id',
    ]
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang, metrika_debug=True))
        CataloguePage(driver)
    check_event_fields(driver, expected_pattern, fields_to_check)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_mobile_metrika_catalogue_open_game_click_events_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
def test_mobile_metrika_catalogue_open_game_click_events(driver, config, lang):
    """В этом тесте используется прием регулярок positive lookahead.
    Его суть в том, что сначала в регулярке проверяется наличие обязательной строки (у нас это type=click),
    затем уже проверяется, что где-то после, в любом месте исследуемой строки есть и другие обозначенные поля.
    В такой проверке наличие всех искомых полей в исследуемой строке строго обязательно (иначе тест упадет),
    неважен только их порядок"""

    expected_pattern = (
        r'type=click' r'(?=.*/block=suggested)' r'(?=.*/item=game)' r'(?=.*/app_id=\d+)' r'(?=.*/elem=card)'
    )
    with allure.step('Открытие каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
        suggested_feed_block = catalogue_page.get_visible_element(CataloguePageLocators.FEED_BLOCK_SUGGESTED)
    with allure.step('Клик на первую доступную игру из блока Рекомендованных'):
        game_card = catalogue_page.get_game_cards(feed_block=suggested_feed_block)[0]
        game_card.click()
    with allure.step(f'Переключение обратно в каталог и поиск лога с событием {expected_pattern}'):
        catalogue_page.switch_to_window(0)
        assert get_log_by_regex(
            driver, post_data_pattern=expected_pattern
        ), f'Событие {expected_pattern} должно отправляться при клике на карточку игры'


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Tests clid metrika request sending if clid is in URL')
@allure.severity(severity_level='CRITICAL')
def test_metrika_clid(driver, lang, config, platform):
    metrika_event = 'clid'
    with allure.step('Открытие страницы каталога c параметром clid'):
        driver.get(config.make_url(config.MAIN_URL, params={'clid': 12345}, lang=lang))
    wait_metrika_request_sent(driver, in_url=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', ['ru', 'com', 'com.tr', 'kz', 'de', 'es'])
@allure.description(test_metrika_catalogue_clck_click_to_domain_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_catalogue_clck_click_to_domain(driver, lang, config):
    expected_tld, expected_lang = get_lang_for_domain(lang, config.INT_SERVICE)
    with allure.step('Открытие страницы каталога'):
        driver.get(config.make_url(config.MAIN_URL, custom_tld=expected_tld, lang=expected_lang))
        CataloguePage(driver)
    if config.INT_SERVICE:
        expected_tld = driver.service_config.main_international_tld
    wait_metrika_request_sent(driver, in_url=f'https://{driver.games_service}.{expected_tld}/clck/click')


@pytest.mark.applicable_services(*MAIN_SERVICES)  # AllWebGames не печатает шрифты в консоли (??)
@allure.severity(severity_level='NORMAL')
@allure.description('Проверка, что на сайте загрузились шрифты')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_metrika_fonts_are_loaded(driver, config, lang):
    logs_to_find = DOMAIN_FONTS[driver.games_service]
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=lang))
    driver.execute_script(
        """
        const fonts = document.fonts;
        fonts.ready.then(() => {
            fonts.forEach((font) => {console.log(font.family, font.style, font.weight, font.status);});
        });
        """
    )
    logs = get_console_logs(driver)
    with allure.step('Проверка, что шрифты загрузились'):
        for expected_log in logs_to_find:
            get_specific_console_log(driver, expected_log=expected_log, logs=logs)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)  # Тест оставлен для всех доменов из-за различий в значениях
@allure.description('Проверка наличия счетчика веб-метрики')
@allure.severity(severity_level='NORMAL')
def test_metrika_metriks_id_counter(driver, config):
    id_counter = {
        ServiceNames.YANDEX: '49035923',
        ServiceNames.PLAYHOP: '92757394',
        ServiceNames.ALLWEBGAMES: '97350638',
        ServiceNames.WOWSPIELE: '98051953',
        ServiceNames.JUEGOCASA: '98051962',
        ServiceNames.YANGO: '98251375',
    }

    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        CataloguePage(driver)
        in_url_expected = id_counter.get(driver.games_service)
    wait_metrika_request_sent(driver, in_url=in_url_expected)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES, *DISTRIB_SERVICES)
@pytest.mark.sanity
@allure.severity(severity_level='CRITICAL')
@allure.description(test_metrika_get_background_image_using_early_hints_mapping)
def test_metrika_get_background_image_using_early_hints(driver, config):
    skip_test_by_env(config, envs_to_skip=['pull', 'prestable', 'crowdtest'])  # на этих стендах получаем link
    with allure.step('Открытие страницы каталога'):
        url_to_go = config.start_url()
        driver.get(url_to_go)
    with allure.step('Проверка, что подтягивается правильный фон (лог PerformanceResourceTiming)'):
        background_url = url_to_go + BACKGROUND_IMAGE_URLS[driver.games_service]['desktop']
        response = driver.execute_script(f'return performance.getEntriesByName("{background_url}")[0]')
    with allure.step('Проверка, что инициатором предзагрузки был early-hints'):
        assert response, f'Не получили ответ на запрос performance.getEntriesByName("{background_url}")'
        initiator = response.get('initiatorType')
        assert initiator, 'Не получили поле initiatorType'
        assert initiator == 'early-hints', f'Не получили "early-hints", получили "{initiator}"'


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.severity(severity_level='NORMAL')
@allure.description('Наличие полей page, item, elem в событии type=click')
def test_metrika_type_click_fields(driver, config):
    click_event = 'type=click'
    with allure.step('Открытие каталога и рандомной категории'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
        catalogue_page.open_random_category()
    category_name_from_url = get_category_name_from_url(driver.current_url)
    expected_field_value = (
        f'cat_{category_name_from_url}'  # шаблон, по которому указан name категории в событиях, перечисленных выше
    )
    fields_to_check = [f'page={expected_field_value}', f'item={expected_field_value}', f'elem={expected_field_value}']
    with allure.step(
        f'Проверяем, что название категории прокидывается в шаблоне вида cat_name в событии {click_event}'
    ):
        check_multiple_logs_by_regex(
            driver,
            pattern='type=click/.*{}',
            events_to_check=fields_to_check,
        )


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.severity(severity_level='NORMAL')
@allure.description('Наличие полей elem=block_title и elem=more_games в событии type=click (для блока категории)')
def test_mobile_metrika_click_events_in_feed(driver, config):
    game_id, category = 214025, 'casual'
    params = {'game-id': f'{game_id}:{category}'}
    expected_click_pattern = (
        r'type=click' r'(?=.*/block=[^/]+)' r'(?=.*/item=block)' r'(?=.*/elem=block_title)' r'(?=.*/extra_bits=[^/]+)'
    )
    lang = get_expected_lang(driver)
    with allure.step('Открытие страницы каталога с запиненным блоком категории'):
        driver.get(config.start_url(lang=lang, params=params))
        catalogue_page = CataloguePage(driver)
    with allure.step('Клик по названию категории в фиде'):
        element = catalogue_page.get_visible_element(CataloguePageLocators.FEED_SECTION_CATEGORIZED_TITLE)
        element.click()
    with allure.step(f'Поиск лога с событием {expected_click_pattern}'):
        assert get_log_by_regex(
            driver, post_data_pattern=expected_click_pattern
        ), f'Событие {expected_click_pattern} должно отправляться при клике на блок категории в фиде'


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.parametrize(
    'lang', [LANG_RU]
)  # TODO см подробности в комментарии тикета GAMESAUTOMATION-1802, вернуть DEFAULT_LANGS при наличии фикса
# в тикете GAMES-38441 (GAMES-39085 и GAMES-39087)
@pytest.mark.parametrize(
    'platform, block_locator',
    [
        ('desktop', CataloguePageLocators.FEED_GROUP_NUMBERED),
        ('mobile', CataloguePageLocators.FEED_GROUP_NUMBERED_TOUCH),
    ],
)
@allure.description(test_metrika_show_catalogue_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_type_show_for_item_block_catalogue(driver, config, lang, platform, block_locator):
    block_number = 3
    expected_pattern = r'type=show(?=.*/item=block)'
    fields_to_check = [
        'block_games_count',
        'block',
        'block_index',
        'item',
        'page',
        'wrapper',
        'request_id',
    ]
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=lang, metrika_debug=True))
        catalogue_page = CataloguePage(driver)
    games_section_locator = insert_data_into_locator(block_locator, block_number)
    catalogue_page.scroll_feed_for_specific_block(locator=games_section_locator)
    check_event_fields(driver, expected_pattern, fields_to_check)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'platform, block_locator',
    [
        ('desktop', CataloguePageLocators.FEED_GROUP_NUMBERED),
        ('mobile', CataloguePageLocators.FEED_GROUP_NUMBERED_TOUCH),
    ],
)
@allure.description('Поля first_screen=1 и first_screen=0 в событии type=show')
@allure.severity(severity_level='NORMAL')
def test_metrika_check_first_screen_field(driver, lang, config, platform, block_locator):
    block_number = 2
    pattern_first_screen_1 = r'type=show(?=.*/first_screen=1)'
    pattern_first_screen_0 = r'type=show(?=.*/first_screen=0)'
    common_pattern = r'type=show(?=.*/first_screen=)'
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang, metrika_debug=True))
        catalogue_page = CataloguePage(driver)
        logs = get_log_by_regex(driver, common_pattern)
        assert logs, f'Не нашли лог по паттерну {common_pattern}'
        log_data = logs.get('postData', logs.get('url', ''))
    with allure.step('Проверка, что в логах есть событие type=show с first_screen=1'):
        assert re.search(pattern_first_screen_1, log_data), f'Паттерн {pattern_first_screen_1} не найден в логах'
        assert not re.search(pattern_first_screen_0, log_data), f'Паттерн {pattern_first_screen_0} найден в логах'

    games_section_locator = insert_data_into_locator(block_locator, block_number)
    catalogue_page.scroll_feed_for_specific_block(locator=games_section_locator)
    logs = get_log_by_regex(driver, pattern_first_screen_0)
    assert logs, f'Не нашли лог по паттерну {pattern_first_screen_0}'
    log_data = logs.get('postData', logs.get('url', ''))
    with allure.step('Проверка, что в логах есть событие type=show с first_screen=0 после скролла'):
        assert re.search(pattern_first_screen_0, log_data), f'Паттерн {pattern_first_screen_0} не найден в логах'
