import allure
import pytest

from data.hub_page_texts import (
    HEADER_TEXT_ON_ALL_GAMES_PAGE,
    ALL_GAMES_PAGE_TITLE,
    HEADER_TEXT_ON_TAG_PAGE,
    TAG_PAGE_TITLE,
)
from locators.catalogue_page_locators import CategoryHubPageLocators, HubTagPageLocators, CataloguePageLocators
from mapping.seo_hub_pages_mapping import (
    test_seo_hub_categories_page_mapping,
    test_seo_hub_games_page_mapping,
    test_seo_hub_tags_page_mapping,
    test_seo_hub_pages_no_false_pagination_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from data.langs_domains import DEFAULT_LANGS
from data.seo_data import (
    HUB_CATEGORY_PAGE_TITLE,
    HUB_CATEGORY_PAGE_HEADER,
    HUB_CATEGORY_PAGE_META_DESCRIPTION,
    META_DESCRIPTION_ON_TAG_PAGE,
    META_DESCRIPTION_ON_ALL_GAMES_PAGE,
)
from data.services_config_data import DEFAULT_SERVICE_LIST
from data.user_agents.bots import BOTS_USER_AGENT
from utilities.common.utils import set_user_agent, get_expected_lang, check_redirect, define_verify
from utilities.common.skip_testing_entity import skip_test_by_env
from utilities.catalogue.utils import open_catalogue_page_by_place, get_expected_url_by_places


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_seo_hub_categories_page_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
def test_seo_hub_categories_page(driver, config, lang):
    expected_header_text = HUB_CATEGORY_PAGE_HEADER[driver.games_service][lang]
    expected_title_text = HUB_CATEGORY_PAGE_TITLE[driver.games_service][lang]
    expected_description_text = HUB_CATEGORY_PAGE_META_DESCRIPTION[driver.games_service][lang]
    with allure.step('Открытие хабовой страницы категорий'):
        driver.get(config.start_url(url=config.HUB_CATEGORY_PAGE_URL, lang=lang))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверяем наличие элементов и получаем текста - seo_title, seo_header, seo_meta_description'):
        seo_title_text = driver.title
        seo_header_text = catalogue_page.get_visible_element(CategoryHubPageLocators.SEO_HEADER).text
        seo_meta_description_text = catalogue_page.get_present_element(
            CategoryHubPageLocators.SEO_META_DESCRIPTION
        ).get_attribute('content')
    catalogue_page.soft_check_text_seo_element(
        seo_header_text,
        expected_header_text,
        seo_title_text,
        expected_title_text,
        seo_meta_description_text,
        expected_description_text,
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_seo_hub_games_page_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_seo_hub_games_page(driver, config, platform, lang):
    expected_header_text = HEADER_TEXT_ON_ALL_GAMES_PAGE[lang]
    expected_title_text = ALL_GAMES_PAGE_TITLE[driver.games_service][lang]
    expected_description_text = META_DESCRIPTION_ON_ALL_GAMES_PAGE[driver.games_service][lang]
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        category_page = CataloguePage(driver)
    category_page.open_sidebar_if_needed()
    hub_page = category_page.open_all_games_page()
    with allure.step('Проверяем наличие элементов и получаем тексты - seo_title, seo_header, seo_meta_description'):
        seo_header_text = hub_page.get_visible_element(CategoryHubPageLocators.SEO_HEADER).text
        seo_title_text = driver.title
        seo_meta_description_text = hub_page.get_present_element(
            CategoryHubPageLocators.SEO_META_DESCRIPTION
        ).get_attribute('content')
    hub_page.soft_check_text_seo_element(
        seo_header_text,
        expected_header_text,
        seo_title_text,
        expected_title_text,
        seo_meta_description_text,
        expected_description_text,
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_seo_hub_tags_page_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_seo_hub_tags_page(driver, config, platform, lang):
    expected_header_text = HEADER_TEXT_ON_TAG_PAGE[lang]
    expected_title_text = TAG_PAGE_TITLE[driver.games_service][lang]
    expected_description_text = META_DESCRIPTION_ON_TAG_PAGE[driver.games_service][lang]
    with allure.step('Открываем хабовую страницу тегов'):
        driver.get(config.start_url(lang=lang, url=config.HUB_TAG_PAGE_URL))
        tags_hub_page = CataloguePage(driver)
    with allure.step('Проверяем наличие элементов и получаем тексты - seo_title, seo_header, seo_meta_description'):
        seo_header_text = tags_hub_page.get_visible_element(HubTagPageLocators.HEADER).text
        seo_title_text = driver.title
        seo_meta_description_text = tags_hub_page.get_present_element(
            CategoryHubPageLocators.SEO_META_DESCRIPTION
        ).get_attribute('content')
    tags_hub_page.soft_check_text_seo_element(
        seo_header_text,
        expected_header_text,
        seo_title_text,
        expected_title_text,
        seo_meta_description_text,
        expected_description_text,
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_seo_hub_pages_no_false_pagination_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('place', ['all_categories', 'all_tags'])
def test_seo_hub_pages_no_false_pagination(driver, config, place):
    REASON_MESSAGE = (
        'Данный тест не проходится на крауде и крауд-пулл стендах из-за множественных и непредсказуемых '
        'промежуточных редиректов паспорта при открытии стенда'
    )
    skip_test_by_env(config, 'crowdtest', reason=REASON_MESSAGE)
    lang = get_expected_lang(driver)
    expected_status_code_redirect = 301
    set_user_agent(config, driver, BOTS_USER_AGENT['GOOGLEBOT'])
    catalogue_page = open_catalogue_page_by_place(driver, config, place, lang=lang, params=None)
    with allure.step('Проверяем, что ложная пагинация не отображается'):
        catalogue_page.wait_element_not_to_appear(CataloguePageLocators.SEO_PAGINATION_PAGE)
    catalogue_page = open_catalogue_page_by_place(driver, config, place, lang=lang, params={'page': 2})
    with allure.step(f'Проверяем редирект {expected_status_code_redirect} на хабовую страницу'):
        catalogue_page.wait_url_equal_expected(get_expected_url_by_places(config, place, lang=lang))
        check_redirect(
            get_expected_url_by_places(config, place, lang=lang, params={'page': 2}),
            expected_status_code=expected_status_code_redirect,
            verify=define_verify(config),
        )
    with allure.step('Проверяем, что ложная пагинация не отображается'):
        catalogue_page.wait_element_not_to_appear(CataloguePageLocators.SEO_PAGINATION_PAGE)
