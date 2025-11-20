from http import HTTPStatus

import allure
import pytest

from common.common.utills import generate_random_string
from common.services.test_data import Service

from distribution_interface.backend.external.constants import ErrorMessages
from distribution_interface.backend.external.places_external.helpers import PlacesExternal


@allure.id(854090)
@allure.title("[External] Проверка переименования площадки")
@pytest.mark.smoke
@pytest.mark.parametrize("services", [Service.MARKET])
def test_rename_places(get_user_with_empty_app_form_for_external, services):
    api_client, user = get_user_with_empty_app_form_for_external
    PlacesExternal(api_client=api_client, fake_login=user).check_rename_place()


@allure.id(854083)
@pytest.mark.xfail(reason="Таска [DI-10474]", strict=True)
@allure.title("[External] Проверка переименования площадки с неверным uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", " "])
@pytest.mark.parametrize("services", [Service.MARKET])
def test_rename_place_negative(
    get_user_with_empty_app_form_for_external, services, uid
):
    api_client, user = get_user_with_empty_app_form_for_external
    places = PlacesExternal(api_client=api_client, fake_login=user)
    place_id = places.get_places()[0].id
    name = generate_random_string(length=10)
    response = places.rename(
        uid=uid, place_id=place_id, name=name, status_code=HTTPStatus.NOT_FOUND
    )
    assert (
        response["data"]["description"] == ErrorMessages.NO_DATA.value
    ), "Неверная причина ошибки"


@allure.id(854079)
@pytest.mark.xfail(reason="Таска [DI-10474]", strict=True)
@allure.title("[External] Проверка переименования площадки с неверным идентификатором")
@pytest.mark.smoke
@pytest.mark.parametrize("services", [Service.MARKET])
@pytest.mark.parametrize("place_id", ["wrong", " "])
def test_rename_place_wrong_id(
    get_user_with_empty_app_form_for_external,
    services,
    place_id,
):
    api_client, user = get_user_with_empty_app_form_for_external
    response = PlacesExternal(api_client=api_client, fake_login=user).rename(
        place_id=place_id,
        name=generate_random_string(length=10),
        status_code=HTTPStatus.NOT_FOUND,
    )
    assert (
        response["data"]["description"] == ErrorMessages.NO_DATA.value
    ), "Неверная причина ошибки"


@allure.id(854086)
@pytest.mark.xfail(reason="Таска [DI-10474]", strict=True)
@allure.title("[External] Проверка переименования площадки на неверное имя")
@pytest.mark.smoke
@pytest.mark.parametrize("services", [Service.MARKET])
def test_rename_place_wrong_name(get_user_with_empty_app_form_for_external, services):
    api_client, user = get_user_with_empty_app_form_for_external
    places = PlacesExternal(api_client=api_client, fake_login=user)
    response = places.rename(
        place_id=places.get_places()[0].id, name="", status_code=HTTPStatus.NOT_FOUND
    )
    assert (
        response["data"]["description"] == "Внятное сообщение"
    ), "Неверная причина ошибки"
