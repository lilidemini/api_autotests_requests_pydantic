from http import HTTPStatus

import allure
import pytest

from common.appform.constants import Errors
from common.appform.test_data.form_types_data import FormTypesData
from common.appform.test_data.states import States
from common.appform.test_data.test_data import (
    BOUND_STATUS,
    UNBOUND_STATUS,
)
from common.common.base_enums import StatusMessages
from common.common.roles import Role
from common.services.test_data import Service
from config import conf

from distribution_interface.backend.external.constants import ErrorMessages
from distribution_interface.backend.external.signup_external.helpers import SignupExternal
from distribution_interface.backend.external.signup_external.models import build_signup_type_body


@allure.id(850807)
@allure.title("[External] Проверка получения статуса доступа к ЛК СМЗ")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("form_type", "services"), [(FormTypesData.SELF_EMPLOYED_RU, Service.GAMES)]
)
def test_get_self_employed(
    get_user_with_empty_app_form_for_external, services, form_type
):
    api_client, login = get_user_with_empty_app_form_for_external
    signup_external = SignupExternal(api_client=api_client, fake_login=login)
    signup_external.set_type(form_type=form_type)
    self_employed = signup_external.get_self_employed()
    assert self_employed.fns_status == BOUND_STATUS, "Неверный статус доступа к ЛК"


@allure.id(850802)
@allure.title("[External] Проверка предоставления доступа к ЛК СМЗ")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("form_type", "services"), [(FormTypesData.SELF_EMPLOYED_RU, Service.GAMES)]
)
def test_fill_self_employed(
    get_user_with_empty_app_form_for_external, services, form_type
):
    api_client, login = get_user_with_empty_app_form_for_external
    signup_external = SignupExternal(api_client=api_client, fake_login=login)
    signup_external.set_type(form_type=form_type)
    assert (
        signup_external.get_state().state == States.SELF_EMPLOYED.value.state
    ), "Анкета не в том состоянии"
    signup_external.set_self_employed()
    assert (
        signup_external.get_state().state == States.BANK.value.state
    ), "Анкета не в том состоянии"


@allure.id(850797)
@allure.title("[External] Проверка получения статуса доступа к ЛК СМЗ по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", 777, " "])
@pytest.mark.parametrize("services", [Service.MARKET])
def test_get_self_employed_negative(
    get_user_with_empty_app_form_for_external, uid, services
):
    api_client, login = get_user_with_empty_app_form_for_external
    response = SignupExternal(
        api_client=api_client, fake_login=login
    ).get_self_employed(uid=uid, status_code=HTTPStatus.NOT_FOUND)
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"


@allure.id(850801)
@allure.title("[External] Проверка предоставления доступа к ЛК СМЗ по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", 777, " "])
@pytest.mark.parametrize("services", [Service.MARKET])
def test_fill_self_employed_negative(
    get_user_with_empty_app_form_for_external, uid, services
):
    api_client, login = get_user_with_empty_app_form_for_external
    response = SignupExternal(
        api_client=api_client, fake_login=login
    ).set_self_employed(uid=uid, status_code=HTTPStatus.NOT_FOUND)
    assert (
        response["data"]["description"] == ErrorMessages.NO_DATA
    ), "Неверная причина ошибки"


@allure.id(857299)
@allure.title("Проверка реального СМЗ")
@pytest.mark.smoke
@pytest.mark.parametrize(("services", "role"), [(Service.TRAVEL, Role.VIEWER_TRAVEL)])
@pytest.mark.parametrize("test_user", [conf.test_users.user_1])
def test_real_external_self_employed(
    get_user_with_empty_app_form_and_inn_mock_for_external, services, test_user, role
):
    api_client, login = get_user_with_empty_app_form_and_inn_mock_for_external
    signup_external = SignupExternal(api_client=api_client, fake_login=login)
    body = build_signup_type_body(
        form_type=FormTypesData.SELF_EMPLOYED_RU,
        first_name=test_user.FIRST_NAME,
        last_name=test_user.LAST_NAME,
        patronym=test_user.PATRONYM,
        pass_number=test_user.PASSPORT,
        birth_date=test_user.BIRTH_DATE,
    )
    signup_external.set_type(body=body)
    get_result = signup_external.get_self_employed()
    assert get_result.fns_status == BOUND_STATUS, "Неверный статус доступа к ЛК"
    signup_external.set_self_employed()
    assert (
        signup_external.get_state().state == States.BANK.value.state
    ), "Анкета не в том состоянии"


@allure.id(857297)
@allure.title("Проверка валидации подключения Яндекс Вертикалей для СМЗ")
@pytest.mark.smoke
@pytest.mark.parametrize(("services", "role"), [(Service.TRAVEL, Role.VIEWER_TRAVEL)])
@pytest.mark.parametrize("test_user", [conf.test_users.user_2])
def test_real_external_self_employed_wo_vertical(
    get_user_with_empty_app_form_and_inn_mock_for_external, services, test_user, role
):
    api_client, login = get_user_with_empty_app_form_and_inn_mock_for_external
    signup_external = SignupExternal(api_client=api_client, fake_login=login)
    body = build_signup_type_body(
        form_type=FormTypesData.SELF_EMPLOYED_RU,
        first_name=test_user.FIRST_NAME,
        last_name=test_user.LAST_NAME,
        patronym=test_user.PATRONYM,
        pass_number=test_user.PASSPORT,
        birth_date=test_user.BIRTH_DATE,
    )
    signup_external.set_type(body=body)
    get_result = signup_external.get_self_employed()
    assert get_result.fns_status == UNBOUND_STATUS, "Неверный статус доступа к ЛК"
    response = signup_external.set_self_employed(status_code=HTTPStatus.BAD_REQUEST)
    assert (
        response["content"] == Errors.NALOG_PERMISSIONS.value
    ), "Неверное сообщение об ошибке"
