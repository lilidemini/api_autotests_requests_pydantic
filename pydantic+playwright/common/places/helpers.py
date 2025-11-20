from enum import Enum
from typing import Any

import allure

from common.assessor.enums import StTransition
from common.assessor.helpers import Assessor
from common.common.api_client import ApiClient
from common.common.db_client import DbClient
from common.common.waiters import wait_for
from common.onboarding.common.helpers import Onboarding
from common.pg_queries.queries import PlacesQueries
from common.places.constants import TelegramConfirmation
from common.places.models import (
    EmptyPlaceModelResponse,
    EmptyPlaceStructure,
    OwnershipCheck,
    OwnershipCheckResponse,
    PlaceModelResponse,
    PlacesStructure,
    PlaceStatusEnum,
    PlaceStatusStructure,
    SubmitPlaceModel,
    build_submit_place_request_body,
)
from common.programs.models import ProgramModel
from common.registration.models import (
    BaseRegistrationPlace,
    TypePlace,
)
from common.services.test_data import Service
from config import conf


class PlacesEndpoints(Enum):
    PLACES = "/audi/places/{id}/"
    GET_EMPTY_PLACES = "/audi/places/empty_places/"
    GET_PLACES = "/audi/places/places_board/"
    SUBMIT_SERVICES = "/audi/services/submit/"
    SITE_OWNERSHIP_CHECK = "/audi/ownership_check/{id}/common_site/"
    TELEGRAM_OWNERSHIP_CHECK = "/audi/ownership_check/{id}/telegram_{conf_type}/"
    MANUAL_OWNERSHIP_CHECK = "/audi/ownership_check/{id}/request_manual_check/"
    SUBMIT_PLACE = "/registration/places/"


class Places:
    def __init__(
        self, api_client: ApiClient, fake_login: str, lang: str | None = None
    ) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.fake_login = fake_login
        self.lang = lang or "RU"
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @allure.step("Получение информации о площадках")
    def get_places_info(self) -> list[PlacesStructure]:
        return PlaceModelResponse(
            **self.api.get(
                path=PlacesEndpoints.GET_PLACES.value,
                additional_params=self.additional_params,
            ).json()
        ).data.places

    @allure.step("Получение информации о площадках без application")
    def get_empty_places_info(self) -> list[EmptyPlaceStructure]:
        return EmptyPlaceModelResponse(
            **self.api.get(
                path=PlacesEndpoints.GET_EMPTY_PLACES.value,
                additional_params=self.additional_params,
            ).json()
        ).data.places

    @allure.step("Получение информации о площадках дистрибуции")
    def get_di_places_info(self) -> list[PlacesStructure]:
        return list(
            filter(
                lambda place: not self.get_registration_flag(place_info=place),
                self.get_places_info(),
            )
        )

    @allure.step("Получение информации о площадке по названию программы")
    def get_place_by_program(
        self, program: str, status_slug: StTransition
    ) -> PlacesStructure:
        places = self.get_places_info()
        places = [
            place
            for place in places
            if program in place.programs
            and place.programs[program].status.slug == status_slug.value
        ]
        assert places, "Площадка не найдена"
        return next(iter(places))

    @allure.step("Подтверждение площадки")
    def confirm_place(self, place_link: str | None = None, **kwargs):
        return Assessor(api_client=self.api).confirm_place_ownership(
            place_link=place_link or self.get_empty_places_info()[0].link,
            user_login=self.fake_login,
            **kwargs,
        )

    @allure.step("Добавление площадки")
    def add_new_place(self, type_place: TypePlace) -> SubmitPlaceModel:
        body = build_submit_place_request_body(type_place=type_place)
        self.api.post(
            path=PlacesEndpoints.SUBMIT_PLACE.value,
            headers=self.api.get_headers,
            additional_params=self.additional_params,
            json=body.dict(),
        )
        return body.places[0]

    @allure.step("Проверка автоподключения сервиса после регистрации")
    def check_auto_submission_after_reg(
        self, reg_models: list[BaseRegistrationPlace], service_name: str
    ) -> None:
        places_info = self.get_places_info()[0]
        assert len(places_info.programs) == 1, (
            "Количество заявок на сервисы не равно 1,"
            f" текущее количестов подключенных сервисов {len(places_info.programs)}"
        )
        assert places_info.programs.get(
            Service[service_name].get_program_name()
        ), "Заявка подана на неверный сервис"
        place_data = self.place_model_to_reg_model(place_model=places_info)
        assert reg_models == place_data, (
            "Полученные данные !="
            f" данным, указанным при регистрации {reg_models} != {place_data}"
        )
        assert all(
            place.status.slug == PlaceStatusEnum.IN_PROGRESS.slug
            for _, place in places_info.programs.items()
        ), f"Статус площадок != ожидаемому {places_info.programs.items()} != статусу {PlaceStatusEnum.IN_PROGRESS.slug}"

    @staticmethod
    def place_model_to_reg_model(
        place_model: PlacesStructure,
    ) -> list[BaseRegistrationPlace]:
        return [
            BaseRegistrationPlace(
                key=place_model.id,
                name=place_model.name,
                type_place=TypePlace(place_model.type_place).id,
                link=place_model.link,
                trial_agree=True,
            )
        ]

    @allure.step("Подача площадки на подключение к сервисам")
    def submit_on_services(self, services: list[Service, ...]):
        self.api.post(
            path=PlacesEndpoints.SUBMIT_SERVICES.value,
            headers=self.api.get_headers,
            additional_params=self.additional_params,
            json={
                "services": services,
            },
        )

    @allure.step("Проверка подачи программ на площадку")
    def check_programs_in_place(self, programs: list[ProgramModel, ...]):
        programs = [p.name for p in programs]
        current_programs = [
            (p_name, p_data.status.slug)
            for p_name, p_data in self.get_places_info()[0].programs.items()
        ]
        assert all(
            (program, PlaceStatusEnum.IN_PROGRESS.slug) in current_programs
            for program in programs
        ), f"Не на все программы подключена площадка, ожидались программы {programs}, получены {current_programs}"

    @allure.step("Проверка перехода всех площадок в статус {status}")
    def check_all_programs_in_status(self, status: PlaceStatusEnum):
        result = wait_for(
            lambda: all(
                service.status.slug == status.slug
                for _, service in self.get_places_info()[0].programs.items()
            ),
            timeout=600,
            step=10,
        )
        assert (
            result
        ), f"Не все площадки перешли в статус '{status.caption}', result -> {self.get_places_info()}"

    @allure.step("Подтверждение прав доступа к сайту")
    def check_site_ownership(
        self, check_url: str | None = None, code: str | None = None, **kwargs: Any
    ) -> OwnershipCheck:
        place_info = self.get_empty_places_info()[0]
        self.change_confirmation_code(code=code)
        return OwnershipCheckResponse(
            **self.api.post(
                path=PlacesEndpoints.SITE_OWNERSHIP_CHECK.value.format(
                    id=place_info.timeline_id
                ),
                headers=self.api.get_headers,
                additional_params=self.additional_params,
                json={"check_url": f"{check_url or place_info.link}"},
                **kwargs,
            ).json()
        ).data

    @allure.step("Подтверждение прав доступа к telegram каналу")
    def check_telegram_ownership(
        self, conf_type: TelegramConfirmation, code: str | None = None, **kwargs: Any
    ) -> OwnershipCheck:
        place_info = self.get_empty_places_info()[0]
        if conf_type == TelegramConfirmation.CODE:
            Onboarding(api_client=self.api, fake_login=self.fake_login).get_board()
            self.change_confirmation_code(code=code)
        return OwnershipCheckResponse(
            **self.api.post(
                path=PlacesEndpoints.TELEGRAM_OWNERSHIP_CHECK.value.format(
                    id=place_info.timeline_id, conf_type=conf_type.value
                ),
                headers=self.api.get_headers,
                additional_params=self.additional_params,
                **kwargs,
            ).json()
        ).data

    @allure.step("Отправление на ручную проверку наличия кода на платформе")
    def request_manual_check(self, timeline_id: int, **kwargs: Any):
        self.api.post(
            path=PlacesEndpoints.MANUAL_OWNERSHIP_CHECK.value.format(id=timeline_id),
            headers=self.api.get_headers,
            additional_params=self.additional_params,
            json={
                "comment": "test_comment",
            },
            **kwargs,
        ).json()

    @allure.step("Получение кода подтверждения для площадки")
    def get_confirmation_code(self) -> str:
        with DbClient() as db:
            return db.get_first_value(
                query=PlacesQueries.OWNERSHIP_PARTNER_URL.get_query(
                    login=self.fake_login
                )
            )

    @allure.step("Изменение кода подтверждения для площадки")
    def change_confirmation_code(self, code: str):
        with DbClient() as db:
            db.cursor.execute(
                query=PlacesQueries.UPDATE_OWNERSHIP_PARTNER_URL.get_query(
                    login=self.fake_login, code=code
                )
            )

    @allure.step("Удаление площадки")
    def delete_place(self, place_id: int):
        self.api.delete(
            path=PlacesEndpoints.PLACES.value.format(id=place_id),
            headers=self.api.get_headers,
            additional_params=self.additional_params,
        )

    @allure.step("Получение информации о площадке без программы по id площадки")
    def get_empty_place_by_place_id(self, place_id: int) -> EmptyPlaceStructure:
        places = self.get_empty_places_info()
        place_info = next(filter(lambda place: place.id == place_id, places), None)
        assert place_info, f"Площадка c id={place_id} не найдена"
        return place_info

    @allure.step("Получение информации о площадке с программой по id площадки")
    def get_place_with_program_by_place_id(
        self, place_id: int, program: str | None = None
    ) -> PlacesStructure:
        places = self.get_places_info()
        place_info = next(filter(lambda place: place.id == place_id, places), None)
        assert place_info, f"Площадка c id={place_id} не найдена"
        if program:
            assert (
                program in place_info.programs
            ), f"Программа {program} не найдена у площадки с id={place_id}"
        return place_info

    @allure.step("Получение информации о месте регистрации площадки")
    def get_registration_flag(self, place_info: PlacesStructure) -> bool:
        with DbClient() as db:
            return db.get_first_value(
                query=PlacesQueries.REGISTRATION_FLAG.get_query(id=place_info.id)
            )

    @allure.step("Проверка статуса площадки")
    def check_place_status(
        self,
        place_id: int,
        expected_status: PlaceStatusEnum,
        program: str | None = None,
    ) -> None:
        expected_status = PlaceStatusStructure(
            id=expected_status.id,
            slug=expected_status.slug,
            caption=expected_status.caption,
        )
        if program:
            place_info = self.get_place_with_program_by_place_id(
                place_id=place_id, program=program
            )
            actual_status = place_info.programs[program].status
        else:
            place_info = self.get_empty_place_by_place_id(place_id=place_id)
            actual_status = place_info.status
        assert (
            actual_status == expected_status
        ), f"Статус площадки {actual_status} != ожидаемому {expected_status}"
