from enum import Enum

import allure

from common.common.api_client import ApiClient
from common.common.base_models import PassportUserStructure
from config import conf
from requests import Response


class PassportEndpoints(Enum):
    AUTHORIZE = "/passport?mode=auth"


class PassportClient(ApiClient):
    def __init__(self) -> None:
        super().__init__(base_url=conf.passport.url)

    @property
    def get_headers(self) -> dict[str, str]:
        return {
            "content-type": "application/x-www-form-urlencoded",
        }

    def authorize(
        self, user: PassportUserStructure, *, secure_data: bool = True
    ) -> Response:
        with allure.step(f"Авторизация под пользователем {user.login} в паспорт"):
            return self.post(
                path=PassportEndpoints.AUTHORIZE.value,
                headers=self.get_headers,
                allow_redirects=False,
                secure_data=secure_data,
                data={
                    "login": user.login,
                    "passwd": user.password,
                },
            )
