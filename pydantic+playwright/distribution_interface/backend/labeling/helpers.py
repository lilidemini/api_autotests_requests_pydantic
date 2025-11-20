import random

from typing import Any

import allure

from common.common.api_client import ApiClient
from common.common.db_client import DbClient
from common.common.utills import to_pythonic_dict
from common.pg_queries.queries import CreativesQueries
from common.services.test_data import Service
from config import conf
from psycopg2.extras import RealDictCursor

from distribution_interface.backend.labeling.models import (
    CreateCreativeNegativeResponse,
    CreateCreativeResponse,
    CreatedCreative,
    CreativesResponse,
    PlacesForCreativeResponse,
    SignupFillResponse,
    UpdateCreativeResponse,
    build_create_creative_request_body,
    build_signup_fill_request_body,
    build_update_creative_request_body,
)
from distribution_interface.backend.labeling.test_data import CreativeTasks


class Endpoints:
    CREATIVES = "/audi/creatives/"
    CREATIVE_BY_ID = "/audi/creatives/{creative_id}/"
    PLACES_FOR_CREATIVE = "/audi/creatives/places_for_creative/"
    SIGNUP_FILL = "/api/v2/creatives/signup_fill/"
    CREATIVE_WITH_PRODUCT = "/api/v2/creatives/creative_with_product/"


class Creatives:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str,
        creative_task: CreativeTasks,
        lang: str | None = None,
    ):
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.creative_task = creative_task
        self.lang = lang or "RU"
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение всех креативов пользователя")
    def get_user_creatives(self) -> list:
        response = CreativesResponse(
            **self.api.post(
                path=Endpoints.CREATIVES,
                headers=self.get_headers,
                additional_params=self.additional_params,
            ).json()
        )
        return response.data.results

    @allure.step("Получение площадки и клида для создания креативов")
    def get_places_for_creative(self, service: Service) -> tuple[str, dict]:
        places = PlacesForCreativeResponse(
            **self.api.get(
                path=Endpoints.PLACES_FOR_CREATIVE,
                additional_params=self.additional_params,
            ).json()
        ).data
        program_name = service.get_program_name()
        place = [place for place in places if program_name in place.programs]
        assert place, f"Площадка для сервиса {program_name} не найдена"
        return program_name, place[0].programs[program_name].clids

    @allure.step("Заполнение анкеты для нового пользователя")
    def signup_fill(self, program: str, **kwargs: Any) -> SignupFillResponse:
        return SignupFillResponse(
            **self.api.post(
                path=Endpoints.SIGNUP_FILL,
                headers=self.get_headers,
                additional_params=self.additional_params,
                json=build_signup_fill_request_body(program, self.creative_task),
                **kwargs,
            ).json()
        )

    @allure.step("Создание креатива")
    def create_creative(
        self, program: str, clids: dict, **kwargs: Any
    ) -> CreatedCreative:
        response = self.api.post(
            path=Endpoints.CREATIVE_WITH_PRODUCT,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=build_create_creative_request_body(
                program=program,
                clid=random.choice(list(clids.keys())),
                creative_task=self.creative_task,
            ),
            **kwargs,
        ).json()
        creative = (
            CreateCreativeNegativeResponse(**response)
            if kwargs.get("status_code")
            else CreateCreativeResponse(**response)
        )
        return creative.data

    @allure.step("Редактирование креатива")
    def update_creative(self, creative_id: int, **kwargs: Any) -> dict:
        response = UpdateCreativeResponse(
            **self.api.put(
                path=Endpoints.CREATIVE_BY_ID.format(creative_id=creative_id),
                headers=self.get_headers,
                additional_params=self.additional_params,
                json=build_update_creative_request_body(self.creative_task),
                **kwargs,
            ).json()
        )
        return response.data

    @allure.step("Проверка созданного креатива")
    def validate_created_creative(
        self, program: str, created_creative: CreatedCreative
    ):
        user_creative = next(
            c for c in self.get_user_creatives() if c.token == created_creative.token
        )
        assert (
            user_creative.token
        ), f"Креатив с токеном {created_creative.token} не найден"
        assert created_creative.program == program, "Не указана программа для креатива"

        expected_data = self.creative_task.result
        actual_data = self._get_db_creative_data(user_creative.id)
        items_to_check = {
            header: value
            for header, value in actual_data.items()
            if header in expected_data
        }
        for header, value in items_to_check.items():
            if value:
                assert (
                    value == expected_data[header]
                ), f"Неверное значение {header}={value} у креатива"
            else:
                assert not expected_data[
                    header
                ], f"Не пустое значение {header}={value} у креатива"

    @staticmethod
    @allure.step("Получение данных о креативе из БД")
    def _get_db_creative_data(creative_id: int) -> dict:
        with DbClient(cursor_factory=RealDictCursor) as db:
            db_data = db.get_first_row(
                query=CreativesQueries.GET_DATA.get_query(creative_id=creative_id)
            )
            assert db_data, "Не сохранились данные о созданном креативе"

            creative_data = db_data.get("data")
            assert creative_data, "Пустое поле 'data' у созданного креатива"
            return to_pythonic_dict(creative_data)
