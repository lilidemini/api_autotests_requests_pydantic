from http import HTTPStatus

import allure
import pytest

from common.places.constants import PlaceStatus
from common.services.test_data import Service

from distribution_interface.backend.external.constants import ErrorMessages
from distribution_interface.backend.external.places_external.helpers import PlacesExternal


@allure.id(854082)
@allure.title("[External] Проверка переподачи площадки")
@pytest.mark.smoke
@pytest.mark.parametrize(("additional_params", "service"), [({}, Service.MARKET)])
@pytest.mark.parametrize(
    ("place_status", "expected_status"),
    [
        (PlaceStatus.APPROVED, PlaceStatus.APPROVED),
        (PlaceStatus.REJECTED, PlaceStatus.MODERATION),
    ],
)
def test_resend_place(
    get_user_by_place_status,
    additional_params,
    service,
    place_status,
    expected_status,
):
    api_client, user = get_user_by_place_status
    PlacesExternal(api_client=api_client, fake_login=user).check_resend_place(
        place_status=place_status, expected_status=expected_status
    )


@allure.id(854088)
@allure.title("[External] Проверка переподачи площадки в неверном статусе")
@pytest.mark.smoke
@pytest.mark.parametrize(("additional_params", "service"), [({}, Service.MARKET)])
@pytest.mark.parametrize("place_status", [PlaceStatus.UNLINKED])
def test_resend_place_wrong_status(
    get_user_by_place_status, additional_params, service, place_status
):
    api_client, user = get_user_by_place_status
    places = PlacesExternal(api_client=api_client, fake_login=user)
    response = places.resend(
        place_id=places.get_place_in_status(place_status=place_status).id,
        status_code=HTTPStatus.BAD_REQUEST,
    )
    assert (
        response["data"][0]["description"] == ErrorMessages.FAILED_TO_RESEND
    ), "Неверное сообщение об ошибке"


@allure.id(854077)
@pytest.mark.xfail(reason="Таска [DI-10474]", strict=True)
@allure.title("[External] Проверка переподачи площадки по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", " "])
@pytest.mark.parametrize(("additional_params", "service"), [({}, Service.MARKET)])
@pytest.mark.parametrize("place_status", [PlaceStatus.APPROVED])
def test_resend_negative(
    get_user_by_place_status, additional_params, service, uid, place_status
):
    api_client, user = get_user_by_place_status
    places = PlacesExternal(api_client=api_client, fake_login=user)
    response = places.resend(
        uid=uid,
        place_id=places.get_place_in_status(place_status=place_status).id,
        status_code=HTTPStatus.NOT_FOUND,
    )
    assert (
        response["data"]["description"] == ErrorMessages.NO_DATA.value
    ), "Неверная причина ошибки"
