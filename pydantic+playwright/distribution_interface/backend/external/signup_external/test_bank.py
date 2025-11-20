from http import HTTPStatus

import allure
import pytest

from common.common.base_enums import (
    FormType,
    StatusMessages,
)

from distribution_interface.backend.appform.constants import LegalForm
from distribution_interface.backend.appform.helpers import AppFormBackend
from distribution_interface.backend.appform.models import Bank
from distribution_interface.backend.appform.test_data import (
    ACCOUNT_NUMBER,
    BIC,
    AppFormState,
)
from distribution_interface.backend.external.constants import ErrorMessages
from distribution_interface.backend.external.signup_external.helpers import SignupExternal


@allure.id(850804)
@allure.title("[External] Проверка получения банковских реквизитов")
@pytest.mark.smoke
@pytest.mark.parametrize("state", [AppFormState.SUBMIT])
@pytest.mark.parametrize(
    "form_type", [FormType.INDIVIDUAL, FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY]
)
def test_get_type(get_user_with_app_form_for_external, state, form_type):
    api_client, login = get_user_with_app_form_for_external
    signup_bank = SignupExternal(api_client=api_client, fake_login=login).get_bank()
    appform_bank = AppFormBackend(api_client=api_client, fake_login=login).get_bank()
    appform_bank.bank_type = None
    appform_bank.possible_bank_types = None
    assert signup_bank == appform_bank, "Банковские реквизиты не совпадают"


@allure.id(850800)
@allure.title("[External] Проверка заполнения банковских реквизитов")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type", "legal_form"),
    [
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.INDIVIDUAL,
            None,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.SELF_EMPLOYED,
            None,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.LEGAL_ENTITY,
            LegalForm.LLC,
        ),
    ],
)
def test_get_bank(get_user_with_app_form_for_external, state, form_type, legal_form):
    api_client, login = get_user_with_app_form_for_external
    SignupExternal(api_client=api_client, fake_login=login).check_payment_details(
        form_type=form_type
    )


@allure.id(850798)
@allure.title("[External] Проверка получения банковских реквизитов по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", 777, " "])
@pytest.mark.parametrize(
    ("state", "form_type"), [(AppFormState.PAYMENT_DETAILS, FormType.INDIVIDUAL)]
)
def test_get_bank_negative(get_user_with_app_form_for_external, uid, state, form_type):
    api_client, login = get_user_with_app_form_for_external
    response = SignupExternal(
        api_client=api_client, fake_login=login
    ).get_self_employed(uid=uid, status_code=HTTPStatus.NOT_FOUND)
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"


@allure.id(850805)
@allure.title("[External] Проверка заполнения банковских реквизитов неверными данными")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type"), [(AppFormState.PAYMENT_DETAILS, FormType.INDIVIDUAL)]
)
@pytest.mark.parametrize(
    ("bic", "account_nr", "error"),
    [
        ("0000", ACCOUNT_NUMBER, ErrorMessages.WRONG_BIC),
        (BIC, "0000", ErrorMessages.WRONG_ACCOUNT_NUMBER),
    ],
)
def test_fill_bank_negative(
    get_user_with_app_form_for_external, state, form_type, bic, account_nr, error
):
    api_client, login = get_user_with_app_form_for_external
    response = (
        SignupExternal(api_client=api_client, fake_login=login)
        .set_bank(
            body=Bank(bic=bic, account_nr=account_nr),
            status_code=HTTPStatus.BAD_REQUEST,
        )
        .json()
    )
    assert response["data"][0]["description"] == error, "Неверная причина ошибки"
