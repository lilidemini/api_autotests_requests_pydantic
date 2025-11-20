import json

from enum import Enum
from typing import Any

import allure

from common.common.api_client import ApiClient
from common.common.base_models import PassportUserStructure
from common.common.db_client import DbClient
from common.core.clids.models import (
    AutogenInfoModel,
    ClidsPacksSetsModel,
    Item,
    PlaceCLidsAndPages,
    ReportClidsModel,
    ReportClidsResponse,
    build_autogen_info_model,
)
from common.core.clids.test_data import (
    Dimensions,
    DimensionType,
    ExpectedAutogenData,
    Filters,
)
from common.pg_queries.queries import ClidsQueries
from common.places.models import PlaceStatusEnum
from common.services.test_data import Service
from common.users.db_actions import User
from common.users.test_data import get_fake_login_user
from config import conf
from psycopg2.extras import (
    RealDictCursor,
    RealDictRow,
)

DEFAULT_REPORT_ID = "clids"


class ClidsEndpoints(Enum):
    REPORT_CLIDS = "/api/v2/products/{id}/report_clids/"


class ClidsApi:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str | None = None,
    ) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.fake_login = fake_login
        self.additional_params = dict(session_id=f"fakesession:{self.fake_login}")

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение отчета по клидам")
    def report_clids(
        self,
        service: Service,
        dimensions: list[Dimensions],
        filters: list[Filters],
        **kwargs,
    ) -> ClidsPacksSetsModel:
        data = ReportClidsModel(
            dimensions=[dimension.value.label for dimension in dimensions],
            filters=["AND", self._prepare_filters(filters=filters, service=service)],
        )
        data = json.dumps(data.dict(exclude_none=True))
        response = self.api.post(
            path=ClidsEndpoints.REPORT_CLIDS.value.format(id=DEFAULT_REPORT_ID),
            headers=self.get_headers,
            additional_params=self.additional_params | {"data": data},
            **kwargs,
        ).json()
        return response if kwargs else ReportClidsResponse(**response).data

    @allure.step("Проверка получения отчета по клидам")
    def check_report_clids(
        self, service: Service, dimensions: list[Dimensions], filters: list[Filters]
    ):
        (
            expected_clids,
            expected_sets,
            expected_packs,
        ) = self.prepare_expected_report_data(
            dimensions=dimensions, service=service, filters=filters
        )
        actual_report = self.report_clids(
            dimensions=dimensions, service=service, filters=filters
        )
        actual_report.clids.sort(key=lambda x: x[0].value)
        actual_report.sets.sort(key=lambda x: x[0].value)
        actual_report.packs.sort(key=lambda x: x[0].value)

        assert actual_report.clids == expected_clids, "Клиды не совпадают"
        assert actual_report.sets == expected_sets, "Сеты не совпадают"
        assert actual_report.packs == expected_packs, "Пакеты не совпадают"

    def prepare_expected_report_data(
        self,
        dimensions: list[Dimensions],
        service: Service,
        filters: list[Filters],
    ) -> tuple:
        user = User(structure=get_fake_login_user(self.fake_login))
        place_status = (
            PlaceStatusEnum.ACCEPTED
            if any(
                _filter in filters for _filter in [Filters.CONTRACT, Filters.PAYABLE]
            )
            else None
        )
        expected_clids = self._prepare_expected_report_data(
            dimensions,
            dimension_type=DimensionType.CLID,
            db_data=user.get_user_clids(service=service, place_status=place_status),
        )
        expected_sets = self._prepare_expected_report_data(
            dimensions,
            dimension_type=DimensionType.SET,
            db_data=user.get_user_sets(service=service, place_status=place_status),
        )
        expected_packs = self._prepare_expected_report_data(
            dimensions,
            dimension_type=DimensionType.PACK,
            db_data=user.get_user_packs(service=service, place_status=place_status),
        )
        return expected_clids, expected_sets, expected_packs

    @staticmethod
    def _prepare_expected_report_data(
        all_dimensions: list[Dimensions],
        dimension_type: DimensionType,
        db_data: list[RealDictRow],
    ) -> list[list[Item]]:
        expected_data = []
        dimensions_by_type = [
            dimension
            for dimension in all_dimensions
            if dimension.value.type == dimension_type
        ]
        if dimensions_by_type:
            for data in db_data:
                dimensions = [
                    Item(
                        name=dimension.value.label,
                        value=data.get(dimension.value.db_field),
                    )
                    for dimension in dimensions_by_type
                ]
                expected_data.append(dimensions)
        expected_data.sort(key=lambda x: x[0].value)
        return expected_data

    def _prepare_filters(self, filters: list[Filters], service: Service) -> list:
        for _filter in filters:
            match _filter:
                case Filters.LOGIN:
                    _filter.value.value = self.fake_login
                case Filters.CLID_TYPE:
                    clid_type = User(
                        structure=get_fake_login_user(self.fake_login)
                    ).get_clid_types(program_id=service.value)
                    _filter.value.value = [_type["id"] for _type in clid_type]
                case _:
                    _filter.value.value = 0
        return [
            [_filter.value.label, _filter.value.symbol, _filter.value.value]
            for _filter in filters
        ]


@allure.step("Получение клидов для подключенного сервиса из бд")
def get_user_autogen_info(login: str, service_id: int) -> list[AutogenInfoModel]:
    with DbClient() as db:
        query = ClidsQueries.USER_AUTOGEN_INFO.get_query(
            login=login, service_id=service_id
        )
        return [build_autogen_info_model(el) for el in db.select_all(query)]


@allure.step("Получение актуального шаблона автогена из бд")
def get_autogen_info(service_id: int) -> list[AutogenInfoModel]:
    with DbClient() as db:
        query = ClidsQueries.AUTOGEN_INFO.get_query(service_id=service_id)
        return [build_autogen_info_model(el) for el in db.select_all(query)]


@allure.step("Получение клидов и пейджей для площадки")
def get_user_clids_and_pages(
    place_id: int, service: Service
) -> list[PlaceCLidsAndPages]:
    with DbClient(cursor_factory=RealDictCursor) as db:
        rows = db.select_all(
            query=ClidsQueries.CLIDS_AND_PAGES_BY_PLACE_ID.get_query(
                place_id=place_id, service_id=service
            )
        )
    return [PlaceCLidsAndPages(**row) for row in rows]


@allure.step("Проверка соответствия сгенерированных клидов ожидаемому шаблону")
def validate_autogen_info(
    actual_structure: list[AutogenInfoModel], expected_structure: ExpectedAutogenData
):
    assert len(actual_structure) == len(
        expected_structure.value
    ), f"Количество элементов в шаблоне не равно ожидаемому {actual_structure} != {expected_structure.value}"
    assert all(
        act_st == exp_st
        for act_st, exp_st in zip(
            actual_structure, expected_structure.value, strict=True
        )
    ), f"Шаблон не равен ожидаемому {actual_structure} != {expected_structure.value}"


@allure.step("Проверка сгенерированных клидов пользователя")
def check_user_autogen_info(user: PassportUserStructure, service: Service):
    User(user).wait_until_clids_generated(service=service)
    validate_autogen_info(
        actual_structure=get_user_autogen_info(
            login=user.login, service_id=service.value
        ),
        expected_structure=ExpectedAutogenData.get_expected_autogen_data(service.name),
    )
