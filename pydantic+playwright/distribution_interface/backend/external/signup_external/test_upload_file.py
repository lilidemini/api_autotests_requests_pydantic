from http import HTTPStatus

import allure
import pytest

from common.common.base_enums import (
    FormType,
    StatusMessages,
)

from distribution_interface.backend.appform.test_data import AppFormState
from distribution_interface.backend.external.signup_external.helpers import SignupExternal


@allure.id(850811)
@allure.title("[External] Проверка загрузки файла")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type"), [(AppFormState.SUBMIT, FormType.INDIVIDUAL)]
)
def test_upload_file(get_user_with_app_form_for_external, state, form_type):
    api_client, login = get_user_with_app_form_for_external
    SignupExternal(api_client=api_client, fake_login=login).upload_file()


@allure.id(850803)
@allure.title("[External] Проверка загрузки файла по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", 777, " "])
@pytest.mark.parametrize(
    ("state", "form_type"), [(AppFormState.SUBMIT, FormType.INDIVIDUAL)]
)
def test_upload_file_negative(
    get_user_with_app_form_for_external, uid, state, form_type
):
    api_client, login = get_user_with_app_form_for_external
    response = SignupExternal(api_client=api_client, fake_login=login).upload_file(
        uid=uid, status_code=HTTPStatus.NOT_FOUND
    )
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"
