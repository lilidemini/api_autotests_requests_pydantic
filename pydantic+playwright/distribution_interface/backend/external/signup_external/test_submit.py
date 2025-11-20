from http import HTTPStatus

import allure
import pytest

from common.common.base_enums import FormType
from common.contract.helpers import Contract
from common.registration.models import TypePlace
from common.services.test_data import Service

from distribution_interface.backend.appform.constants import LegalForm
from distribution_interface.backend.appform.helpers import AppFormBackend
from distribution_interface.backend.appform.test_data import (
    AppFormState,
    FormTypesData,
    States,
)
from distribution_interface.backend.external.constants import ErrorMessages
from distribution_interface.backend.external.signup_external.helpers import SignupExternal


@allure.id(855153)
@allure.title("[External] Проверка отправки заявки")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("form_type", "legal_form"),
    [
        (FormTypesData.SELF_EMPLOYED_RU, None),
        (FormTypesData.LEGAL_ENTITY_RU, LegalForm.JSC),
        (FormTypesData.LEGAL_ENTITY_RU, LegalForm.IE),
    ],
)
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.TELEGRAM), [Service.MARKET])],
)
def test_submit(
    get_registered_user_with_app_form_for_external,
    additional_params,
    services,
    form_type,
    legal_form,
):
    api_client, user = get_registered_user_with_app_form_for_external
    AppFormBackend(api_client=api_client, fake_login=user.login).fill_appform(
        form_type=form_type
    )
    SignupExternal(api_client=api_client, fake_login=user.login).submit()
    Contract(api_client=api_client, fake_login=user.login).check_contracts_services(
        services=services
    )


@allure.id(855156)
@allure.title("[External] Проверка отправки заявки для одного сервиса")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("form_type", "legal_form"),
    [
        (FormTypesData.LEGAL_ENTITY_RU, LegalForm.JSC),
    ],
)
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [
        (
            dict(type_place=TypePlace.TELEGRAM),
            [Service.MARKET, Service.TRAVEL],
        )
    ],
)
def test_submit_one_service(
    get_registered_user_with_app_form_for_external,
    additional_params,
    services,
    form_type,
    legal_form,
):
    api_client, user = get_registered_user_with_app_form_for_external
    market_service, travel_service = services
    app_form = AppFormBackend(api_client=api_client, fake_login=user.login)
    app_form.fill_appform(form_type=form_type)
    SignupExternal(api_client=api_client, fake_login=user.login).submit()
    Contract(api_client=api_client, fake_login=user.login).check_contracts_services(
        services=[market_service]
    )
    assert (
        app_form.get_signup_state() == States.LAST_STEP.value
    ), "Анкета не находится на последнем шаге"
    app_form.check_pdf_block(form_type, services=[travel_service])


@allure.id(855154)
@allure.title("[External] Проверка отправки уже отправленной заявки")
@pytest.mark.smoke
@pytest.mark.parametrize("service", [Service.MARKET])
def test_submit_negative(get_user_with_active_contract_for_external, service):
    api_client, user = get_user_with_active_contract_for_external
    response = SignupExternal(api_client=api_client, fake_login=user).submit(
        status_code=HTTPStatus.BAD_REQUEST
    )
    assert (
        response["data"][0]["description"] == ErrorMessages.APPFORM_ALREADY_SUBMIT
    ), "Неверное сообщение об ошибке"


@allure.id(855146)
@allure.title("[External] Проверка отправки заявки по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", 777, " "])
@pytest.mark.parametrize(
    ("state", "form_type"), [(AppFormState.SUBMIT, FormType.SELF_EMPLOYED)]
)
def test_submit_wrong_uid(get_user_with_app_form_for_external, uid, state, form_type):
    api_client, login = get_user_with_app_form_for_external
    response = SignupExternal(api_client=api_client, fake_login=login).submit(
        uid=uid, status_code=HTTPStatus.NOT_FOUND
    )
    assert (
        response["data"]["description"] == ErrorMessages.NO_DATA
    ), "Неверная причина ошибки"
