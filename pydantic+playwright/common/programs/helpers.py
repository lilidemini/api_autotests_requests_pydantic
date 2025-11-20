from enum import Enum

import allure

from common.common.api_client import ApiClient
from common.programs.models import ProgramModel
from common.services.test_data import Service
from config import conf


class ProgramEndpoints(Enum):
    CONNECT_PROGRAM = "/onboarding/tile/cpa_connect/"


class Programs:
    def __init__(
        self, api_client: ApiClient, fake_login: str, lang: str | None = None
    ) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.lang = lang or "RU"
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @allure.step("Подключение программы к площадке")
    def connect_to_programs(self, services: list[Service], place_id: int):
        for service in services:
            self.api.post(
                path=ProgramEndpoints.CONNECT_PROGRAM.value,
                headers=self.api.get_headers,
                additional_params=self.additional_params,
                json={
                    "program": service.value,
                    "place_id": place_id,
                },
            )

    @allure.step("Подключение новых программ")
    def connect_multiple_programs(
        self, programs: list[ProgramModel, ...], place_id: int
    ) -> None:
        for program in programs:
            self.api.post(
                path=ProgramEndpoints.CONNECT_PROGRAM.value,
                headers=self.api.get_headers,
                additional_params=self.additional_params,
                json={
                    "program": program.id,
                    "place_id": place_id,
                },
            )
