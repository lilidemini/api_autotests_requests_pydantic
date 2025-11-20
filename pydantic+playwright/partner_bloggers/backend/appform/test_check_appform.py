from http import HTTPStatus

import allure
import pytest

from common.appform.constants import Errors
from common.appform.helpers import AppFormBackend
from common.appform.test_data.form_types_data import FormTypesData
from common.appform.test_data.test_data import NOT_RESIDENT_COUNTRY
from common.registration.models import TypePlace
from common.services.test_data import Service


@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.VK_GROUP), Service.CPA)],
)
@allure.id(876535)
@allure.title("Проверка информации на первом шаге анкеты")
def test_check_info_from_first_step(
    get_user_with_empty_app_form, additional_params, services
):
    api_client, user = get_user_with_empty_app_form
    AppFormBackend(api_client=api_client, fake_login=user).check_signup_data(
        service=services
    )


@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.VK_GROUP), Service.CPA)],
)
@pytest.mark.parametrize("form_type", FormTypesData.get_pb_data())
@allure.id(876533)
@allure.title("Проверка блоков анкеты для {form_type}")
def test_check_appform_blocks(
    get_user_with_empty_app_form,
    additional_params,
    services,
    form_type,
):
    api_client, user = get_user_with_empty_app_form
    AppFormBackend(api_client=api_client, fake_login=user).check_appform_blocks(
        form_type=form_type, service=services
    )


@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.VK_GROUP), Service.CPA)],
)
@allure.id(876538)
@allure.title("Проверка заполнения анкеты СМЗ")
def test_check_app_form_self_employed(
    get_user_with_empty_app_form, additional_params, services
):
    api_client, user = get_user_with_empty_app_form
    AppFormBackend(api_client=api_client, fake_login=user).check_fill_appform(
        form_type=FormTypesData.SELF_EMPLOYED_RU, service=services
    )


@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.VK_GROUP), Service.CPA)],
)
@allure.id(876536)
@allure.title("Проверка заполнения анкеты ЮЛ")
def test_check_app_form_legal(
    get_user_with_empty_app_form, additional_params, services
):
    api_client, user = get_user_with_empty_app_form
    AppFormBackend(
        api_client=api_client, fake_login=user
    ).check_fill_legal_entity_appform(service=services)


@pytest.mark.parametrize("form_type", FormTypesData.get_pb_data())
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.VK_GROUP)])
@allure.id(876534)
@allure.title("Проверка отправки анкеты с типом {form_type.name}")
def test_check_pdf_app_form_self_employed(
    get_user_with_approved_place, additional_params, form_type
):
    api_client, user = get_user_with_approved_place
    app_form = AppFormBackend(api_client=api_client, fake_login=user.login)
    app_form.fill_appform(form_type=form_type)
    app_form.check_download_pdf()
    app_form.fill_pdf(form_type=form_type, services=[Service.CPA])


# TO DO: Расширить параметризацию form_type на FormTypesData.get_pb_data() после фикса DI-10905
@pytest.mark.parametrize("form_type", [FormTypesData.SELF_EMPLOYED_RU])
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.TELEGRAM), Service.CPA)],
)
@allure.id(876537)
@allure.title("Проверка валидации страны для нерезидента с типом {form_type.name}")
def test_check_country_validation_for_non_res(
    get_user_with_empty_app_form, additional_params, services, form_type
):
    api_client, user = get_user_with_empty_app_form
    response = AppFormBackend(api_client=api_client, fake_login=user).set_signup_type(
        form_type=form_type,
        country=NOT_RESIDENT_COUNTRY.id,
        status_code=HTTPStatus.BAD_REQUEST,
    )
    assert Errors.ONLY_FROM_RUS.value in response.text, "Сообщение об ошибке"
