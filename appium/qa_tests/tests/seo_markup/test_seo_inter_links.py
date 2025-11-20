import allure
import pytest
import time

from data.langs_domains import DEFAULT_LANGS
from data.seo_data import SEO_URL_PARAMS_FOR_LOCALES
from data.services_config_data import DEFAULT_SERVICE_LIST
from data.user_agents.bots import BOTS_USER_AGENT, GOOGLEBOT_USER_AGENT_MOBILE
from locators.catalogue_page_locators import CataloguePageLocators
from mapping.seo_inter_links_mapping import (
    test_check_seo_inter_links_for_small_page_via_bot_agent_mapping,
    test_check_seo_inter_links_and_description_via_bot_agent_mapping,
    test_check_click_seo_inter_links_via_bot_agent_mapping,
    test_seo_inter_links_blocks_comparison_via_bot_agent_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from utilities.common.utils import set_user_agent, get_expected_lang
from utilities.seo.seo_helpers import skip_yandexbot_for_not_kubr_lang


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
@allure.description(test_check_seo_inter_links_for_small_page_via_bot_agent_mapping)
def test_check_seo_inter_links_for_small_page_via_bot_agent(driver, config, bots, platform, page):
    lang = get_expected_lang(driver)
    page_url = {'category': config.EDITORS_CHOICE_URL, 'tag': config.HELLO_KITTY_TAG_URL}
    set_user_agent(config, driver, bots)
    with allure.step(f'Открываем страницу каталога типа {page}: {page_url[page]}'):
        driver.get(config.start_url(lang=lang, url=page_url[page], **SEO_URL_PARAMS_FOR_LOCALES[lang]))
        catalogue_page = CataloguePage(driver)
    with allure.step(
        f'Проверяем отображение блока перелинковки "Популярные теги" у раздела типа {page} (менее 54 игр))'
    ):
        catalogue_page.get_visible_element(CataloguePageLocators.SEO_INTER_LINKS)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('page', ['category', 'tag'])
@pytest.mark.parametrize(
    'platform, bots',
    [
        ('desktop', BOTS_USER_AGENT['YANDEXBOT']),
        ('desktop', BOTS_USER_AGENT['GOOGLEBOT']),
        ('desktop', BOTS_USER_AGENT['SEMRUSH']),
        ('mobile', GOOGLEBOT_USER_AGENT_MOBILE),
    ],
    ids=['desktop_yandex_bot', 'desktop_google_bot', 'desktop_semrush_bot', 'mobile_google_bot'],
)
@allure.description(test_check_seo_inter_links_and_description_via_bot_agent_mapping)
def test_check_seo_inter_links_and_description_via_bot_agent(driver, config, lang, bots, platform, page):
    skip_yandexbot_for_not_kubr_lang(lang, bots)
    page_url = {'category': config.ARCADE_URL, 'tag': config.LOGICAL_TAG_URL}
    set_user_agent(config, driver, bots)
    with allure.step(f'Открываем страницу {page}: {page_url[page]}'):
        driver.get(config.start_url(lang=lang, url=page_url[page], **SEO_URL_PARAMS_FOR_LOCALES[lang]))
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Проверяем отображение блока перелинковки "Популярные теги" у раздела типа {page}'):
        catalogue_page.get_visible_element(CataloguePageLocators.SEO_INTER_LINKS)
    with allure.step(f'Проверяем отображение блока с описанием у раздела типа {page}'):
        catalogue_page.get_visible_element(CataloguePageLocators.PAGE_DESCRIPTION_TEXT)
    with allure.step('Переходим на страницу "2" в блоке пагинации'):
        time.sleep(1.5)  # дополнительная пауза между кликами для rate limiter
        catalogue_page.click_through(catalogue_page.get_present_element(CataloguePageLocators.SEO_PAGINATION_PAGE_2))
    if platform == 'mobile':  # при переходе на страницу 2 на мобилке скидывается бот
        set_user_agent(config, driver, bots)
        driver.refresh()
    with allure.step(f'Проверяем отсутствие блока перелинковки "Популярные теги" у раздела типа {page} на странице 2'):
        catalogue_page.element_invisible(CataloguePageLocators.SEO_INTER_LINKS)
    with allure.step(f'Проверяем отсутствие блока с описанием у раздела типа {page} на странице 2'):
        catalogue_page.element_invisible(CataloguePageLocators.PAGE_DESCRIPTION_TEXT)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('page', ['category', 'tag'])
@pytest.mark.parametrize(
    'platform, bots',
    [
        ('desktop', BOTS_USER_AGENT['YANDEXBOT']),
        ('desktop', BOTS_USER_AGENT['GOOGLEBOT']),
        ('desktop', BOTS_USER_AGENT['SEMRUSH']),
        ('mobile', GOOGLEBOT_USER_AGENT_MOBILE),
    ],
    ids=['desktop_yandex_bot', 'desktop_google_bot', 'desktop_semrush_bot', 'mobile_google_bot'],
)
@allure.description(test_check_click_seo_inter_links_via_bot_agent_mapping)
def test_check_click_seo_inter_links_via_bot_agent(driver, config, lang, bots, page, platform):
    skip_yandexbot_for_not_kubr_lang(lang, bots)
    page_url = {'category': config.ARCADE_URL, 'tag': config.LOGICAL_TAG_URL}
    set_user_agent(config, driver, bots)
    with allure.step(f'Открываем страницу категории типа {page}: {page_url[page]}'):
        driver.get(config.start_url(lang=lang, url=page_url[page], **SEO_URL_PARAMS_FOR_LOCALES[lang]))
        catalogue_page = CataloguePage(driver)
        expected_url = catalogue_page.driver.current_url
    with allure.step('Переходим по категории в блоке перелинковки "Популярные теги"'):
        time.sleep(1.5)  # дополнительная пауза между кликами для rate limiter
        catalogue_page.click_through(catalogue_page.get_present_element(CataloguePageLocators.SEO_INTER_LINK_CARD))
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Сравниваем URL открытой страницы с исходным URL-ом раздела {page_url[page]}'):
        opened_url = catalogue_page.driver.current_url
        assert (
            opened_url != expected_url
        ), f'Ссылка {opened_url} в урле совпадает с {expected_url}, переход по категории в блоке перелинковки не произошел'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('page', ['category', 'tag'])
@allure.description(test_seo_inter_links_blocks_comparison_via_bot_agent_mapping)
def test_seo_inter_links_blocks_comparison_via_bot_agent(driver, config, lang, page):
    page_url = {
        'category': (config.ARCADE_URL, config.PUZZLES_URL),
        'tag': (config.LOGICAL_TAG_URL, config.CAR_TAG_URL),
    }
    set_user_agent(config, driver, BOTS_USER_AGENT['GOOGLEBOT'])  # only desktop googlebot

    with allure.step(f'Открываем раздел 1 категории типа {page}: {page_url[page][0]}'):
        driver.get(config.start_url(lang=lang, url=page_url[page][0], **SEO_URL_PARAMS_FOR_LOCALES[lang]))
        catalogue_page = CataloguePage(driver)
    interlinks_elements_one = catalogue_page.get_inter_links_elements_list()
    catalogue_page.check_inter_links_content(interlinks_elements_one)
    interlinks_list_one = catalogue_page.get_inter_links_titles(interlinks_elements_one)

    with allure.step(f'Открываем раздел 2 категории типа {page}: {page_url[page][1]}'):
        driver.get(config.start_url(lang=lang, url=page_url[page][1], **SEO_URL_PARAMS_FOR_LOCALES[lang]))
        catalogue_page = CataloguePage(driver)
    interlinks_elements_two = catalogue_page.get_inter_links_elements_list()
    catalogue_page.check_inter_links_content(interlinks_elements_two)
    interlinks_list_two = catalogue_page.get_inter_links_titles(interlinks_elements_two)

    assert interlinks_list_one != interlinks_list_two, 'Списки блоков перелинковки не должны быть одинаковы!'
