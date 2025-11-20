from http import HTTPStatus

import allure
import pytest

from common.common.base_enums import (
    FormType,
    StatusMessages,
)
from common.registration.models import TypePlace
from common.services.test_data import Service

from distribution_interface.backend.appform.helpers import AppFormBackend
from distribution_interface.backend.appform.test_data import (
    AppFormState,
    FormTypesData,
)
from distribution_interface.backend.external.signup_external.helpers import SignupExternal


@allure.id(850809)
@allure.title("[External] Проверка получения текущего состояния анкеты")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type"),
    [
        (AppFormState.PERSONAL, FormType.INDIVIDUAL),
        (AppFormState.SNILS, FormType.INDIVIDUAL),
        (AppFormState.PAYMENT_DETAILS, FormType.INDIVIDUAL),
        (AppFormState.SUBMIT, FormType.INDIVIDUAL),
        (AppFormState.COMPANY_DETAILS, FormType.LEGAL_ENTITY),
        (AppFormState.SIGNER, FormType.LEGAL_ENTITY),
        (AppFormState.PAYMENT_DETAILS_LEGAL, FormType.LEGAL_ENTITY),
        (AppFormState.SUBMIT, FormType.LEGAL_ENTITY),
        (AppFormState.PERSONAL, FormType.SELF_EMPLOYED),
        (AppFormState.PAYMENT_DETAILS, FormType.SELF_EMPLOYED),
        (AppFormState.SUBMIT, FormType.SELF_EMPLOYED),
    ],
)
def test_state(get_user_with_app_form_for_external, state, form_type):
    api_client, login = get_user_with_app_form_for_external
    app_form_state = AppFormBackend(
        api_client=api_client, fake_login=login
    ).get_signup_state()
    SignupExternal(api_client=api_client, fake_login=login).check_appform_state(
        expected_state=app_form_state, state=state
    )


@allure.id(850810)
@allure.title("[External] Проверка получения текущего состояния анкеты для нерезидента")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.CONTENT_SITE), Service.MARKET)],
)
@pytest.mark.parametrize("is_resident", [False])
def test_non_resident_state(
    get_user_with_empty_app_form_for_external, additional_params, services, is_resident
):
    api_client, login = get_user_with_empty_app_form_for_external
    app_form = AppFormBackend(
        api_client=api_client, fake_login=login, is_resident=is_resident
    )
    app_form.fill_signup_type(form_type=FormTypesData.LEGAL_ENTITY_RU)
    signup_external = SignupExternal(api_client=api_client, fake_login=login)
    signup_external.check_appform_state(
        expected_state=app_form.get_signup_state(),
        state=AppFormState.COMPANY_DETAILS_NON_RES,
    )
    app_form.fill_legal_entity()
    signup_external.check_appform_state(
        expected_state=app_form.get_signup_state(), state=AppFormState.SIGNER_NON_RES
    )


@allure.id(850794)
@allure.title(
    "[External] Проверка получения текущего состояния анкеты по неверному uid"
)
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", 777, " "])
@pytest.mark.parametrize("services", [Service.MARKET])
def test_state_negative(get_user_with_empty_app_form_for_external, uid, services):
    api_client, login = get_user_with_empty_app_form_for_external
    response = SignupExternal(api_client=api_client, fake_login=login).get_state(
        uid=uid, status_code=HTTPStatus.NOT_FOUND
    )
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"
