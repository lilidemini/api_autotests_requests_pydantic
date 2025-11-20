import allure
import datetime
import json
import time

from data.clid_gclid import PartnerLocalStorageValues
from utilities.partners_ids.clid_methods import get_ls_partner_object
from utilities.metrika.request_and_metrika import get_metrika_logs


@allure.step('Меняем в local storage значение gclid setupTime на {expected_timedelta} дней')
def set_custom_gclid_date_from_now(driver, local_storage, current_gclid_value, expected_timedelta):
    new_delta_datetime = datetime.datetime.now() - datetime.timedelta(days=expected_timedelta)
    new_formatted_datetime = int(new_delta_datetime.timestamp() * 1000)
    current_gclid_value['setupTime'] = new_formatted_datetime
    local_storage.set('yandexGames_gclid', json.dumps(current_gclid_value))
    driver.refresh()
    get_metrika_logs(driver)  # сборка устаревших логов (чтобы не поймать их в самом тесте)


@allure.step('Получение объекта gclid из local storage')
def get_gclid_object(driver):
    return get_ls_partner_object(driver, ls_name=PartnerLocalStorageValues.GCLID)


def get_gclid_value(gclid_object):
    if not gclid_object:
        gclid_object = {}
    return gclid_object.get('gclid', None)


def check_gclid_value_is_equal(gclid_object, value):
    actual_gclid_value = get_gclid_value(gclid_object)
    assert actual_gclid_value == value, f'Значение gclid "{actual_gclid_value}" отлично от ожидаемого "{value}"'


def check_gclid_value_is_not_equal(gclid_object, value):
    actual_gclid_value = get_gclid_value(gclid_object)
    assert actual_gclid_value != value, f'Значение gclid совпадает с {value} (должны быть разными)'


def get_setup_time(gclid_object):
    if not gclid_object:
        gclid_object = {}
    setup_time = gclid_object.get('setupTime', None)
    result = setup_time / 1000 if setup_time is not None else setup_time
    with allure.step('Получение gclid setupTime значения'):
        allure.attach(str(result), 'gclid setupTime в local storage', allure.attachment_type.TEXT)
    return result


def is_fresh_setup_time(gclid_object):
    """Данный метод используется, чтобы удостовериться, что между перезаписью клида на новый/пустой прошло не так много времени.
    100 секунд - взято с потолка, но если diff_time будет больше этого времени, то скорее всего, со стендом/продакшеном что-то не так
    """
    setup_time = get_setup_time(gclid_object)
    assert setup_time, 'В local storage отсутствует setupTime'
    diff_time = time.time() - setup_time
    allure.attach(str(diff_time), 'diff time', allure.attachment_type.TEXT)
    return 0 <= diff_time < 100


@allure.step('Проверяем, что gclid сохранен в local storage со свежим setup time')
def check_gclid_is_expected_and_fresh(driver, expected_gclid_value):
    gclid_object = get_gclid_object(driver)
    check_gclid_value_is_equal(gclid_object, expected_gclid_value)
    assert is_fresh_setup_time(gclid_object), 'Время перезаписи gclid слишком большое, надо проверить setupTime'


@allure.step('Проверяем, что gclid сохранен в local storage со старым setup time и не был удален')
def check_gclid_wasnt_dropped_from_page(driver, initial_gclid_value, initial_gclid_setup_time):
    gclid_object = get_gclid_object(driver)
    check_gclid_value_is_equal(gclid_object, initial_gclid_value)
    assert initial_gclid_setup_time == get_setup_time(
        gclid_object
    ), f'Параметр setupTime не равен {initial_gclid_setup_time}'
    assert is_fresh_setup_time(gclid_object), 'Время перезаписи gclid слишком большое, надо проверить setupTime'
