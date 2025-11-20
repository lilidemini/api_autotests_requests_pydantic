from contextlib import contextmanager

import allure

from common.appform.test_data.form_types_data import FormTypesData
from common.common.base_enums import UrlPath
from common.common.db_client import DbClient
from common.pg_queries.queries import AppformQueries
from config import conf
from partner_bloggers.backend.registration.test_data import FORM_TYPE_TABLE_MAPPING


@contextmanager
def switch_to_distribution_env():
    """Переключает окружение с pb на di для регистрации пользователя в Дистрибуции"""
    pb_base_url = conf.base_url
    pb_backend_url = conf.backend_url
    try:
        conf.base_url = pb_base_url.replace(
            UrlPath.PARTNER_BLOGGERS, UrlPath.DISTRIBUTION
        )
        conf.backend_url = pb_backend_url.replace(
            UrlPath.PARTNER_BLOGGERS, UrlPath.DISTRIBUTION
        )
        yield
    finally:
        conf.base_url = pb_base_url
        conf.backend_url = pb_backend_url


@allure.step("Изменение ИНН в анкете в БД")
def update_appform_inn(form_type: FormTypesData, login: str) -> None:
    query = AppformQueries.UPDATE_SIGN_UP_INN.get_query(
        login=login, **FORM_TYPE_TABLE_MAPPING.get(form_type)
    )
    with DbClient() as db:
        db.cursor.execute(query=query)


@allure.step("Удаление анкет по ИНН в БД")
def delete_appforms_by_inn(form_type: FormTypesData) -> None:
    query = AppformQueries.DELETE_SIGN_UP_BLOCK_BY_INN.get_query(
        **FORM_TYPE_TABLE_MAPPING.get(form_type)
    )
    with DbClient() as db:
        db.cursor.execute(query=query)
