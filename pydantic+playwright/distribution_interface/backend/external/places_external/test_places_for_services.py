from http import HTTPStatus

import allure
import pytest

from common.common.roles import Role
from common.places.constants import PlaceStatus
from common.services.test_data import Service

from distribution_interface.backend.external.constants import (
    WRONG_VALUE,
    ErrorMessages,
)
from distribution_interface.backend.external.places_external.helpers import PlacesExternal


@allure.id(856793)
@allure.title("Проверка получения информации о площадках для сервисов")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "role", "service"), [({}, Role.VIEWER_MARKET, Service.MARKET)]
)
@pytest.mark.parametrize("place_status", PlaceStatus.all_statuses())
def test_places_for_services(
    get_user_by_place_status, additional_params, role, service, place_status
):
    api_client, user = get_user_by_place_status
    PlacesExternal(api_client=api_client, fake_login=user).check_places_for_services()


@allure.id(856794)
@allure.title(
    "Проверка получения информации о площадках для сервисов по неверному логину"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "role", "service"), [({}, Role.VIEWER_MARKET, Service.MARKET)]
)
@pytest.mark.parametrize("place_status", [PlaceStatus.APPROVED])
def test_places_for_services_wrong_partner_login(
    get_user_by_place_status, additional_params, role, service, place_status
):
    api_client, user = get_user_by_place_status
    response = PlacesExternal(
        api_client=api_client, fake_login=user
    ).get_places_for_services(partner_login=WRONG_VALUE)
    assert not response, "Получены данные для неверного логина"


@allure.id(856792)
@allure.title("Проверка получения информации о площадках для сервисов без прав доступа")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "role", "service"), [({}, Role.VIEWER_MARKET, Service.MARKET)]
)
@pytest.mark.parametrize("place_status", [PlaceStatus.APPROVED])
def test_places_for_services_no_permission(
    get_registered_user, additional_params, role, service, place_status
):
    api_client, user = get_registered_user
    response = PlacesExternal(
        api_client=api_client, fake_login=user.login
    ).get_places_for_services(status_code=HTTPStatus.FORBIDDEN)
    assert (
        response["data"]["description"] == ErrorMessages.NO_PERMISSIONS
    ), "Неверное сообщение об ошибке"
