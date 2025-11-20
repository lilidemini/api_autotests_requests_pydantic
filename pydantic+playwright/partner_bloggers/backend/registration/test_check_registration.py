from types import SimpleNamespace

import allure
import pytest

from common.common.constants import FieldError
from common.places.helpers import Places
from common.registration.helpers import create_query
from common.registration.models import (
    ServiceSelfBranch,
    TypePlace,
)
from common.registration.utils import generate_places
from partner_bloggers.backend.registration.constants import PartnerBloggersRegistrationError
from partner_bloggers.backend.registration.helpers import PartnerBloggersRegistration


@pytest.mark.parametrize("type_place", TypePlace.get_pb_types_place())
@allure.id(801750)
@allure.title("Регистрация пользователя в РСЯдБ с площадкой {type_place}")
def test_register_new_user_with_existence_passport(
    get_client_with_new_user, type_place
):
    api_client, user = get_client_with_new_user
    query = create_query(
        user=user,
        type_place=type_place,
        possible_type_places=TypePlace.get_all_types_place(is_pb=True),
    )
    registration = PartnerBloggersRegistration(
        api_client=api_client, fake_login=user.login
    )
    registration.open_start_partner_form()
    account_data = registration.create_new_account(query=query)
    registration.check_creation_of_account(
        exp_structure=query.places, actual_structure=account_data.places
    )
    registration.check_creation_of_pb_place_after_reg(reg_places=query.places)


@pytest.mark.parametrize("type_place", [dict(type_place=TypePlace.VK_GROUP)])
@allure.id(801755)
@allure.title("Регистрация пользователя в РСЯдБ с несколькими площадками")
def test_register_new_user_with_multiple_places(get_client_with_new_user, type_place):
    api_client, user = get_client_with_new_user
    places = generate_places(places_len=4, **type_place)

    query = create_query(
        user=user,
        places=places,
        possible_type_places=TypePlace.get_all_types_place(is_pb=True),
    )
    registration = PartnerBloggersRegistration(
        api_client=api_client, fake_login=user.login
    )
    registration.open_start_partner_form()
    account_data = registration.create_new_account(query=query)
    registration.check_creation_of_account(
        exp_structure=query.places, actual_structure=account_data.places
    )
    registration.check_creation_of_pb_place_after_reg(reg_places=query.places)


@allure.id(801753)
@allure.title("Проверка ошибки при незаполненном поле {empty_field_name}")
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
    query = create_query(
        user=user,
        possible_type_places=TypePlace.get_all_types_place(is_pb=True),
        **empty_structure
    )
    registration = PartnerBloggersRegistration(api_client=api_client)
    registration.open_start_partner_form()
    response = registration.create_new_account(query=query, with_errors=True)
    assert (
        response == FieldError.EMPTY_REQUIRED_FIELD
    ), "Некорректное сообщение об ошибке"


@pytest.mark.parametrize("service", [ServiceSelfBranch.CPA])
@allure.id(801752)
@allure.title(
    "Регистрация пользователя в РСЯдБ со своей веткой для сервиса {service.value}"
)
def test_register_new_user_with_self_branch(get_client_with_new_user, service):
    api_client, user = get_client_with_new_user
    query = create_query(
        user=user,
        type_place=TypePlace.VK_GROUP,
        possible_type_places=TypePlace.get_all_types_place(is_pb=True),
    )
    registration = PartnerBloggersRegistration(api_client=api_client)
    registration.open_start_partner_form(referrer=service.value)
    account_data = registration.create_new_account(query=query)
    places = Places(api_client=api_client, fake_login=user.login)
    places.confirm_place()
    places.check_auto_submission_after_reg(
        reg_models=account_data.places, service_name=service.name
    )


@pytest.mark.parametrize("type_place", [TypePlace.TELEGRAM])
@allure.id(801751)
@allure.title("Валидация регистрации пользователя с существующей площадкой")
def test_validation_registration_with_existing_place(
    get_client_with_new_user, get_existing_place_link, type_place
):
    api_client, user = get_client_with_new_user
    query = create_query(
        user=user,
        type_place=type_place,
        link=get_existing_place_link,
        possible_type_places=TypePlace.get_all_types_place(is_pb=True),
    )
    registration = PartnerBloggersRegistration(
        api_client=api_client, fake_login=user.login
    )
    registration.open_start_partner_form()
    response = registration.create_new_account(query=query, with_errors=True)
    assert (
        response == PartnerBloggersRegistrationError.EXISTING_PLACE
    ), "Некорректное сообщение об ошибке"


@pytest.mark.parametrize("service", [ServiceSelfBranch.CPA])
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.VK_GROUP)])
@allure.severity(allure.severity_level.BLOCKER)
@allure.id(801754)
@allure.title("Регистрация пользователя в РСЯдБ с площадкой, которой нет в Дистрибуции")
def test_register_di_user_with_new_place(
    get_di_registered_user, service, additional_params
):
    api_client, user, reg_data = get_di_registered_user
    registration = PartnerBloggersRegistration(
        api_client=api_client, fake_login=user.login
    )
    registration.open_start_partner_form(referrer=service.value)
    query = create_query(
        user=user,
        possible_type_places=TypePlace.get_all_types_place(is_pb=True),
        **additional_params
    )
    account_data = registration.create_new_account(query=query)
    registration.check_creation_of_account(
        exp_structure=[*reg_data.places, *query.places],
        actual_structure=account_data.places,
    )
    registration.check_creation_of_pb_place_after_reg(reg_places=query.places)


@pytest.mark.parametrize("service", [ServiceSelfBranch.CPA])
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.TELEGRAM)])
@allure.id(801749)
@allure.title(
    "Регистрация пользователя в РСЯдБ c подтвержденной площадкой в Дистрибуции"
)
def test_register_di_user_with_confirmed_place(
    get_di_user_with_confirmed_place, service, additional_params
):
    api_client, user, reg_data = get_di_user_with_confirmed_place
    registration = PartnerBloggersRegistration(api_client=api_client)
    registration.open_start_partner_form(referrer=service.value)
    account_data = registration.create_new_account(query=reg_data)
    Places(
        api_client=api_client, fake_login=user.login
    ).check_auto_submission_after_reg(
        reg_models=account_data.places, service_name=service.name
    )


@pytest.mark.parametrize("type_place", [TypePlace.SOCIAL_NETWORK, TypePlace.TIKTOK])
@allure.id(839723)
@allure.title("Валидация регистрации в РСЯдБ c недопустимой площадкой {type_place}")
def test_validation_registration_with_wrong_type_place(
    get_client_with_new_user, type_place
):
    api_client, user = get_client_with_new_user
    query = create_query(
        user=user,
        type_place=type_place,
        possible_type_places=TypePlace.get_all_types_place(is_pb=True),
    )
    registration = PartnerBloggersRegistration(api_client=api_client)
    registration.open_start_partner_form()
    response = registration.create_new_account(query=query, with_errors=True)
    assert (
        response == PartnerBloggersRegistrationError.WRONG_TYPE_PLACE
    ), "Некорректное сообщение об ошибке"
