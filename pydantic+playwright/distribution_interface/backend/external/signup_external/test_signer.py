from http import HTTPStatus

import allure
import pytest

from common.common.base_enums import (
    FormType,
    StatusMessages,
)
from common.common.utills import generate_random_string

from distribution_interface.backend.appform.constants import LegalForm
from distribution_interface.backend.appform.helpers import AppFormBackend
from distribution_interface.backend.appform.models import Signer
from distribution_interface.backend.appform.test_data import AppFormState
from distribution_interface.backend.external.constants import ErrorMessages
from distribution_interface.backend.external.signup_external.helpers import SignupExternal


@allure.id(850793)
@allure.title("[External] Проверка информации о подписанте")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type", "legal_form"),
    [(AppFormState.SUBMIT, FormType.LEGAL_ENTITY, LegalForm.PJSC)],
)
def test_get_signer(get_user_with_app_form_for_external, state, form_type, legal_form):
    api_client, login = get_user_with_app_form_for_external
    signup_signer = SignupExternal(api_client=api_client, fake_login=login).get_signer()
    appform_signer = AppFormBackend(
        api_client=api_client, fake_login=login
    ).get_signer()
    appform_signer.possible_document_types = None
    appform_signer.document_scan = None
    assert signup_signer == appform_signer, "Неверная информация о подписанте"


@allure.id(850808)
@allure.title("[External] Проверка заполнения информации о подписанте")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type", "legal_form"),
    [(AppFormState.SIGNER, FormType.LEGAL_ENTITY, LegalForm.LLC)],
)
def test_fill_signer(get_user_with_app_form_for_external, state, form_type, legal_form):
    api_client, login = get_user_with_app_form_for_external
    SignupExternal(api_client=api_client, fake_login=login).check_signer(
        body=AppFormBackend(api_client=api_client, fake_login=login).prepare_signer()
    )


@allure.id(850789)
@allure.title("[External] Проверка получения информации о подписанте по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", 777, " "])
@pytest.mark.parametrize(
    ("state", "form_type", "legal_form"),
    [(AppFormState.SIGNER, FormType.LEGAL_ENTITY, LegalForm.JSC)],
)
def test_get_signer_negative(
    get_user_with_app_form_for_external, uid, state, form_type, legal_form
):
    api_client, login = get_user_with_app_form_for_external
    response = SignupExternal(api_client=api_client, fake_login=login).get_signer(
        uid=uid, status_code=HTTPStatus.NOT_FOUND
    )
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"


@allure.id(850788)
@allure.title(
    "[External] Проверка заполнения информации о подписанте неверными данными"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type", "legal_form"),
    [(AppFormState.SIGNER, FormType.LEGAL_ENTITY, LegalForm.JSC)],
)
def test_fill_signer_negative(
    get_user_with_app_form_for_external, state, form_type, legal_form
):
    api_client, login = get_user_with_app_form_for_external
    document_type = 0
    response = (
        SignupExternal(api_client=api_client, fake_login=login)
        .set_signer(
            body=Signer(
                document_type=document_type,
                position=generate_random_string(),
                full_name=generate_random_string(),
            ),
            status_code=HTTPStatus.BAD_REQUEST,
        )
        .json()
    )
    assert response["data"][0][
        "description"
    ] == ErrorMessages.WRONG_DOCUMENT_TYPE.format(
        value=document_type
    ), "Неверная причина ошибки"
