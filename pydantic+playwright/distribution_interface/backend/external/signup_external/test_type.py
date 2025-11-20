from http import HTTPStatus

import allure
import pytest

from common.common.base_enums import (
    FormType,
    StatusMessages,
)
from common.common.roles import Role
from common.common.utills import generate_random_string
from common.services.test_data import Service

from distribution_interface.backend.appform.helpers import AppFormBackend
from distribution_interface.backend.appform.test_data import (
    AppFormState,
    FormTypesData,
)
from distribution_interface.backend.external.constants import ErrorMessages
from distribution_interface.backend.external.signup_external.helpers import SignupExternal
from distribution_interface.backend.external.signup_external.models import (
    LegalData,
    PersonalData,
    build_signup_type_body,
)


@allure.id(850790)
@allure.title("[External] Проверка получения состояния первого шага анкеты")
@pytest.mark.smoke
@pytest.mark.parametrize("state", [AppFormState.SUBMIT])
@pytest.mark.parametrize(
    "form_type", [FormType.INDIVIDUAL, FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY]
)
def test_get_type(get_user_with_app_form_for_external, state, form_type, legal_form):
    api_client, login = get_user_with_app_form_for_external
    signup_type = SignupExternal(api_client=api_client, fake_login=login).get_type()
    appform_api = AppFormBackend(api_client=api_client, fake_login=login)
    appform_type = appform_api.get_signup_type()
    assert signup_type.country == appform_type.country, "Неверная страна"
    assert (
        signup_type.form_type == appform_type.form_type
    ), "Неверным тип сотрудничества"
    if form_type == FormType.LEGAL_ENTITY:
        appform_legal_entity = appform_api.get_legal_entity()
        assert signup_type.legal_data == LegalData(
            **appform_legal_entity.dict()
        ), "Неверная информация об организации"
    else:
        appform_personal = appform_api.get_personal()
        appform_snils = appform_api.get_snils()
        assert signup_type.personal_data == PersonalData(
            **appform_personal.dict() | {"snils": appform_snils.snils}
        ), "Неверные персональные данные"


@allure.id(850792)
@allure.title("[External] Проверка заполнения первого шага анкеты")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("form_type", "services", "role"),
    [
        (FormTypesData.INDIVIDUAL_RU, Service.TRAVEL, Role.VIEWER_TRAVEL),
        (FormTypesData.SELF_EMPLOYED_RU, Service.MARKET, Role.VIEWER_MARKET),
        (FormTypesData.LEGAL_ENTITY_RU, Service.MARKET, Role.VIEWER_MARKET),
    ],
)
def test_fill_type(
    get_user_with_empty_app_form_for_external, services, form_type, role
):
    api_client, login = get_user_with_empty_app_form_for_external
    signup_external = SignupExternal(api_client=api_client, fake_login=login)
    signup_external.check_type_fill(form_type=form_type)


@allure.id(850796)
@allure.title("[External] Проверка получения первого шага анкеты по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", 777, " "])
@pytest.mark.parametrize("services", [Service.MARKET])
def test_get_type_negative(get_user_with_empty_app_form_for_external, uid, services):
    api_client, login = get_user_with_empty_app_form_for_external
    response = SignupExternal(api_client=api_client, fake_login=login).get_type(
        uid=uid, status_code=HTTPStatus.NOT_FOUND
    )
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"


@allure.id(850791)
@allure.title("[External] Проверка заполнения первого шага анкеты по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", 777, " "])
@pytest.mark.parametrize("services", [Service.MARKET])
def test_fill_type_negative(get_user_with_empty_app_form_for_external, uid, services):
    api_client, login = get_user_with_empty_app_form_for_external
    response = SignupExternal(api_client=api_client, fake_login=login).set_type(
        uid=uid,
        form_type=FormTypesData.LEGAL_ENTITY_RU,
        status_code=HTTPStatus.NOT_FOUND,
    )
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"


@allure.id(850806)
@pytest.mark.xfail(reason="Баг [DI-10383]", strict=True)
@allure.title(
    "[External] Проверка заполнения первого шага анкеты с неверным типом сотрудничества"
)
@pytest.mark.smoke
@pytest.mark.parametrize("services", [Service.MARKET])
def test_fill_wrong_form_type(get_user_with_empty_app_form_for_external, services):
    api_client, login = get_user_with_empty_app_form_for_external
    response = SignupExternal(api_client=api_client, fake_login=login).set_type(
        form_type=FormTypesData.INDIVIDUAL_RU, status_code=HTTPStatus.BAD_REQUEST
    )
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"


@allure.id(850799)
@allure.title("[External] Проверка заполнения первого шага анкеты с неверными ИНН")
@pytest.mark.smoke
@pytest.mark.parametrize("services", [Service.MARKET])
def test_fill_wrong_inn_negative(get_user_with_empty_app_form_for_external, services):
    api_client, login = get_user_with_empty_app_form_for_external
    body = build_signup_type_body(form_type=FormTypesData.SELF_EMPLOYED_RU)
    body.personal_data.last_name = generate_random_string()
    response = (
        SignupExternal(api_client=api_client, fake_login=login)
        .set_type(body=body, status_code=HTTPStatus.BAD_REQUEST)
        .json()
    )
    assert (
        response["data"][0]["nested_errors"][0][0]["description"]
        == ErrorMessages.WRONG_INN.value
    ), "Неверное сообщение об ошибке"


@allure.id(850795)
@allure.title("[External] Проверка заполнения первого шага анкеты с неверными данными")
@pytest.mark.smoke
@pytest.mark.parametrize("services", [Service.MARKET])
def test_fill_wrong_data_negative(get_user_with_empty_app_form_for_external, services):
    api_client, login = get_user_with_empty_app_form_for_external
    body = build_signup_type_body(form_type=FormTypesData.INDIVIDUAL_RU)
    body.country = 666
    body.form_type = generate_random_string()
    response = (
        SignupExternal(api_client=api_client, fake_login=login)
        .set_type(body=body, status_code=HTTPStatus.BAD_REQUEST)
        .json()
    )
    errors = [error["description"] for error in response["data"]]
    assert ErrorMessages.WRONG_COUNTRY.value in errors, "Неверное сообщение об ошибке"
    assert (
        ErrorMessages.WRONG_FORM_TYPE.format(form_type=body.form_type) in errors
    ), "Неверное сообщение об ошибке"
