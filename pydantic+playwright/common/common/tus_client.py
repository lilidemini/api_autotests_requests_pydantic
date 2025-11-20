from __future__ import annotations

from enum import Enum
from types import SimpleNamespace

import allure

from common.common.api_client import ApiClient
from common.common.base_models import PassportUserStructure
from config import conf


class TusEndpoints(Enum):
    CREATE = "/create_account/portal/"
    BIND_PHONE = "/bind_phone/"
    GET_ACCOUNT = "/get_account/"
    UNLOCK_ACCOUNT = "/unlock_account/"
    REMOVE_ACCOUNT_FROM_TUS = "/remove_account_from_tus/"


class TusClient(ApiClient):
    def __init__(self) -> None:
        super().__init__(base_url=conf.tus.url)
        self.env = conf.tus.env
        self.token = conf.tus_token
        self.tus_consumer = conf.tus.consumer

    @property
    def get_headers(self) -> dict[str, str]:
        return {
            "Authorization": self.token,
            "Content-Type": "application/x-www-form-urlencoded",
        }

    def create_account(self, structure: PassportUserStructure) -> PassportUserStructure:
        with allure.step("Создание новой УЗ в паспорте"):
            self.post(
                path=TusEndpoints.CREATE.value,
                data=structure.dict(),
                headers=self.get_headers,
                secure_data=True,
            )
            return PassportUserStructure(
                **self.latest_request.json(
                    object_hook=lambda d: SimpleNamespace(**d)
                ).account
            )

    def create_account_by_default(self) -> PassportUserStructure:
        with allure.step("Создание новой УЗ в паспорте"):
            self.post(
                path=TusEndpoints.CREATE.value,
                headers=self.get_headers,
                secure_data=True,
                data={
                    "env": self.env,
                    "tus_consumer": self.tus_consumer,
                },
            )
            result = self.latest_request.json(
                object_hook=lambda d: SimpleNamespace(**d)
            ).account
            return PassportUserStructure(
                login=result.login,
                password=result.password,
                firstname=result.firstname,
                lastname=result.lastname,
                language=result.language,
                country=result.country,
                tags=[],
                tus_consumer=self.tus_consumer,
                env=self.env,
            )

    def get_account(
        self, uid: str | None = None, *, ignore_locks: bool = False
    ) -> PassportUserStructure:
        with allure.step("Получение аккаунта из коллекции TUS"):
            try:
                self.get(
                    path=TusEndpoints.GET_ACCOUNT.value,
                    headers=self.get_headers,
                    secure_data=True,
                    params={
                        "env": self.env,
                        "tus_consumer": self.tus_consumer,
                        "ignore_locks": ignore_locks,
                        "lock_duration": 60 * 30,
                        "uid": uid,
                        "with_saved_tags": True,
                    },
                )
            except AssertionError:
                return self.create_account_by_default()
            result = self.latest_request.json(
                object_hook=lambda d: SimpleNamespace(**d)
            ).account
            return PassportUserStructure(
                login=result.login,
                password=result.password,
                firstname="",
                lastname="",
                language="",
                country="",
                tags=result.tags,
                tus_consumer=self.tus_consumer,
                env=self.env,
                uid=result.uid,
            )

    @allure.step("Удаление аккаунта {uid} из очереди автотестов")
    def remove_account_from_tus(self, uid: str) -> None:
        self.get(
            path=TusEndpoints.REMOVE_ACCOUNT_FROM_TUS.value,
            headers=self.get_headers,
            params={
                "uid": uid,
                "env": self.env,
                "tus_consumer": self.tus_consumer,
            },
        )

    @allure.step("Разблокировка доступа к УЗ {uid}")
    def unlock_account(self, uid: str) -> None:
        self.post(
            path=TusEndpoints.UNLOCK_ACCOUNT.value,
            headers=self.get_headers,
            data={
                "uid": uid,
                "env": self.env,
                "tus_consumer": self.tus_consumer,
            },
        )
