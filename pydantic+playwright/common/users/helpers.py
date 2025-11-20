from enum import Enum
from http import HTTPStatus
from typing import Any

import allure

from common.common.api_client import ApiClient
from common.common.db_client import DbClient
from common.common.passport_client import PassportClient
from common.pg_queries.queries import AppformQueries
from common.users.test_data import (
    VatRate,
    get_read_only_user,
)
from config import conf
from faker.generator import random
from psycopg2.extras import RealDictCursor
from requests import Response


class UsersEndpoints(Enum):
    REMOVE_USER_BACKEND = "/assessors/real_tie_up_loose_ends/{user_name}/?session_id=fakesession:{session_id}"
    REMOVE_USER_FRONTEND = "/v2/assessors/delete/?login={user_name}"
    SETTINGS_FORM = "/users/settings/settings_form/"
    SUBMIT_SETTINGS = "/users/settings/submit_settings/"


class AdminUser:
    def __init__(self, url: str):
        self.api = ApiClient(base_url=url)

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @staticmethod
    def get_user_by_lang(lang: str):
        return conf.users.administrator if lang == "ru" else conf.users.administrator_2

    def set_admin_cookies(self, lang: str = "ru"):
        user = get_read_only_user(user=self.get_user_by_lang(lang))
        self.api.cookie_jar = PassportClient().authorize(user=user).cookies
        # for CSRF token
        self.api.get(path="/", status_code=HTTPStatus.NOT_FOUND)
        self.api.cookie_jar.update(self.api.latest_request.cookies)

    def _remove_user(self, user_name: str) -> Response:
        return self.api.delete(
            path=UsersEndpoints.REMOVE_USER_BACKEND.value.format(
                user_name=user_name, session_id=conf.users.administrator.login
            ),
            headers=self.get_headers,
        )

    @allure.step("Удаление пользователя {user_name}")
    def remove_user(self, user_name: str) -> None:
        try:
            self._remove_user(user_name=user_name)
        except AssertionError:
            assert (
                self.api.latest_request.status_code == HTTPStatus.NOT_FOUND
            ), f"Произошла ошибка при удалении пользователя {self.api.latest_request.text}"


class Users:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str,
        lang: str | None = None,
    ) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.lang = lang or "RU"
        self.fake_login = fake_login
        self.additional_params = dict(
            session_id=f"fakesession:{self.fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение формы настроек пользователя")
    def get_settings_form(self):
        return self.api.get(
            path=UsersEndpoints.SETTINGS_FORM.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
        ).json()["data"]

    @allure.step("Сохранение настроек пользователя")
    def submit_settings(self, data: dict):
        self.api.post(
            path=UsersEndpoints.SUBMIT_SETTINGS.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=data,
        )

    @allure.step("Изменить ставку НДС")
    def change_vat_rate(self) -> int:
        form = self.get_settings_form()
        self._set_new_vat_rate(form)
        self.submit_settings(data=form)
        return form["vat_rate"]

    @allure.step("Проверка ставки НДС")
    def check_set_vat_rate(self):
        expected_vat_rate = self.change_vat_rate()
        with DbClient(cursor_factory=RealDictCursor) as db:
            vat_rate = db.select_all(
                query=AppformQueries.RESIDENT_LEGAL_BLOCK.get_query(
                    login=self.fake_login
                )
            )[0]["vat_rate_id"]
        assert vat_rate == expected_vat_rate, "Ставка НДС не равно ожидаемой"

    @staticmethod
    def _set_new_vat_rate(form: dict) -> dict:
        vat_rate = form["vat_rate"]
        new_vat_rate = random.choice(
            [rate for rate in VatRate.get_vat_rates() if rate.value != vat_rate]
        )
        form["vat_rate"] = new_vat_rate.value
        return form
