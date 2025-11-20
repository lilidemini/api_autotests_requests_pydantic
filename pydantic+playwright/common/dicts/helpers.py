from __future__ import annotations

from enum import Enum
from typing import Any

import allure

from common.common.api_client import ApiClient
from common.common.db_client import DbClient
from common.pg_queries.queries import CommonQueries


class DictsEndpoints(Enum):
    ALL_DICTS = "/api/v2/dict/"
    CERTAIN_DICT = "/api/v2/dict/{dict_name}/"


class Dicts:
    def __init__(
        self, api_client: ApiClient, fake_login: str, lang: str | None = None
    ) -> None:
        self.api = api_client
        self.lang = lang or "RU"
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение всех доступных словарей")
    def get_all_available_dicts(self) -> list[str, ...]:
        return (
            self.api.get(
                path=DictsEndpoints.ALL_DICTS.value,
                headers=self.get_headers,
                additional_params=self.additional_params,
            )
            .json()
            .get("data", {})
            .get("available_dicts", {})
        )

    @allure.step("Получение значений по словарю {dict_name}")
    def get_values_by_dict_name(self, dict_name: str) -> dict[str, str]:
        return (
            self.api.get(
                path=DictsEndpoints.CERTAIN_DICT.value.format(dict_name=dict_name),
                headers=self.get_headers,
                additional_params=self.additional_params,
            )
            .json()
            .get("data", {})
        )

    @allure.step("Получение значений словаря из таблицы {db_table}")
    def get_values_from_db(self, db_table: str) -> dict[Any, Any]:
        query = CommonQueries.VALUES_FROM_TABLE.get_query(
            lang=self.lang, db_table=db_table
        )
        if db_table == "distribution_dict_soft":
            query += " WHERE NOT is_deleted"
        with DbClient() as db:
            return db.get_dict(query=query)
