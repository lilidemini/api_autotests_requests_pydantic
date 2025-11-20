import allure
import pytest

from data.games import GAME_HEDGIES_APP_ID
from data.promocodes import PROMOCODE_FOR_NO_ADS_1212_PROD, PROMOCODE_FOR_NO_ADS_1212_TEST
from mapping.promocodes.promocodes_mapping import (
    test_activation_promocode_from_game_with_code_custom_exp_954421_mapping,
    test_activation_promocode_from_another_game_custom_exp_954421_mapping,
    test_activation_promocode_from_catalog_entry_sidebar_mapping,
)
from utilities.common.skip_testing_entity import skip_test_by_env
from pages.promocodes_page import Promocodes
from pages.catalogue.catalogue_pages import CataloguePage
from data.services_config_data import DEFAULT_SERVICE_LIST
from locators.promocodes_locators import PromocodesLocators


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'validation_values',
    ['promocode', 'promocode1', 'PROMOCODE', 'PROMOCODE1', 'PROMOCODE_12_test'],
    ids=[
        'lowercase',
        'lowercase-digits',
        'uppercase',
        'uppercase-digits',
        'mixed_case-symbols-digits',
    ],
)
@allure.description('Валидация промокодов')
@allure.severity(severity_level='CRITICAL')
def test_promocodes_validation(driver, config, platform, validation_values):
    params = {'promocode': validation_values}
    with allure.step('Переходим на страницу каталога'):
        driver.get(config.start_url(params=params))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверяем, что видим модалку промокодов'):
        assert catalogue_page.get_visible_element(
            PromocodesLocators.PROMOCODES_VALIDATION_FORM
        ), 'Модальное окно для промокодов отсутствует'
    with allure.step('Проверяем, что значение параметра в урле равно значению в поле для ввода промокода'):
        text_from_input = catalogue_page.get_visible_element(PromocodesLocators.PROMOCODES_INPUT).get_attribute('value')
        assert (
            text_from_input == validation_values
        ), f'Значение в поле для ввода {text_from_input} вместо {validation_values}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Активация промокода через query-параметр в url')
@allure.severity(severity_level='CRITICAL')
def test_activation_promocode_from_url_param(driver, config, platform):
    query_param = 'promocode='
    if 'prestable' in config.MAIN_URL or 'games-test' in config.MAIN_URL:
        promocode_value = PROMOCODE_FOR_NO_ADS_1212_TEST
    else:
        promocode_value = PROMOCODE_FOR_NO_ADS_1212_PROD
    with allure.step('Открытие страницы каталога с модальным окном промокодов'):
        driver.get(config.start_url(params={'promocode': promocode_value}))
    promocodes_modal = Promocodes(driver)
    promocodes_modal.click_promocodes_using_button()
    with allure.step(f'Проверяем, что query-параметр {query_param} есть в url'):
        assert (
            query_param in driver.current_url
        ), f'В текущем url должен быть query-параметр {query_param}, получили: "{driver.current_url}"'
    with allure.step('Проверяем, что промокод успешно активирован'):
        promocodes_modal.click_promocodes_activate_button()
    with allure.step(f'Проверяем, что query-параметра {query_param} нет в url'):
        assert (
            query_param not in driver.current_url
        ), f'В текущем url не должно быть query-параметра {query_param}, получили: "{driver.current_url}"'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_activation_promocode_from_game_with_code_custom_exp_954421_mapping)
@allure.severity(severity_level='CRITICAL')
def test_activation_promocode_from_game_with_code_custom_exp_954421(driver, config, platform):
    skip_test_by_env(config, ['games-test', 'prestable'], reason='Реверс хиткоста не работает на тестовых окружениях')
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(url=config.GAME_URL_1212))
        promocodes_modal = Promocodes(driver)
        promocodes_modal.activate_promocode_on_game_page(config, PROMOCODE_FOR_NO_ADS_1212_PROD)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_activation_promocode_from_another_game_custom_exp_954421_mapping)
@allure.severity(severity_level='CRITICAL')
def test_activation_promocode_from_another_game_custom_exp_954421(driver, config, platform):
    skip_test_by_env(config, ['games-test', 'prestable'], reason='Реверс хиткоста не работает на тестовых окружениях')
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(game_id=GAME_HEDGIES_APP_ID))
        promocodes_modal = Promocodes(driver)
        promocodes_modal.activate_promocode_on_game_page(config, PROMOCODE_FOR_NO_ADS_1212_PROD)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_activation_promocode_from_catalog_entry_sidebar_mapping)
@allure.severity(severity_level='CRITICAL')
def test_activation_promocode_from_catalog_entry_sidebar(driver, config, platform):
    if 'prestable' in config.MAIN_URL or 'games-test' in config.MAIN_URL:
        promocode_value = PROMOCODE_FOR_NO_ADS_1212_TEST
    else:
        promocode_value = PROMOCODE_FOR_NO_ADS_1212_PROD
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    catalogue_page.open_sidebar_if_needed()
    catalogue_page.expand_all_categories_and_tags()
    catalogue_page.click_promocodes_button_in_catalogue_sidebar()
    promocodes_modal = Promocodes(driver)
    promocodes_modal.check_promocode_activation(config, promocode_value)
