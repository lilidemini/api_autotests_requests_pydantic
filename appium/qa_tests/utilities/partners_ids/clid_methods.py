"""Модуль с описанием методов, используемых в тестах клидов"""

import allure
import json
import time

from retry import retry
from selenium.common.exceptions import WebDriverException

from data.clid_gclid import PartnerLocalStorageValues
from utilities.common.local_storage import LocalStorage


@retry(WebDriverException, tries=2, delay=0, logger=None)
def get_ls_partner_object(driver, ls_name: PartnerLocalStorageValues):
    ls = LocalStorage(driver)
    partner_object_str = ls.get(ls_name)

    if partner_object_str is None:
        return None
    return json.loads(partner_object_str)


@allure.step('Получение объекта clid из local storage')
def get_clid_object(driver):
    return get_ls_partner_object(driver, ls_name=PartnerLocalStorageValues.CLID)


@allure.step('Получение значения clid из clid object')
def clid_value(clid_object):
    if not clid_object:
        clid_object = {}
    clid = clid_object.get('catalog', {}).get('clid', None)
    with allure.step('clid value'):
        allure.attach(str(clid), 'clid value', allure.attachment_type.TEXT)
    return clid


@allure.step('Сравнение значения clid с ожидаемым {value}')
def check_clid_value_is_equal(clid_object, value):
    actual_clid_value = clid_value(clid_object)
    assert actual_clid_value == value, f'Значение параметра clid "{actual_clid_value}" отлично от ожидаемого "{value}"'


@allure.step('Получение значения clid setup time')
def setup_time(clid_object):
    if not clid_object:
        clid_object = {}
    setup_time = clid_object.get('catalog', {}).get('setupTime', None)
    result = setup_time / 1000 if setup_time is not None else setup_time
    with allure.step('Getting clid setup time'):
        allure.attach(str(result), 'clid setup time in local storage', allure.attachment_type.TEXT)

    return result


@allure.step('Проверка время перезаписи clid')
def is_fresh_setup_time(clid_object):
    """Данный метод используется, чтобы удостовериться, что между перезаписью клида на новый/пустой прошло не так много времени.
    100 секунд - взято с потолка, но если diff_time будет больше этого времени, то скорее всего, со стендом/продакшеном что-то не так
    """
    current_setup_time = setup_time(clid_object)
    assert current_setup_time, 'В local storage отсутствует setupTime'
    diff_time = time.time() - current_setup_time
    allure.attach(str(diff_time), 'diff time', allure.attachment_type.TEXT)
    return 0 <= diff_time < 100
