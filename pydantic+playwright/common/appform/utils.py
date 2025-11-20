import random

import allure
import pytest

from common.appform.constants import PaymentPatterns
from common.appform.models import CountriesStructure
from common.appform.test_data.form_types_data import FormTypesData
from common.appform.test_data.test_data import (
    EXCLUDED_COUNTRIES,
    RESIDENT_COUNTRY,
)
from common.common.base_enums import FormType
from common.common.db_client import DbClient
from common.pg_queries.queries import (
    AppformQueries,
    CommonQueries,
)
from psycopg2.extras import RealDictCursor


@allure.step("Получение актуальных стран из БД")
def get_countries_from_db(lang: str) -> list[CountriesStructure]:
    with DbClient() as db:
        return [
            CountriesStructure(
                id=row[0],
                label=row[1],
                is_banned=row[2],
            )
            for row in db.select_all(query=CommonQueries.COUNTRIES.get_query(lang=lang))
            if row[0] not in EXCLUDED_COUNTRIES
        ]


@allure.step("Выбор страны")
def select_country(lang: str = "ru", *, is_resident: bool = True) -> CountriesStructure:
    countries = filter(
        lambda x: x.id == RESIDENT_COUNTRY.id
        if is_resident
        else x.id != RESIDENT_COUNTRY.id,
        get_countries_from_db(lang=lang),
    )
    return random.choice(list(countries))


@allure.step("Получение платежных реквизитов")
def get_payment_details(
    form_type: FormType | FormTypesData, pattern: PaymentPatterns | None = None
):
    form_type = (
        form_type
        if isinstance(form_type, FormType)
        else FormType.get_type_by_form_types_data(form_type)
    )
    pattern = pattern or PaymentPatterns.get_pattern_by_form_type(form_type=form_type)
    with DbClient(cursor_factory=RealDictCursor) as db:
        result = db.select_all(
            query=AppformQueries.PAYMENT_DETAILS.get_query(
                form_type_id=form_type.value,
                pattern=pattern.value,
            )
        )
        if not result:
            pytest.skip("Расчетный счет по заданному паттерну не найден")
    return result[0]


@allure.step("Сделать персональные данные заполненными из ЕСИА")
def make_personal_filled_by_esia(login: str) -> None:
    query = AppformQueries.UPDATE_ESIA_DATA.get_query(login=login)
    with DbClient() as db:
        db.cursor.execute(query=query)
