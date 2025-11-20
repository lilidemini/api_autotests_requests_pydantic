from http import HTTPStatus

import allure
import pytest

from common.common.utills import generate_random_digits
from common.places.models import PlaceStatusEnum
from common.services.test_data import Service

from distribution_interface.backend.external.constants import ErrorMessages
from distribution_interface.backend.external.users_external.helpers import UsersExternal
from distribution_interface.backend.external.users_external.models import build_registered_with_place_body


@allure.id(852368)
@allure.title("Проверка создания пользователя с подтвержденной площадкой")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [{}])
def test_register_with_approved_place(
    get_registered_user_for_external, additional_params
):
    api_client, user = get_registered_user_for_external
    UsersExternal(
        api_client=api_client, fake_login=user.login
    ).check_registered_with_approved_place_user(
        service=Service.MARKET, program_status=PlaceStatusEnum.IN_PROGRESS
    )


@allure.id(852364)
@allure.title(
    "Проверка создания пользователя с подтвержденной площадкой с неверным типом"
)
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [{}])
def test_register_with_approved_place_wrong_type(
    get_registered_user_for_external, additional_params
):
    api_client, user = get_registered_user_for_external
    body = build_registered_with_place_body(login=user.login)
    body.place_type = generate_random_digits()
    response = UsersExternal(
        api_client=api_client, fake_login=user.login
    ).register_with_approved_place(body=body, status_code=HTTPStatus.BAD_REQUEST)
    assert response["description"] == ErrorMessages.WRONG_DOCUMENT_TYPE.format(
        value=body.place_type
    )
