import allure
import pytest
import time
import unicodedata
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from utilities.catalogue.utils import get_expected_amount_of_game_card_in_suggested_block
from data.langs_domains import DEFAULT_LANGS, DEFAULT_LANGS_WITH_RTL
from data.categories_tags import (
    LEFT_MENU_CATEGORIES_HEADER_TEXT,
    GAME_CATEGORIES,
    LEFT_MENU_TAGS_HEADER_TEXT,
)
from data.legal_documents import SIDEBAR_LEGAL_DOCUMENTS_PER_SERVICE
from locators.left_menu_page_locators import LeftMenuPageLocators
from mapping.catalogue.sidebar_mapping import (
    test_check_legal_document_link_mapping,
    test_transition_to_categories_hub_page_mapping,
    test_transition_to_tags_hub_page_mapping,
    test_open_categories_mapping,
    test_check_sidebar_elements_mapping,
    test_left_menu_promos_category_mapping,
    test_sidebar_lang_selector_mapping,
    test_mobile_check_sidebar_elements_mapping,
    test_open_tags_mapping,
    test_burger_menu_state_change_on_mobile_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from data.services_config_data import DEFAULT_SERVICE_LIST, DISTRIB_SERVICES, NON_ENG_INT_SERVICES


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@allure.description(test_check_legal_document_link_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_check_legal_document_link(driver, config, lang, platform):
    with allure.step('Открытие каталога'):
        url_to_go = config.start_url(lang=lang)
        driver.get(url_to_go)
        catalogue_page = CataloguePage(driver)
    if driver.is_mobile:
        catalogue_page.click_through(catalogue_page.element_clickable(LeftMenuPageLocators.BURGER_MOBILE))
        catalogue_page.scroll_to_web_element(catalogue_page.get_visible_element(LeftMenuPageLocators.LEFT_PANEL_LINKS))
    else:
        catalogue_page.open_sidebar_if_needed()
    for name_document_url, expected_data in SIDEBAR_LEGAL_DOCUMENTS_PER_SERVICE[driver.games_service][lang].items():
        catalogue_page.switch_to_window(0)
        catalogue_page.check_legal_documents(expected_data, name_document_url, is_footer=False)
        driver.close()  # закрыть окно с документацией


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@allure.description(test_transition_to_categories_hub_page_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_transition_to_categories_hub_page(driver, config, lang, platform):
    with allure.step('Открытие каталога'):
        driver.get(config.start_url(lang=lang))
        catalogue_page = CataloguePage(driver)
    if driver.is_mobile:
        catalogue_page.click_through(catalogue_page.element_clickable(LeftMenuPageLocators.BURGER_MOBILE))
    with allure.step('Переход на хабовую страницу категорий'):
        catalogue_page.get_left_menu_categories_header().click()
    with allure.step(f'Проверка, что перешли на страницу "/{driver.service_config.paths.categories}"'):
        catalogue_page.wait_string_in_url(f'/{driver.service_config.paths.categories}')
        if driver.is_mobile:
            catalogue_page.click_through(catalogue_page.element_clickable(LeftMenuPageLocators.BURGER_MOBILE))
        active_element = catalogue_page.get_left_menu_categories_header()
        assert 'block-header_active' in active_element.get_attribute(
            'class'
        ), 'Не обнаружили признак активной кнопки для хабовой страницы категорий'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@allure.description(test_transition_to_tags_hub_page_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('place_to_click', ['tags_header', 'tag_show_all'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_transition_to_tags_hub_page(driver, config, place_to_click, lang, platform):
    with allure.step('Открытие каталога'):
        driver.get(config.start_url(lang=lang))
        catalogue_page = CataloguePage(driver)
    if driver.is_mobile:
        catalogue_page.click_through(catalogue_page.element_clickable(LeftMenuPageLocators.BURGER_MOBILE))
        catalogue_page.scroll_to_web_element(catalogue_page.get_visible_element(LeftMenuPageLocators.LEFT_PANEL_LINKS))
    else:
        catalogue_page.open_sidebar_if_needed()
    with allure.step('Переход на хабовую страницу тегов'):
        if place_to_click == 'tags_header':
            catalogue_page.get_sidebar_tags_header_element().click()
        else:
            catalogue_page.show_all_tags()
    with allure.step(f'Проверка, что перешли на страницу "/{driver.service_config.paths.tags}"'):
        catalogue_page.wait_string_in_url(f'/{driver.service_config.paths.tags}')
        if driver.is_mobile:
            catalogue_page.click_through(catalogue_page.element_clickable(LeftMenuPageLocators.BURGER_MOBILE))
            catalogue_page.scroll_to_web_element(
                catalogue_page.get_visible_element(LeftMenuPageLocators.LEFT_PANEL_LINKS)
            )
        else:
            catalogue_page.open_sidebar_if_needed()
        active_element = catalogue_page.get_sidebar_tags_header_element()
        assert 'block-header_active' in active_element.get_attribute(
            'class'
        ), 'Не обнаружили признак активной кнопки для хабовой страницы тегов'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Проверка списка категорий на десктопе')
@allure.severity(severity_level='CRITICAL')
def test_left_menu_categories(driver, config, lang):
    with allure.step('Открытие каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
        left_menu_categories_header = catalogue_page.get_left_menu_categories_header_text()
        with allure.step('Проверка категорий в меню слева'):
            assert left_menu_categories_header == LEFT_MENU_CATEGORIES_HEADER_TEXT[lang], (
                f'Текст заголовка не совпадает, ожидали увидеть {LEFT_MENU_CATEGORIES_HEADER_TEXT[lang]}, '
                f'увидели {left_menu_categories_header}'
            )
            catalogue_page.expand_all_categories_and_tags()
            left_menu_categories = catalogue_page.get_left_menu_categories_names()
            assert all(left_menu_categories), 'Некоторые названия категорий пустые, нужно проверить вручную'
            categories_items = catalogue_page.get_elements_from_sidebar(LeftMenuPageLocators.CATEGORY)
            for element in categories_items:
                catalogue_page.get_visible_element(LeftMenuPageLocators.CATEGORY_ICON, parent_element=element)
        catalogue_page.check_new_left_menu_category()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_left_menu_promos_category_mapping)
@allure.severity(severity_level='CRITICAL')
def test_left_menu_promos_category(driver, config, lang):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    catalogue_page.check_promos_left_menu_category(lang, config)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', GAME_CATEGORIES.keys())
@allure.description('Проверка списка тегов на десктопе')
@allure.severity(severity_level='CRITICAL')
def test_left_menu_tags(driver, config, lang):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    catalogue_page.open_sidebar_if_needed()
    with allure.step('Проверка отображение заголовка блока тегов'):
        left_menu_tags_header_text = catalogue_page.get_sidebar_tags_header_element().text
        assert (
            left_menu_tags_header_text == LEFT_MENU_TAGS_HEADER_TEXT[lang]
        ), f'Заголовок тегов в левом меню не совпадает с ожидаемым: {left_menu_tags_header_text}'
    with allure.step('Проверка отсутствия тегов без названия и с пустым счетчиком'):
        tags_items = catalogue_page.get_elements_from_sidebar(LeftMenuPageLocators.TAG)
        for element in tags_items:
            title = catalogue_page.get_visible_element(LeftMenuPageLocators.TAG_TITLE, parent_element=element).text
            counter = catalogue_page.get_visible_element(LeftMenuPageLocators.TAG_COUNTER, parent_element=element).text
            assert int(counter) > 0, f'Нашли тег "{title}" со счетчиком 0'
            assert title, 'Нашли тег с пустым названием, надо проверить боковое меню'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_open_categories_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('platform', ['desktop', 'mobile_tablet', 'mobile'])
def test_open_categories(driver, config, lang, platform):
    games_in_first_block, games_in_next_block = get_expected_amount_of_game_card_in_suggested_block(driver)

    with allure.step('Открываем категорию из сайдбара каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
        catalogue_page.open_random_category()
        time.sleep(1)  # Ждем, пока загрузится категория
    sidebar_category_icon, sidebar_category_title = catalogue_page.get_active_category_elements_from_sidebar()
    catalogue_page.check_category_name(sidebar_category_title)
    with allure.step(f'Проверка, что текст в табе содержит название категории {sidebar_category_title}'):
        assert sidebar_category_title in unicodedata.normalize(
            'NFKD', driver.title
        ), f'В заголовке таба нет категории {sidebar_category_title}, получили {driver.title}'
    catalogue_page.check_block_has_correct_number_of_games(1, games_in_first_block)
    with allure.step('Скролл вниз для загрузки страницы'):
        catalogue_page.scroll_down()
        time.sleep(1)  # дождаться загрузки страницы
    catalogue_page.check_block_has_correct_number_of_games(3, games_in_next_block)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_open_tags_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_open_tags(driver, config, lang, platform, open_random_tag):
    catalogue_page = CataloguePage(driver)
    sidebar_tag_title = catalogue_page.get_active_tag_title_from_sidebar()
    catalogue_page.check_tag_name(sidebar_tag_title)
    catalogue_page.wait_string_in_url(f'/{driver.service_config.paths.tag}/', 2)
    with allure.step(f'Проверка, что текст в табе содержит название категории {sidebar_tag_title}'):
        actual_tag_title = unicodedata.normalize('NFKC', driver.title).lower()
        assert (
            sidebar_tag_title in actual_tag_title
        ), f'В заголовке таба нет категории {sidebar_tag_title}, получили {actual_tag_title}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_check_sidebar_elements_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
def test_check_sidebar_elements(driver, config, lang):
    with allure.step(f'Открытие страницы каталога на языке {lang}'):
        driver.get(config.start_url(lang=lang, url=config.MAIN_URL))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверяем сайдбар'):
        soft = SoftAsserts()
        catalogue_page.soft_check_sidebar(soft_assert=soft)
        catalogue_page.soft_details_check_sidebar(lang=lang, soft_assert=soft)
        soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_mobile_check_sidebar_elements_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
def test_mobile_check_sidebar_elements(driver, config, lang):
    with allure.step(f'Открытие страницы каталога на языке {lang}'):
        driver.get(config.start_url(lang=lang, url=config.MAIN_URL))
        catalogue_page = CataloguePage(driver)
    catalogue_page.click_mobile_open_sidebar_btn()
    with allure.step('Проверяем сайдбар'):
        soft = SoftAsserts()
        soft.assert_true(
            catalogue_page.is_element_present(LeftMenuPageLocators.CLOSE_SIDEBAR_BUTTON_MOBILE, 5),
            f'Не отображается кнопка закрытия сайдбара с локатором {LeftMenuPageLocators.CLOSE_SIDEBAR_BUTTON_MOBILE}',
        )
        catalogue_page.soft_check_sidebar(soft_assert=soft)
        catalogue_page.soft_details_check_sidebar(lang=lang, soft_assert=soft)
        soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_sidebar_lang_selector_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_sidebar_lang_selector(driver, config, platform):
    if driver.games_service in NON_ENG_INT_SERVICES:
        pytest.skip('Для не англоязычных международных сервисов тест скипаем')
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        sidebar_page = CataloguePage(driver)
    sidebar_page.open_sidebar_if_needed()
    lang = sidebar_page.get_current_lang_attr()
    lang_code, lang_name = ('ru', 'Русский') if lang != 'ru' else ('en', 'English')
    sidebar_page.select_sidebar_lang(lang_name=lang_name)
    sidebar_page.check_current_html_language(lang_code)
    sidebar_page.check_lang_selector(lang_name=lang_name)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_burger_menu_state_change_on_mobile_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_burger_menu_state_change_on_mobile(driver, config, lang):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=lang))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка наличия бейджа на бургер-меню до открытия сайдбара'):
        assert catalogue_page.is_element_visible(
            LeftMenuPageLocators.BURGER_MOBILE_FOR_NEW
        ), 'Изначально должен присутствовать и быть видимым элемент с классами "burger burger_badge"'
    with allure.step('Открытие сайдбара'):
        catalogue_page.click_mobile_open_sidebar_btn()
    with allure.step('Закрытие сайдбара'):
        catalogue_page.click_mobile_close_sidebar()
    with allure.step('Проверка отсутствия бейджа после закрытия сайдбара'):
        catalogue_page.element_invisible(LeftMenuPageLocators.BURGER_MOBILE_FOR_NEW)
