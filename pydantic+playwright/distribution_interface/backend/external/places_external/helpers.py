from copy import deepcopy
from enum import Enum
from typing import Any

import allure

from common.assessor.enums import StTransition
from common.common.api_client import ApiClient
from common.common.pg_actions import (
    get_place_statuses,
    get_place_unique_visitors,
    get_user_id,
)
from common.common.utills import generate_random_string
from common.core.clids.helpers import get_user_clids_and_pages
from common.places.constants import PlaceStatus
from common.places.helpers import Places
from common.places.models import (
    PlacesStructure,
    PlaceStatusEnum,
    PlaceStatusStructure,
)
from common.registration.models import TypePlace
from common.registration.utils import get_place_type_prefix
from common.services.test_data import Service
from config import conf

from distribution_interface.backend.external.places_external.models import (
    Clid,
    CreatePlace,
    CreatePlaceModel,
    CreatePlaceResponse,
    Place,
    PlaceRenameModel,
    PlacesForServices,
    PlacesForServicesResponse,
    PlacesResponse,
)


class PlacesExternalEndpoints(Enum):
    PLACES = "/api/v2/places_external/{uid}/"
    RENAME = "/api/v2/places_external/{uid}/rename/"
    CREATE_PLACE = "/api/v2/places_external/{uid}/create_place/"
    RESEND = "/api/v2/places_external/{uid}/resend/{place_id}/"
    PLACES_LIST = "/api/v2/places/"


class PlacesExternal:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str,
        lang: str | None = None,
    ):
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.lang = lang or "ru"
        self.fake_login = fake_login
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение списка площадок")
    def get_places(self, uid: int | None = None, **kwargs: Any) -> list[Place]:
        response = self.api.get(
            path=PlacesExternalEndpoints.PLACES.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        )
        return response if kwargs else PlacesResponse(**response.json()).data

    @allure.step("Получение площадки в нужном статусе")
    def get_place_in_status(self, place_status: PlaceStatus) -> Place:
        place = next(
            (
                _place
                for _place in self.get_places()
                if _place.status == place_status.value
            ),
            None,
        )
        assert place, "Площадка в нужном статусе не найдена"
        return place

    @allure.step("Переименование площадки")
    def rename(self, place_id: int, name: str, uid: int | None = None, **kwargs: Any):
        return self.api.post(
            path=PlacesExternalEndpoints.RENAME.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=PlaceRenameModel(place_id=place_id, name=name).dict(),
            **kwargs,
        ).json()

    @allure.step("Создание площадки")
    def create_place(
        self, body: CreatePlaceModel, uid: int | None = None, **kwargs: Any
    ) -> CreatePlace:
        response = self.api.post(
            path=PlacesExternalEndpoints.CREATE_PLACE.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=body.dict(),
            **kwargs,
        )
        return (
            CreatePlaceResponse(**response.json()).data
            if response.ok
            else response.json()
        )

    @allure.step("Переподача площадки")
    def resend(self, place_id: int, uid: int | None = None, **kwargs: Any):
        return self.api.post(
            path=PlacesExternalEndpoints.RESEND.value.format(
                uid=uid or get_user_id(login=self.fake_login), place_id=place_id
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        ).json()

    @allure.step("Получение информации о площадках для сервисов")
    def get_places_for_services(
        self, partner_login: str | None = None, **kwargs: Any
    ) -> list[PlacesForServices]:
        response = self.api.get(
            path=PlacesExternalEndpoints.PLACES_LIST.value,
            additional_params=self.additional_params
            | {"partner_login": partner_login or self.fake_login},
            **kwargs,
        ).json()
        return response if kwargs else PlacesForServicesResponse(**response).data

    @allure.step("Проверка получения списка площадок")
    def check_places(self, expected_places: list[PlacesStructure], service: Service):
        actual_places = self.get_places()
        assert len(actual_places) == len(
            expected_places
        ), "Количество площадок не совпадает"
        for actual_place in actual_places:
            expected_place = next(
                (place for place in expected_places if place.id == actual_place.id),
                None,
            )
            assert expected_place, f"Площадка {actual_place.url} не найдена"
            assert (
                actual_place.name == expected_place.name
            ), "Неверное название площадки"
            assert (
                actual_place.url == expected_place.link
            ), "Неверная ссылка на площадку"

            self._check_place_statuses(place=actual_place, service=service)
            self._check_place_clids_and_pages(place=actual_place, service=service)

    @allure.step("Проверка создания телеграмм площадки")
    def check_create_tg_place(self, body: CreatePlaceModel, *, as_link: bool):
        type_place = TypePlace.TELEGRAM
        created_place = self.create_place(body=body)
        if not as_link:
            body.url = body.url.replace(
                "@", get_place_type_prefix(type_place=type_place)
            )
        self._check_created_place(place=created_place, url=body.url)
        self._check_created_place_by_internal_endpoint(
            place=created_place, type_place=type_place
        )

    @allure.step("Проверка переименования площадки")
    def check_rename_place(self):
        place_id = self.get_places()[0].id
        name = generate_random_string(length=10)
        self.rename(place_id=place_id, name=name)
        self._check_place_name(place_id=place_id, name=name)

    @allure.step("Проверка переподачи площадки")
    def check_resend_place(
        self, place_status: PlaceStatus, expected_status: PlaceStatus
    ):
        place = self.get_place_in_status(place_status=place_status)
        self.resend(place_id=place.id)
        place = next(_place for _place in self.get_places() if _place.id == place.id)
        assert (
            place.status == expected_status.value
        ), "Площадка не переотправилась на модерацию"

    @allure.step("Проверка получения информации о площадках для сервисов")
    def check_places_for_services(self):
        expected_places = self._prepare_expected_places()
        actual_places = [
            place
            for place in self.get_places_for_services()
            if place.service != Service.CPA
        ]
        assert len(actual_places) == len(
            expected_places
        ), "Количество площадок не совпадает"
        for place in actual_places:
            service = Service.get_service_by_id(service_id=place.service)
            expected_place = self._select_expected_place(
                expected_places=expected_places, actual_place=place, service=service
            )
            self._check_place_info(
                actual_place=place, expected_place=expected_place, service=service
            )
            self._check_place_program(actual_place=place, expected_place=expected_place)

    @staticmethod
    def _check_created_place(place: CreatePlace, url: str):
        assert place.id, "Отсутствует ID площадки"
        assert place.name == url, "Неверное название площадки"
        assert place.url == url, "Неверная ссылка на площадку"
        assert place.is_ownership_checked, "Неверный статус подтверждения прав доступа"

    def _check_created_place_by_internal_endpoint(
        self, place: CreatePlace, type_place: TypePlace
    ):
        expected_places = Places(
            api_client=self.api, fake_login=self.fake_login
        ).get_places_info()
        expected_place = next(
            (_place for _place in expected_places if _place.id == place.id), None
        )
        assert expected_place, "Созданная площадка не найдена"
        assert expected_place.name == place.name, "Неверное название площадки"
        assert expected_place.link == place.url, "Неверная ссылка на площадку"
        assert expected_place.type_place == type_place.label, "Неверный тип площадки"
        program = next(iter(expected_place.programs.values()))
        assert (
            program.status.slug == PlaceStatusEnum.IN_PROGRESS.slug
        ), "Неверный статус площадки"

    def _check_place_name(self, place_id: int, name: str):
        place = next(place for place in self.get_places() if place.id == place_id)
        assert place.name == name, "Площадка не переименовалась"

        actual_places = Places(
            api_client=self.api, fake_login=self.fake_login
        ).get_places_info()
        actual_place = next(
            (_place for _place in actual_places if _place.id == place_id), None
        )
        assert actual_place, "Площадка не найдена"
        assert actual_place.name == name, "Площадка не переименовалась"

    @staticmethod
    def _check_place_statuses(place: Place, service: Service):
        statuses = get_place_statuses(place_id=place.id, service=service)
        assert (
            place.ownership_check_status == statuses.ownership_check_status_id
        ), "Неверный статус подтверждения прав доступа"
        if statuses.place_status_id == PlaceStatus.MODERATION.value:
            statuses.place_status_id = PlaceStatus.REJECTED.value
        assert place.status == statuses.place_status_id, "Неверный статус площадки"

    @staticmethod
    def _check_place_clids_and_pages(place: Place, service: Service):
        clids_pages = get_user_clids_and_pages(place_id=place.id, service=service)

        expected_clids = [
            Clid(clid=info.clid, clid_type=info.clid_type_id) for info in clids_pages
        ]
        place.clids.sort(key=lambda clid: clid.clid)
        expected_clids.sort(key=lambda clid: clid.clid)
        assert place.clids == expected_clids, "Клиды не совпадают"

        expected_pages = [info.page_id for info in clids_pages]
        place.pages.sort()
        expected_pages.sort()
        assert place.pages == expected_pages, "Пейджи не совпадают"

    def _prepare_expected_places(self) -> list[PlacesStructure]:
        expected_places = []
        for place in Places(
            api_client=self.api, fake_login=self.fake_login
        ).get_places_info():
            for program, value in place.programs.items():
                expected_place = deepcopy(place)
                expected_place.programs = {program: value}
                expected_places.append(expected_place)
        return expected_places

    @staticmethod
    def _select_expected_place(
        expected_places: list[PlacesStructure],
        actual_place: PlacesForServices,
        service: Service,
    ):
        place = next(
            (
                _place
                for _place in expected_places
                if _place.id == actual_place.id
                and service.get_program_name() in _place.programs
            ),
            None,
        )
        assert place, f"Площадка не найдена - {place.id}"
        return place

    def _check_place_info(
        self,
        actual_place: PlacesForServices,
        expected_place: PlacesStructure,
        service: Service,
    ):
        assert actual_place.partner_login == self.fake_login, "Неверный логин партнера"
        assert actual_place.name == expected_place.name, "Неверное название площадки"
        assert actual_place.url == expected_place.link, "Неверная ссылка на площадку"
        assert (
            actual_place.type_place == expected_place.type_place
        ), "Неверный заголовок типа площадки"
        assert (
            actual_place.type_place_id
            == TypePlace.get_type_info_by_label(label=expected_place.type_place).id
        ), "Неверный тип площадки"
        clids = [
            info.clid
            for info in get_user_clids_and_pages(
                place_id=actual_place.id, service=service
            )
        ]
        assert sorted(actual_place.clids) == sorted(clids), "Неверные клиды"
        assert actual_place.unique_visitors == get_place_unique_visitors(
            place_id=actual_place.id, service=service
        ), "Неверная численность аудитории"

    @staticmethod
    def _check_place_program(
        actual_place: PlacesForServices, expected_place: PlacesStructure
    ):
        program = next(iter(expected_place.programs.items()))
        expected_status = program[1].status
        if expected_status.slug != StTransition.UNLINKED.value:
            assert (
                actual_place.reject_type == program[1].reject_type
            ), "Неверная причина отклонения"
            assert (
                actual_place.reject_links == program[1].reject_links
            ), "Неверные отклоненные ссылки"
        assert actual_place.service == Service.get_service_id_by_program_name(
            program[0]
        ), "Неверный сервис"
        if expected_status.slug == StTransition.AGREEMENT_CONCLUDED.value:
            accepted = PlaceStatusEnum.ACCEPTED
            expected_status = PlaceStatusStructure(
                id=accepted.id, slug=accepted.slug, caption=accepted.caption
            )
        assert actual_place.status == expected_status, "Статусы не совпадают"
