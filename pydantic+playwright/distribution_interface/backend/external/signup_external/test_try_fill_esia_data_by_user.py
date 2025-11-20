from http import HTTPStatus

import allure
import pytest

from common.common.base_enums import FormType
from common.registration.models import TypePlace
from common.services.test_data import Service

from distribution_interface.backend.appform.constants import LegalForm
from distribution_interface.backend.appform.helpers import AppFormBackend
from distribution_interface.backend.appform.test_data import AppFormState
from distribution_interface.backend.external.constants import ErrorMessages
from distribution_interface.backend.external.signup_external.helpers import SignupExternal
from distribution_interface.backend.external.signup_external.models import Block


@allure.id(855141)
@allure.title(
    "[External] Проверка существования профиля из esia и попытка его отразить в анкете"
)
@pytest.mark.smoke
@pytest.mark.parametrize("form_type", [FormType.LEGAL_ENTITY])
@pytest.mark.parametrize("legal_form", [LegalForm.IE, LegalForm.PJSC])
@pytest.mark.parametrize(
    "state",
    [
        AppFormState.COMPANY_DETAILS,
        AppFormState.PAYMENT_DETAILS,
        AppFormState.SIGNER,
        AppFormState.SUBMIT,
    ],
)
def test_try_fill_esia_data_by_user_legal(
    get_user_with_app_form_for_external, state, form_type, legal_form
):
    api_client, login = get_user_with_app_form_for_external
    esia_data = SignupExternal(
        api_client=api_client, fake_login=login
    ).try_fill_esia_data()
    app_form_data = AppFormBackend(
        api_client=api_client, fake_login=login
    ).get_personal()
    assert esia_data.block == Block(**app_form_data.dict()), "Данные не совпадают"
    assert not esia_data.is_complete, "Анкета закрыта"


@allure.id(855142)
@allure.title(
    "[External] Проверка существования профиля из esia и попытка его отразить в анкете"
)
@pytest.mark.smoke
@pytest.mark.parametrize("form_type", [FormType.SELF_EMPLOYED, FormType.INDIVIDUAL])
@pytest.mark.parametrize(
    "state", [AppFormState.PERSONAL, AppFormState.PAYMENT_DETAILS, AppFormState.SUBMIT]
)
def test_try_fill_esia_data_by_user(
    get_user_with_app_form_for_external, state, form_type
):
    api_client, login = get_user_with_app_form_for_external
    esia_data = SignupExternal(
        api_client=api_client, fake_login=login
    ).try_fill_esia_data()
    app_form_data = AppFormBackend(
        api_client=api_client, fake_login=login
    ).get_personal()
    assert esia_data.block == Block(**app_form_data.dict()), "Данные не совпадают"
    assert not esia_data.is_complete, "Анкета закрыта"


@allure.id(855150)
@allure.title(
    "[External] Попытка отразить профиль из esia в анкете при наличии контракта"
)
@pytest.mark.smoke
@pytest.mark.parametrize("service", [Service.MARKET])
def test_try_fill_esia_data_by_user_with_contract(
    get_user_with_active_contract_for_external, service
):
    api_client, user = get_user_with_active_contract_for_external
    response = SignupExternal(
        api_client=api_client, fake_login=user
    ).try_fill_esia_data(status_code=HTTPStatus.BAD_REQUEST)
    assert (
        response["data"][0]["description"] == ErrorMessages.APPFORM_ALREADY_SUBMIT
    ), "Неверное сообщение об ошибке"


@allure.id(855151)
@allure.title("[External] Попытка отразить профиль из esia в пустой анкете")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.YOUTUBE), Service.MARKET)],
)
def test_try_fill_esia_data_by_user_with_empty_appform(
    get_user_with_empty_app_form_for_external, additional_params, services
):
    api_client, login = get_user_with_empty_app_form_for_external
    esia_data = SignupExternal(
        api_client=api_client, fake_login=login
    ).try_fill_esia_data()
    app_form_data = AppFormBackend(
        api_client=api_client, fake_login=login
    ).get_personal()
    assert esia_data.block == Block(**app_form_data.dict()), "Данные не совпадают"
    assert not esia_data.is_complete, "Анкета закрыта"


@allure.id(855145)
@allure.title("[External] Попытка отразить профиль из esia в анкете по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", 777, " "])
@pytest.mark.parametrize(
    ("state", "form_type"), [(AppFormState.SUBMIT, FormType.SELF_EMPLOYED)]
)
def test_try_fill_esia_data_by_user_wrong_uid(
    get_user_with_app_form_for_external, uid, state, form_type
):
    api_client, login = get_user_with_app_form_for_external
    response = SignupExternal(
        api_client=api_client, fake_login=login
    ).try_fill_esia_data(uid=uid, status_code=HTTPStatus.NOT_FOUND)
    assert (
        response["data"]["description"] == ErrorMessages.NO_DATA
    ), "Неверная причина ошибки"
