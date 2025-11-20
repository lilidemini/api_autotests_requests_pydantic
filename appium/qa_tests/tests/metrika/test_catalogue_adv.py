import random

import allure
import pytest

from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from utilities.catalogue.utils import get_catalogue_adv_locator
from utilities.common.utils import get_rsya_adv_mocks_dict
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import MAIN_SERVICES, ServiceNames
from mapping.metrika.catalogue_adv_mapping import (
    test_metrika_adv_logs_catalogue_mapping,
    test_metrika_grid_adv_logs_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from utilities.metrika.request_and_metrika import (
    check_multiple_logs_by_regex,
    get_metrika_logs,
    get_one_specific_post_data_event,
    check_adv_logs_for_additional_data,
    checks_expected_fields_in_log_not_empty,
)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_metrika_adv_logs_catalogue_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_metrika_adv_logs_catalogue(driver, config, lang, platform):
    expected_provider = 'provider=yandex'
    events_to_check = [
        ('adv_try_open', expected_provider),
        ('adv_demand', expected_provider),
        ('adv_request', expected_provider),
        ('adv_response', expected_provider),
        ('adv_show', expected_provider),
    ]
    with allure.step('Открытие категории "Аркада" на странице каталога'):
        driver.get(config.start_url(lang, url=config.ARCADE_URL, metrika_debug=True, params=get_rsya_adv_mocks_dict()))
        catalogue_page = CataloguePage(driver)
    catalogue_page.scroll_screen_for_ad_block_visible(ad_block_locator=get_catalogue_adv_locator(driver))
    _, _, _, _, adv_show_logs = check_adv_logs_for_additional_data(
        driver, event_param_list=events_to_check, tag_type='catalog'
    )
    random_adv_show_log = random.choice(adv_show_logs)
    checks_expected_fields_in_log_not_empty(fields_to_check=('request_id', 'rtx_reqid'), log_data=random_adv_show_log)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_metrika_grid_adv_logs_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_grid_adv_logs(driver, config):
    show_log = 'adv_show'
    events = ['adv_request', 'adv_response', 'adv_demand', 'adv_try_open', show_log]
    adv_block_id = 'R-I-9348944-1' if driver.games_service == ServiceNames.YANDEX else 'R-I-394969-44'
    pattern_to_find = f'type={show_log}/tag=feed_grid'

    with allure.step('Открытие страницы каталога (с моками)'):
        driver.get(config.start_url(metrika_debug=True, params=get_rsya_adv_mocks_dict()))
        catalogue_page = CataloguePage(driver)
    catalogue_page.wait_for_grid_adv()
    logs = get_metrika_logs(driver)
    check_multiple_logs_by_regex(driver, pattern='type={}/tag=feed_grid', events_to_check=events, logs=logs)
    with allure.step(f'Проверим на примере {show_log} все нужные поля в данных лога'):
        expected_event_log = get_one_specific_post_data_event(
            driver, in_post_data=pattern_to_find, in_url=pattern_to_find, logs=logs
        )
        soft_assert = SoftAsserts()
        for expected_data in ['provider=yandex', f'adv_block_id={adv_block_id}/', 'advtype=yandex']:
            soft_assert.assert_in(
                expected_data,
                expected_event_log,
                message=f'Не нашли {expected_data} в postData логе {pattern_to_find}, проверить вручную',
            )
        soft_assert.assert_all()
