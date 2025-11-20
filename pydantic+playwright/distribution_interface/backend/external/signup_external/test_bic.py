from http import HTTPStatus

import allure
import pytest

from common.common.base_enums import (
    FormType,
    StatusMessages,
)

from distribution_interface.backend.appform.constants import LegalForm
from distribution_interface.backend.appform.helpers import AppFormBackend
from distribution_interface.backend.appform.test_data import AppFormState
from distribution_interface.backend.appform.utils import get_payment_details
from distribution_interface.backend.external.signup_external.helpers import SignupExternal
from distribution_interface.backend.external.signup_external.utils import check_bank_info_from_db


@allure.id(839716)
@allure.title("[External] Проверка получения информации о банке по БИК")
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
            LegalForm.PJSC,
        ),
    ],
)
def test_bic(get_user_with_app_form_for_external, state, form_type, legal_form):
    api_client, login = get_user_with_app_form_for_external
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    bic = get_payment_details(form_type=form_type)["bank_id"]
    actual_bic_info = SignupExternal(api_client=api_client, fake_login=login).get_bic(
        bic=bic
    )
    assert actual_bic_info == app_form.get_bic(
        bic=bic
    ), "Результат по внешней ручке не равен результату внутренней"
    check_bank_info_from_db(bic=bic, actual_bic_info=actual_bic_info)


@allure.id(839715)
@allure.title("[External] Проверка попытки получения данных о банке по невалидному БИК")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type", "legal_form"),
    [
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.INDIVIDUAL,
            None,
        ),
    ],
)
@pytest.mark.parametrize("bic", ["bic", "0000", " "])
def test_negative_bic(
    get_user_with_app_form_for_external, state, form_type, legal_form, bic
):
    api_client, login = get_user_with_app_form_for_external
    response = SignupExternal(api_client=api_client, fake_login=login).get_bic(
        bic=bic, status_code=HTTPStatus.NOT_FOUND
    )
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"
