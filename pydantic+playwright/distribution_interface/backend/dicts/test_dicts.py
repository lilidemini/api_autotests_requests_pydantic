import allure
import pytest

from common.dicts.helpers import Dicts
from common.dicts.test_data import (
    ALL_DICTS,
    COMMON_PARTNERS_DICTS,
    DISTRIBUTION_PARTNERS_DICTS,
)
from config import conf


@allure.id(17966)
@allure.title("Проверка доступности словарей под ролью администратор - {login}")
@pytest.mark.smoke
@pytest.mark.parametrize("login", [conf.users.administrator.login])
def test_available_dicts(get_dev_client, login):
    dict_helper = Dicts(api_client=get_dev_client, fake_login=login)
    all_available_dicts = frozenset(dict_helper.get_all_available_dicts())
    assert (
        all_available_dicts == ALL_DICTS
    ), f"Админу недоступны словари {ALL_DICTS.difference(all_available_dicts)}"


@allure.id(17965)
@allure.title("Проверка доступности словарей под ролью партнера - {login}")
@pytest.mark.smoke
@pytest.mark.parametrize("login", ["regmarkets2"])
def test_available_common_dicts_partner(get_dev_client, login):
    dict_helper = Dicts(api_client=get_dev_client, fake_login=login)
    all_available_dicts = frozenset(dict_helper.get_all_available_dicts())
    assert (
        all_available_dicts == COMMON_PARTNERS_DICTS
    ), f"Партнеру доступны лишние словари {all_available_dicts.difference(COMMON_PARTNERS_DICTS)}"


@allure.id(17967)
@allure.title(
    "Проверка доступности доп.словарей под ролью Партнер Дистрибуции - {login}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    "login",
    [
        "vkontaktedj-partner",
        "drpsu",
        "bq-mobile",
        "printscreenninja",
        "ucweb-partner",
    ],
)
def test_available_distribution_dicts_partner(get_dev_client, login):
    dict_helper = Dicts(api_client=get_dev_client, fake_login=login)
    all_available_dicts = frozenset(dict_helper.get_all_available_dicts())
    assert all_available_dicts == COMMON_PARTNERS_DICTS | DISTRIBUTION_PARTNERS_DICTS, (
        f"Партнеру доступны лишние словари "
        f"{all_available_dicts.difference(COMMON_PARTNERS_DICTS | DISTRIBUTION_PARTNERS_DICTS)}"
    )


@allure.id(17964)
@allure.title(
    "Проверка соответствия значений по словарям в БД {db_table} и АПИ {dict_name}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("dict_name", "db_table"),
    [
        ("adnetwork", "distribution_dict_adnetworks"),
        ("browser", "distribution_dict_browser"),
        ("channel", "distribution_dict_channel"),
        ("clid_type", "distribution_dict_clid_type"),
        ("event_country", "distribution_dict_countries_expanded"),
        ("country", "distribution_dict_country"),
        ("currency", "currencies"),
        ("device_type", "distribution_dict_device_types"),
        ("download", "distribution_dict_download"),
        ("payable", "distribution_dict_payable"),
        ("pay_type", "distribution_dict_pay_type"),
        ("soft", "distribution_dict_soft"),
        ("traffic", "distribution_dict_traffic"),
    ],
)
def test_all_dicts_values(get_dev_client, db_table, dict_name):
    dict_helper = Dicts(
        api_client=get_dev_client, fake_login=conf.users.administrator.login
    )
    actual_data = dict_helper.get_values_by_dict_name(dict_name=dict_name)
    expected_data = dict_helper.get_values_from_db(db_table=db_table)
    assert (
        actual_data == expected_data
    ), f"Полученные значения из api != ожидаемым из базы  {actual_data} != {expected_data}"
