from http import HTTPStatus

import allure
import pytest

from common.common.base_enums import StatusMessages
from common.places.constants import PlaceStatus
from common.places.helpers import Places
from common.services.test_data import Service

from distribution_interface.backend.external.places_external.helpers import PlacesExternal


@allure.id(854085)
@allure.title("[External] Проверка получения списка площадок в статусе {place_status}")
@pytest.mark.smoke
@pytest.mark.parametrize(("additional_params", "service"), [({}, Service.MARKET)])
@pytest.mark.parametrize("place_status", PlaceStatus.all_statuses())
def test_places(get_user_by_place_status, additional_params, service, place_status):
    api_client, user = get_user_by_place_status
    expected_places = [
        place
        for place in Places(api_client=api_client, fake_login=user).get_places_info()
        if service.get_program_name() in place.programs
    ]
    PlacesExternal(api_client=api_client, fake_login=user).check_places(
        expected_places=expected_places, service=service
    )


@allure.id(854076)
@pytest.mark.xfail(reason="Таска [DI-10474]", strict=True)
@allure.title("[External] Проверка получения списка площадок по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", 777, " "])
@pytest.mark.parametrize(("additional_params", "service"), [({}, Service.MARKET)])
def test_places_negative(
    get_registered_user_for_external, additional_params, service, uid
):
    api_client, user = get_registered_user_for_external
    response = PlacesExternal(api_client=api_client, fake_login=user.login).get_places(
        uid=uid, status_code=HTTPStatus.NOT_FOUND
    )
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"
