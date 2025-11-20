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
from distribution_interface.backend.external.constants import ErrorMessages
from distribution_interface.backend.external.signup_external.helpers import SignupExternal


@allure.id(855155)
@allure.title("[External] Проверка скачивания оферты")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type"), [(AppFormState.SUBMIT, FormTypesData.SELF_EMPLOYED_RU)]
)
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.TELEGRAM), [Service.MARKET])],
)
def test_pdf(
    get_registered_user_with_app_form_for_external,
    additional_params,
    services,
    form_type,
    state,
):
    api_client, user = get_registered_user_with_app_form_for_external
    AppFormBackend(api_client=api_client, fake_login=user.login).fill_appform(
        form_type=form_type
    )
    pdf = SignupExternal(api_client=api_client, fake_login=user.login).download_pdf()
    assert pdf.text, "Нет содержимого файла"


@allure.id(855152)
@allure.title("[External] Проверка скачивания оферты при наличии заключенного договора")
@pytest.mark.smoke
@pytest.mark.parametrize("service", [Service.MARKET])
def test_pdf_with_contract(get_user_with_active_contract_for_external, service):
    api_client, user = get_user_with_active_contract_for_external
    response = SignupExternal(api_client=api_client, fake_login=user).download_pdf(
        status_code=HTTPStatus.NOT_FOUND
    )
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"


@allure.id(855157)
@allure.title("[External] Проверка скачивания оферты до ее создания")
@pytest.mark.smoke
@pytest.mark.parametrize("services", [Service.MARKET])
def test_pdf_before_creation(get_user_with_empty_app_form_for_external, services):
    api_client, user = get_user_with_empty_app_form_for_external
    response = SignupExternal(api_client=api_client, fake_login=user).download_pdf(
        status_code=HTTPStatus.NOT_FOUND
    )
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"


@allure.id(855147)
@allure.title("[External] Проверка скачивания оферты по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", 777, " "])
@pytest.mark.parametrize(
    ("state", "form_type"), [(AppFormState.SUBMIT, FormType.SELF_EMPLOYED)]
)
def test_pdf_wrong_uid(get_user_with_app_form_for_external, uid, state, form_type):
    api_client, login = get_user_with_app_form_for_external
    response = SignupExternal(api_client=api_client, fake_login=login).download_pdf(
        uid=uid, status_code=HTTPStatus.NOT_FOUND
    )
    assert (
        response.json()["data"]["description"] == ErrorMessages.NO_DATA
    ), "Неверная причина ошибки"
