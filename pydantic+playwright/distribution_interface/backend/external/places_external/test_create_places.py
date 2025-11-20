from http import HTTPStatus

import allure
import pytest

from common.common.base_enums import StatusMessages
from common.places.constants import TelegramMessages
from common.registration.models import TypePlace

from distribution_interface.backend.external.constants import (
    TELEGRAM_TEST_GROUP,
    ErrorMessages,
)
from distribution_interface.backend.external.places_external.helpers import PlacesExternal
from distribution_interface.backend.external.places_external.models import (
    CreatePlaceModel,
    build_create_place_body,
)


@allure.id(854087)
@allure.title("[External] Проверка создания площадки типа Телеграмм")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [{}])
@pytest.mark.parametrize("place", [TELEGRAM_TEST_GROUP])
@pytest.mark.parametrize("as_link", [True, False])
def test_create_tg_places(
    turn_on_sync_ownership,
    remove_user_with_place,
    place,
    get_registered_user_for_external,
    additional_params,
    as_link,
):
    api_client, user = get_registered_user_for_external
    PlacesExternal(api_client=api_client, fake_login=user.login).check_create_tg_place(
        body=CreatePlaceModel(
            url=place.link,
            place_type_id=place.type_place.id,
            confirmation_code=place.code,
        ),
        as_link=as_link,
    )


@allure.id(854087)
@allure.title("[External] Проверка ошибки при создании площадки типа Телеграмм")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [{}])
def test_create_tg_places_error(
    turn_on_sync_ownership, get_registered_user_for_external, additional_params
):
    api_client, user = get_registered_user_for_external
    response = PlacesExternal(
        api_client=api_client, fake_login=user.login
    ).create_place(
        body=build_create_place_body(type_place=TypePlace.TELEGRAM),
        status_code=HTTPStatus.BAD_REQUEST,
    )
    assert (
        response["data"]["message"] == TelegramMessages.NO_CODE
    ), "Неверное сообщение об ошибке"


@allure.id(854081)
@allure.title("[External] Проверка ошибки при создании площадки типа {type_place}")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [{}])
@pytest.mark.parametrize(
    ("type_place", "error"),
    [
        (TypePlace.VK_GROUP, ErrorMessages.VK_AUTH),
        (TypePlace.YOUTUBE, ErrorMessages.YOUTUBE_AUTH),
    ],
)
def test_create_places_error(
    turn_on_sync_ownership,
    get_registered_user_for_external,
    additional_params,
    type_place,
    error,
):
    api_client, user = get_registered_user_for_external
    response = PlacesExternal(
        api_client=api_client, fake_login=user.login
    ).create_place(
        body=build_create_place_body(type_place=type_place),
        status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
    )
    assert error in response["data"], "Неверное сообщение об ошибке"


@allure.id(854084)
@pytest.mark.xfail(reason="Таска [DI-10474]", strict=True)
@allure.title("[External] Проверка создания площадки с неверным типом")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [{}])
@pytest.mark.parametrize("type_place", [TypePlace.CONTENT_SITE])
def test_create_places_wrong_place_type(
    get_registered_user_for_external, additional_params, type_place
):
    api_client, user = get_registered_user_for_external
    response = PlacesExternal(
        api_client=api_client, fake_login=user.login
    ).create_place(
        body=build_create_place_body(type_place=type_place),
        status_code=HTTPStatus.BAD_REQUEST,
    )
    assert response["data"] == "Внятное сообщение"


@allure.id(854080)
@pytest.mark.xfail(reason="Таска [DI-10474]", strict=True)
@allure.title("[External] Проверка создания площадки с неверным UID")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [{}])
@pytest.mark.parametrize("uid", ["test", 777, " "])
def test_create_places_wrong_uid(
    get_registered_user_for_external, additional_params, uid
):
    api_client, user = get_registered_user_for_external
    response = PlacesExternal(
        api_client=api_client, fake_login=user.login
    ).create_place(
        uid=uid,
        body=build_create_place_body(type_place=TypePlace.TELEGRAM),
        status_code=HTTPStatus.BAD_REQUEST,
    )
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"
