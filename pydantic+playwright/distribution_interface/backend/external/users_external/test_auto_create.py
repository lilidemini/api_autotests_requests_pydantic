from http import HTTPStatus

import allure
import pytest

from common.common.base_enums import FormType
from common.common.pg_actions import get_user_id
from common.common.roles import Role
from common.services.test_data import Service

from distribution_interface.backend.external.constants import ErrorMessages
from distribution_interface.backend.external.users_external.helpers import UsersExternal
from distribution_interface.backend.external.users_external.models import build_auto_create_body


@allure.id(852363)
@allure.title(
    "Проверка создания пользователя, заполнения анкеты и запуска заключения договора"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "role"), [({}, Role.VIEWER_MARKET_FOR_RETAILERS)]
)
def test_auto_create(get_registered_user_for_external, additional_params, role):
    api_client, user = get_registered_user_for_external
    UsersExternal(api_client=api_client, fake_login=user.login).check_user_auto_create(
        service=Service.MARKET_FOR_RETAILERS
    )


@allure.id(852369)
@allure.title("Проверка ошибки при попытке повторного создания пользователя")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "role"), [({}, Role.VIEWER_MARKET_FOR_RETAILERS)]
)
def test_auto_create_already_exist(
    get_registered_user_for_external, additional_params, role
):
    api_client, user = get_registered_user_for_external
    _, response = UsersExternal(
        api_client=api_client, fake_login=user.login
    ).auto_create(
        form_type=FormType.LEGAL_ENTITY,
        service=Service.MARKET_FOR_RETAILERS,
        uid=get_user_id(login=user.login),
        status_code=HTTPStatus.BAD_REQUEST,
    )
    assert (
        response.json()["data"] == ErrorMessages.USER_ALREADY_IN_DI
    ), "Неверное сообщение об ошибке"


@allure.id(852366)
@allure.title("Проверка создания пользователя с незаполненными полями")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "role"), [({}, Role.VIEWER_MARKET_FOR_RETAILERS)]
)
def test_auto_create_no_required_fields(
    get_registered_user_for_external, additional_params, role
):
    api_client, user = get_registered_user_for_external
    body = build_auto_create_body(
        form_type=FormType.LEGAL_ENTITY,
        service=Service.MARKET_FOR_RETAILERS,
    )
    body.service_id = None
    _, response = UsersExternal(
        api_client=api_client, fake_login=user.login
    ).auto_create(
        body=body,
        status_code=HTTPStatus.BAD_REQUEST,
    )
    data = response.json()["data"][0]
    assert data["field"] == "service_id", "Неверное сообщение об ошибке"
    assert (
        data["description"] == ErrorMessages.FIELD_REQUIRED
    ), "Неверное сообщение об ошибке"
