from enum import Enum
from http import HTTPStatus

import allure

from common.common.api_client import (
    ApiClient,
    Headers,
)
from common.common.base_models import PassportUserStructure
from common.registration.models import (
    BaseRegistrationPlace,
    RegistrationModelRequest,
    RegistrationModelResponse,
    RegistrationModelResponseWithErrors,
    RegistrationPlace,
    RegistrationQuery,
    TypePlace,
    UniqueVisitors,
)
from common.registration.utils import generate_places


class RegistrationEndpoints(Enum):
    START_PARTNER = "/v2/create/partner/{referrer}/"
    BACKEND_START_PARTNER = "/notifications/autotests/test_cooperation/{referrer}/"
    SIMPLE_REGISTER = "/v2/registration/block/"


def create_query(user: PassportUserStructure, **kwargs) -> RegistrationQuery:
    return RegistrationQuery(
        login=user.login,
        email=f"{user.login}@yandex.ru",
        additional_emails=[],
        phone=kwargs.get("phone", ""),
        places=kwargs.get(
            "places",
            generate_places(**kwargs),
        ),
        possible_type_places=kwargs.get(
            "possible_type_places", TypePlace.get_all_types_place()
        ),
        possible_unique_visitors=kwargs.get(
            "possible_unique_visitors", UniqueVisitors.get_all_unique_visitors()
        ),
        newsletter=kwargs.get("newsletter", True),
        enabled_add=kwargs.get("enabled_add", True),
        can_change_account=kwargs.get("can_change_account", True),
    )


class Registration:
    def __init__(self, api_client: ApiClient, fake_login: str | None = None) -> None:
        self.api = api_client
        self.page = "simple_registration"
        self.fake_login = fake_login
        self.additional_params = (
            dict(session_id=f"fakesession:{fake_login}") if fake_login else None
        )

    @property
    def get_headers(self) -> dict[str, str]:
        return {
            "content-type": "application/json",
        }

    def _create_structure(self, query: RegistrationQuery) -> RegistrationModelRequest:
        return RegistrationModelRequest(
            page=self.page,
            query=query,
        )

    def open_start_partner_form(
        self,
        referrer: str = "new",
        utm_tags: dict | None = None,
    ) -> None:
        partner_url = RegistrationEndpoints.START_PARTNER.value.format(
            referrer=referrer
        )
        if utm_tags:
            utm_tags = "&".join([f"{tag}={value}" for tag, value in utm_tags.items()])
            partner_url = f"{partner_url}?{utm_tags}"
        with allure.step(f"Переход на страницу {partner_url}"):
            self.api.get(
                path=partner_url,
                headers=Headers.HTML_TYPE.value,
            )

    def open_backend_start_partner_form(self, referrer: str = "new") -> None:
        partner_url = RegistrationEndpoints.BACKEND_START_PARTNER.value.format(
            referrer=referrer,
        )
        with allure.step(f"Вызов ручки {partner_url}"):
            self.api.get(
                path=partner_url,
                headers=self.get_headers,
                additional_params=self.additional_params,
            )

    def create_new_account(
        self, query: RegistrationQuery, *, with_errors: bool = False
    ) -> RegistrationModelResponse | RegistrationModelResponseWithErrors:
        with allure.step(f"Регистрация аккаунта {query.login} в дистрибуции"):
            structure = self._create_structure(query=query)
            self.api.cookie_jar.update(self.api.latest_request.cookies)
            resp = self.api.post(
                path=RegistrationEndpoints.SIMPLE_REGISTER.value,
                headers=self.get_headers,
                data=structure.json(by_alias=True),
                status_code=HTTPStatus.OK
                if not with_errors
                else HTTPStatus.BAD_REQUEST,
            ).json()
            return (
                RegistrationModelResponse(**resp)
                if not with_errors
                else RegistrationModelResponseWithErrors(**resp)
                .data[0]
                .nested_errors[0][0]
                .description
            )

    @staticmethod
    def check_creation_of_account(
        exp_structure: list[RegistrationPlace],
        actual_structure: list[BaseRegistrationPlace],
    ) -> None:
        with allure.step("Проверка создания аккаунта"):
            exp_to_base = [
                BaseRegistrationPlace(**place.dict()) for place in exp_structure
            ]
            assert all(
                place.key for place in actual_structure
            ), f"Получен пустой ключ для площадок {actual_structure}"
            assert all(
                place.name == place.link for place in actual_structure
            ), f"Имя площадок != ссылки на площадку {actual_structure}"
            assert all(
                fe == fa
                for e, a in zip(exp_to_base, actual_structure, strict=False)
                for fe, fa in zip(e, a, strict=False)
                if fe[0] not in ("key", "name")
            ), f"Отправленная структура не равна полученной {exp_to_base} != {actual_structure}"
