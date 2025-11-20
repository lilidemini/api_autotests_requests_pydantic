import json

import allure
import pytest

from pages.catalogue.catalogue_pages import CataloguePage
from utilities.common.local_storage import LocalStorage
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import INT_SERVICES, ServiceNames

EXP_PARAMS = {'flags': json.dumps({'use_gamesuid_by_redirect': True})}


@pytest.mark.applicable_services(*INT_SERVICES)
@allure.description('Проставление куки gamesuid/gamesuid_check при первом входе на межнар домен')
@allure.severity(severity_level='NORMAL')
def test_gamesuid_cookie(driver, config):
    with allure.step('Открытие каталога'):
        driver.get(config.start_url(params=EXP_PARAMS))
        CataloguePage(driver)
    cookie_value = driver.get_cookie_value(cookie_name='gamesuid')
    ls_value = LocalStorage(driver).get(f'{driver.games_service}_gamesuid')
    assert driver.get_cookie_value('gamesuid_check') == '1', 'Отсутствует кука gamesuid_check со значением 1!'
    assert json.loads(ls_value).get('gamesuid') == cookie_value, 'Значения куки gamesuid и в local storage различаются!'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Отсутствие куки gamesuid/gamesuid_check для yandex домена')
@allure.severity(severity_level='NORMAL')
def test_no_gamesuid_cookie_on_yandex(driver, config, lang):
    with allure.step('Открытие каталога'):
        driver.get(config.start_url(lang=lang, params=EXP_PARAMS))
        CataloguePage(driver)
    assert not driver.get_cookie('gamesuid_check'), 'Для Yandex должны отсутствовать куки gamesuid'
    assert not driver.get_cookie('gamesuid'), 'Для Yandex должны отсутствовать куки gamesuid'
    assert not LocalStorage(driver).get(
        f'{driver.games_service}_gamesuid'
    ), 'Для Yandex должны отсутствовать куки gamesuid'
