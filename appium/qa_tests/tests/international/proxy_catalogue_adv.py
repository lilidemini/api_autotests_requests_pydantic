import allure
import pytest


from data.langs_domains import INT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames
from data.adv_data import InternationalAdvTypes

from locators.adv_locators import CatalogueAdvLocators
from mapping.international.proxy_catalogue_adv_mapping import (
    test_check_prebid_script_is_loaded_mapping,
    test_international_disabled_ads_catalogue_mapping,
    test_adv_is_clickable_and_redirect_to_new_tab_mapping,
    test_mobile_international_adv_is_visible_mapping,
    test_check_gpt_script_is_loaded_mapping,
    test_eu_only_adv_is_presented_in_catalogue_pages_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage
from utilities.catalogue.utils import open_catalogue_page_by_place
from utilities.common.adv_helpers import (
    assert_adv_is_opened,
    get_flag_for_test_adv_blocks,
    wait_for_googletag_ready,
    get_pubads_page_url,
)
from utilities.common.utils import error_with_attach, get_domain, get_page_type_to_open_com_url
from utilities.metrika.request_and_metrika import get_request_sent_with_retries


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.proxy_adv_sanity
@allure.description(test_mobile_international_adv_is_visible_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('custom_tld', [None, 'com.tr'], ids=['com_tld', 'com.tr_tld'])
def test_mobile_international_adv_is_visible(driver, config, final_search_for_adv_error, custom_tld):
    # этот тест специально оставлен для проверки рекламы на реальных блоках
    if driver.games_service != ServiceNames.YANDEX and custom_tld == 'com.tr':
        pytest.skip('Only for Yandex.Games')
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(url=config.MAIN_URL_COM, custom_tld=custom_tld))
        catalogue_page = CataloguePage(driver)
    catalogue_page.check_google_adv_with_retries()


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # disable_ads login только для яндекс
@pytest.mark.not_for_headless
@allure.description(test_international_disabled_ads_catalogue_mapping)
@pytest.mark.parametrize('lang', INT_LANGS)
@pytest.mark.parametrize('place', ['main_feed', 'category_feed'])
@allure.severity(severity_level='NORMAL')
def test_international_disabled_ads_catalogue(driver, lang, config, place, login_and_disable_ads):
    catalogue_page = open_catalogue_page_by_place(driver, config, place, lang=lang, params=None)
    with allure.step('Скролл страницы вниз'):
        catalogue_page.scroll_screens(3)
    catalogue_page.check_ad_is_not_visible()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.description(test_check_prebid_script_is_loaded_mapping)
@allure.severity(severity_level='CRITICAL')
def test_check_prebid_script_is_loaded(driver, config, final_search_for_adv_error):
    expected_pattern = r'prebid.*\.js'
    expected_status_code = 200
    retries = 5
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang))
    response = get_request_sent_with_retries(driver, expected_request_url=expected_pattern, retries=retries)
    with allure.step(f'Проверка, что запрос найден и содержит код ответа {expected_status_code}'):
        assert response, f'Запрос, содержащий "{expected_pattern}", не был найден в логах после {retries} попыток.'
        actual_status_code = response.get('status', None)
        assert actual_status_code == expected_status_code, error_with_attach(
            f'Ожидаемый статус код запроса {expected_pattern} был {expected_status_code}, фактический: {actual_status_code}',
            response,
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.description(test_check_gpt_script_is_loaded_mapping)
@allure.severity(severity_level='CRITICAL')
def test_check_gpt_script_is_loaded(driver, config, final_search_for_adv_error):
    expected_pattern = 'gpt.js'
    expected_status_code = 200
    retries = 5
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang))
    response = get_request_sent_with_retries(driver, expected_request_url=expected_pattern, retries=retries)
    with allure.step(f'Проверка, что запрос найден и содержит код ответа {expected_status_code}'):
        assert response, f'Запрос, содержащий "{expected_pattern}", не был найден в логах после {retries} попыток.'
        actual_status_code = response.get('status', None)
        assert actual_status_code == expected_status_code, error_with_attach(
            f'Ожидаемый статус код запроса {expected_pattern} был {expected_status_code}, фактический: {actual_status_code}',
            response,
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.slow
@pytest.mark.not_for_headless
@pytest.mark.proxy_adv_sanity
@allure.description(test_adv_is_clickable_and_redirect_to_new_tab_mapping)
@allure.severity(severity_level='CRITICAL')
def test_adv_is_clickable_and_redirect_to_new_tab(driver, config, final_search_for_adv_error):
    # этот тест специально оставлен для проверки рекламы на реальных блоках
    with allure.step('Открытие страницы каталога'):
        catalogue_page = open_catalogue_page_by_place(
            driver, config, lang=driver.service_config.default_int_lang, params=None, place='main_feed'
        )
    starting_block_number = 2
    catalogue_page.check_google_adv_with_retries(block_number=starting_block_number)
    catalogue_page.check_adv_block_placement_in_feed('main_feed')
    catalogue_page.scroll_screen_for_ad_block_visible(ad_block_locator=CatalogueAdvLocators.FEED_MONETIZATION_GPT)
    catalogue_page.click_on_adv(CatalogueAdvLocators.FEED_MONETIZATION_GPT)
    assert_adv_is_opened(driver, config, catalogue_page)


@allure.description('Проверка соответствия page_url из googletag текущему домену')
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('page_type, page_class', (('catalogue', CataloguePage), ('game', GamePage)))
@pytest.mark.parametrize('custom_tld', [None, 'com.tr'], ids=['com_tld', 'com.tr_tld'])
def test_check_page_url_in_googletag(driver, config, custom_tld, page_type, page_class):
    """Тест проверяет, что при работе с гугловой рекламой мы передаем гугловому рекламному движку правильный url текущей
    страницы. Тест проверяет не только продакшен-урлы, но и урлы на тестовых стендах - на них тоже в page_url должен
    передаваться только основной домен первого уровня (например, yandex.com, yandex.com.tr и т.д.),
    без лишних поддоменов и директорий
    """

    if driver.games_service != ServiceNames.YANDEX and custom_tld == 'com.tr':
        pytest.skip("Домен 'com.tr' применим только для yandex")
    if (config.ENV in ['production', 'crowdtest']) and driver.games_service != ServiceNames.YANDEX:
        if not config.custom_url:
            pytest.skip('На продакшенах и основных краудах playhop и 20 доменов page_url не отправляется')
            # Связано это с тем, что для этих доменов отправлять page_url нет необходимости, так как это "цельные"
            # домены без поддиректорий, в отличие от yandex.com/games. При этом, на стендах этих доменов
            # page_url должен отправляться (чтобы не палить гуглу сомнительные адреса вида pull-xxxxxxx)
    with allure.step('Открытие страницы каталога или игры'):
        driver.get(config.start_url(url=get_page_type_to_open_com_url(config, page_type), custom_tld=custom_tld))
        page_class(driver)
    with allure.step('Проверка наличия в googletag корректного page_url'):
        wait_for_googletag_ready(driver)
        page_url = get_pubads_page_url(driver)
        expected_domain = get_domain(driver.current_url)
        assert page_url == expected_domain, f'Домен в page_url={page_url} не соответствует ожидаемому {expected_domain}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize(
    'place',
    ['tag_feed', 'search_page', 'developer_page', 'category_feed'],
)
@allure.description(test_eu_only_adv_is_presented_in_catalogue_pages_mapping)
@allure.severity(severity_level='CRITICAL')
def test_eu_only_adv_is_presented_in_catalogue_pages(driver, config, place, final_search_for_adv_error):
    params = get_flag_for_test_adv_blocks(InternationalAdvTypes.CATALOGUE_ADV)
    # main страница тестируются в test_adv_is_clickable_and_redirect_to_new_tab
    catalogue_page = open_catalogue_page_by_place(
        driver, config, place, lang=driver.service_config.default_int_lang, params=params
    )
    catalogue_page.check_google_adv_with_retries()
    catalogue_page.check_adv_block_placement_in_feed(place)
