import json

import allure

from data.services_config_data import MAIN_SERVICES
from utilities.common.utils import error_with_attach
from utilities.metrika.request_and_metrika import get_specific_request


@allure.step('Ищем {in_url} и проверяем, что словарь site-info не пустой')
def get_request_and_check_site_info(driver, in_url):
    site_info_prefix = 'site-info='
    log = get_specific_request(driver, in_url=in_url)
    if driver.games_service in MAIN_SERVICES:
        assert 'postData' in log, 'Запрос не содержит "postData"'
        payload = log['postData']
        assert payload.startswith(site_info_prefix), error_with_attach(
            f'postData должна начинаться с {site_info_prefix}', log
        )
        site_info = payload[len(site_info_prefix) :]
    else:
        payload = log['url']
        assert site_info_prefix in payload, error_with_attach(f'url должна содержать {site_info_prefix}', log)
        site_info = payload.split('site-info=')[1].split('&')[0]
    assert len(json.loads(site_info)) > 0, error_with_attach('Site info пуст', log)
