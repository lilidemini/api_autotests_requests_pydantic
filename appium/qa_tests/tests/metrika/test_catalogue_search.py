import allure
import pytest

from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import DISTRIB_SERVICES, MAIN_SERVICES, ServiceNames
from locators.catalogue_page_locators import CataloguePageLocators
from mapping.metrika.catalogue_search_mapping import (
    test_metrika_search_button_click_mapping,
    test_metrika_position_input_mapping,
    test_metrika_search_input_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.external_pages import ExternalPage
from utilities.common.utils import error_with_attach
from utilities.metrika.request_and_metrika import (
    wait_metrika_request_sent,
    get_requests_by_post_data,
)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_search_button_click_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_search_button_click(driver, lang, config, platform):
    metrika_event = 'search_button_click'
    with allure.step('Открытие каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    catalogue_page.search_games('test')
    wait_metrika_request_sent(driver, in_url=metrika_event)


@allure.description('Переход из поисковика и проверка события type=visit')
@allure.severity(severity_level='NORMAL')
@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_metrika_logging_traffic_from_an_external_site(driver, config, lang):
    search_query = driver.service_config.url_base if driver.is_int_service else 'yandex+games'
    replacement_url = config.start_url(metrika_debug=True)
    with allure.step('Открытие страницы поисковой выдачи'):
        driver.get(config.start_url(url='https://yandex.ru/search/?text=' + search_query))
        search_page = ExternalPage(driver)
    ref_url = search_page.get_ref_url(config)
    search_page.open_games_from_search_engine(replacement_url)
    expected_log = f'type=visit/HTTP_REFERER={ref_url}/url={replacement_url}'
    log_for_search = get_requests_by_post_data(driver, in_post_data='type=visit')[0]
    with allure.step('Проверяем логи и запрос с "type=visit"'):
        assert expected_log in log_for_search, error_with_attach(
            f'Лог "{expected_log}" не найден среди логов', log_for_search
        )


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_metrika_search_input_mapping)
def test_metrika_search_input(driver, config, final_search_for_adv_error):
    expected_log = 'type=search/reason=request/search_query=привет'
    with allure.step('Открытие каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    catalogue_page.search_games('привет')
    wait_metrika_request_sent(driver, in_post_data=expected_log)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES, *DISTRIB_SERVICES)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_metrika_position_input_mapping)
def test_metrika_position_input(driver, config, final_search_for_adv_error):
    expected_log = 'type=search/reason=click/position=input'
    with allure.step('Открытие каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    with allure.step('Клик в поле поиска'):
        catalogue_page.element_clickable(CataloguePageLocators.SEARCH_INPUT).click()
    wait_metrika_request_sent(driver, in_post_data=expected_log)
