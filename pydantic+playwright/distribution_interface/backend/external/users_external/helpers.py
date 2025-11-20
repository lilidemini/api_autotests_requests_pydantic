from enum import Enum
from http import HTTPStatus
from typing import Any

import allure

from common.common.api_client import ApiClient
from common.common.base_enums import FormType
from common.common.pg_actions import get_user_id
from common.common.utills import generate_random_digits
from common.common.waiters import wait_for
from common.contract.helpers import Contract
from common.places.helpers import Places
from common.places.models import PlaceStatusEnum
from common.registration.models import TypePlace
from common.services.test_data import (
    Service,
    ServiceTitle,
)
from common.users.db_actions import User
from config import conf

from distribution_interface.backend.appform.helpers import AppFormBackend
from distribution_interface.backend.appform.models import (
    LegalEntity,
    Signer,
)
from distribution_interface.backend.appform.test_data import States
from distribution_interface.backend.external.users_external.models import (
    AutoCreateLegalModel,
    ExistsResponse,
    RegisterWithPlaceModel,
    RegisterWithPlaceResponse,
    build_auto_create_body,
    build_registered_with_place_body,
)


class UsersExternalEndpoints(Enum):
    EXISTS = "/api/v2/users_external/{uid}/exists/"
    AUTO_CREATE = "/api/v2/users_external/{uid}/auto_create/"
    REGISTER = "/api/v2/users_external/register_with_approved_place/"


class UsersExternal:
    def __init__(self, api_client: ApiClient, fake_login: str | None = None):
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.fake_login = fake_login
        self.lang = "ru"
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.step(
        "Создание пользователя, заполнение анкеты и запуск заключения договора"
    )
    def auto_create(
        self,
        form_type: FormType | None = None,
        service: Service | None = None,
        body: AutoCreateLegalModel | None = None,
        uid: int | None = None,
        *,
        is_resident: bool = True,
        **kwargs: Any,
    ):
        uid = uid or get_user_id(login=self.fake_login) + int(
            generate_random_digits(length=3)
        )
        body = body or build_auto_create_body(
            form_type=form_type, service=service, is_resident=is_resident
        )
        response = self.api.post(
            path=UsersExternalEndpoints.AUTO_CREATE.value.format(uid=uid),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=body.dict(by_alias=True),
            **kwargs,
        )
        return uid, response

    @allure.step("Регистрация пользователя с подтвержденной площадкой")
    def register_with_approved_place(
        self, body: RegisterWithPlaceModel | None = None, **kwargs: Any
    ) -> (RegisterWithPlaceResponse, RegisterWithPlaceModel):
        body = body or build_registered_with_place_body(login=self.fake_login)
        response = self.api.post(
            path=UsersExternalEndpoints.REGISTER.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=body.dict(),
            **kwargs,
        ).json()
        return (
            response["data"][0]
            if kwargs
            else (RegisterWithPlaceResponse(**response).data, body)
        )

    @allure.step("Проверка существования пользователя с таким UID в БД")
    def check_user_exist(self, uid: int | None = None, **kwargs: Any):
        response = self.api.get(
            path=UsersExternalEndpoints.EXISTS.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        ).json()
        return response if kwargs else ExistsResponse(**response).data

    @allure.step("Проверка создания пользователя")
    def check_user_auto_create(self, service: Service):
        body = build_auto_create_body(form_type=FormType.LEGAL_ENTITY, service=service)
        uid, response = self.auto_create(body=body)
        assert response.status_code == HTTPStatus.CREATED, "Неверный статус код"
        assert response.reason == "Created", "Неверная причина в ответе"

        new_user = User.get_user_by_id(user_id=uid)
        self._wait_for_new_user_appform_filled(login=new_user, body=body)
        self._check_new_user_contract(login=new_user, body=body, service=service)

    @allure.step("Проверка регистрации пользователя с подтвержденной площадкой")
    def check_registered_with_approved_place_user(
        self, service: Service, program_status: PlaceStatusEnum
    ):
        response, body = self.register_with_approved_place()
        place = Places(
            api_client=self.api, fake_login=self.fake_login
        ).get_places_info()[0]
        assert place.id == response.place_id, "Неверный идентификатор площадки"
        assert (
            place.type_place == TypePlace.get_type_info_by_id(_id=body.place_type).label
        ), "Неверный тип площадки"
        assert place.link == body.place, "Неверная ссылка на площадку"
        assert place.name == body.place_name, "Неверное имя площадки"
        program = place.programs.get(service.get_program_name())
        assert program, "Программа не подключена"
        assert (
            program.status.slug == program_status.slug
        ), "Неверный статус подключенной программы"

    @allure.step("Ожидание заполнения анкеты")
    def _wait_for_new_user_appform_filled(self, login: str, body: AutoCreateLegalModel):
        appform_api = AppFormBackend(api_client=self.api, fake_login=login)
        wait_for(
            lambda: appform_api.get_signup_state().state
            == States.LAST_STEP.value.state,
            timeout=450,
        )
        self._check_new_user_legal_entity(
            legal_entity=appform_api.get_legal_entity(), body=body
        )
        appform_api.check_signer(
            expected_signer=Signer(
                full_name=body.full_name,
                position=body.position,
                document_type=body.document_type,
                is_partially_filled=True,
            )
        )

    @staticmethod
    @allure.step("Проверка заполнения данных об организации")
    def _check_new_user_legal_entity(
        legal_entity: LegalEntity, body: AutoCreateLegalModel
    ):
        assert legal_entity.business_name == body.business_name, "Неверное имя компании"
        assert legal_entity.inn == body.inn, "Неверный ИНН"
        assert legal_entity.kpp == body.kpp, "Неверный КПП"
        assert legal_entity.ogrn == body.ogrn, "Неверный ОГРН"
        assert legal_entity.ogrn_or_inn == body.inn, "Неверное значение ОГРН или ИНН"
        assert legal_entity.legal_address == body.legal_address, "Неверный адрес"
        assert (
            legal_entity.legal_address_postcode == body.legal_address_postcode
        ), "Неверный индекс"
        assert legal_entity.legal_form == body.legal_form, "Неверная правовая форма"
        assert legal_entity.vat_rate == body.vat_rate, "Неверная налоговая ставка"

    @allure.step("Проверка создания договора")
    def _check_new_user_contract(
        self, login: str, body: AutoCreateLegalModel, service: Service
    ):
        contracts_api = Contract(api_client=self.api, fake_login=login)
        contract = wait_for(lambda: contracts_api.get_contracts())[0]
        assert contract.service_id == service.value, "Неверный service_id"
        assert (
            contract.service
            == ServiceTitle.get_service_title(service=service, lang="ru").title
        ), "Неверное имя сервиса"
        assert contract.is_resident, "Пользователь создан как нерезидент"
        assert contract.payment_details["БИК"] == body.bic, "Неверный БИК"
        assert (
            contract.payment_details["Расчетный счет"] == body.account_nr
        ), "Неверный расчетный счет"
        assert (
            contract.payment_details["Название банка"] == body.bank_name
        ), "Неверное название банка"
        assert (
            contract.payment_details["Корреспондентский счет"]
            == body.correspondent_account
        ), "Неверный корреспондентский счет"
