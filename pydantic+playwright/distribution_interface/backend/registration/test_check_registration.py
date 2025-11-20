from types import SimpleNamespace

import allure
import pytest

from common.places.helpers import Places
from common.registration.helpers import (
    Registration,
    create_query,
)
from common.registration.models import (
    ServiceSelfBranch,
    TypePlace,
)
from common.registration.utils import generate_places


@allure.id(17941)
@allure.title("Регистрация пользователя в дистрибуции")
@pytest.mark.smoke
def test_register_new_user_with_existence_passport(get_client_with_new_user):
    api_client, user = get_client_with_new_user
    query = create_query(user=user)
    registration = Registration(api_client=api_client)
    registration.open_start_partner_form()
    account_data = registration.create_new_account(query=query)
    registration.check_creation_of_account(
        exp_structure=query.places, actual_structure=account_data.places
    )


@allure.id(17939)
@allure.title("Регистрация пользователя в дистрибуции с несколькими площадками")
@pytest.mark.smoke
def test_register_new_user_with_multiple_places(get_client_with_new_user):
    api_client, user = get_client_with_new_user
    places = generate_places(places_len=4)
    query = create_query(user=user, places=places)
    registration = Registration(api_client=api_client)
    registration.open_start_partner_form()
    account_data = registration.create_new_account(query=query)
    registration.check_creation_of_account(
        exp_structure=query.places, actual_structure=account_data.places
    )


@allure.id(17942)
@allure.title("Проверка ошибки при незаполненном поле {empty_field_name}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("empty_field_name", "empty_field_value"),
    [("link", ""), ("type_place", SimpleNamespace(id=None))],
)
def test_validation_error_at_registration_moment(
    get_client_with_new_user,
    empty_field_name,
    empty_field_value,
):
    api_client, user = get_client_with_new_user
    empty_structure = {empty_field_name: empty_field_value}
    query = create_query(user=user, **empty_structure)
    registration = Registration(api_client=api_client)
    registration.open_start_partner_form()
    registration.create_new_account(query=query, with_errors=True)


@allure.id(17940)
@allure.title(
    "Регистрация пользователя в дистрибуции со своей веткой для сервиса {service.value}"
)
@pytest.mark.smoke
@pytest.mark.parametrize("service", ServiceSelfBranch.get_services_with_self_branch())
def test_register_new_user_with_self_branch(get_client_with_new_user, service):
    api_client, user = get_client_with_new_user
    places = generate_places()
    query = create_query(
        user=user,
        places=places,
        type_place=TypePlace.CONTENT_SITE,
    )
    registration = Registration(api_client=api_client)
    registration.open_start_partner_form(referrer=service.value)
    account_data = registration.create_new_account(query=query)
    places = Places(api_client=api_client, fake_login=user.login)
    places.confirm_place()
    places.check_auto_submission_after_reg(
        reg_models=account_data.places, service_name=service.name
    )
