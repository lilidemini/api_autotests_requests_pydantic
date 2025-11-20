from http import HTTPStatus

import allure
import pytest

from common.appform.constants import Errors
from common.appform.helpers import AppFormBackend
from common.appform.test_data.form_types_data import FormTypesData
from common.appform.test_data.states import States
from common.appform.test_data.test_data import (
    BOUND_STATUS,
    NOT_RESIDENT_COUNTRY,
    UNBOUND_STATUS,
)
from common.assessor.enums import StTransition
from common.assessor.test_data import FormTypeLabel
from common.contract.helpers import Contract
from common.places.helpers import Places
from common.registration.models import (
    ServiceSelfBranch,
    TypePlace,
)
from common.services.test_data import Service
from config import conf
from flaky import flaky


@allure.id(557534)
@allure.title("Проверка информации на первом шаге анкеты - {lang} - {services}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    ServiceSelfBranch.get_services_for_app_form(),
)
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_check_info_from_first_step(
    services, get_user_with_empty_app_form, lang, additional_params
):
    api_client, user = get_user_with_empty_app_form
    app_form = AppFormBackend(api_client=api_client, fake_login=user, lang=lang)
    app_form.check_signup_data(service=services)


@allure.id(784362)
@allure.title("Проверка блоков анкеты - {lang} - {services}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.CONTENT_SITE), Service.MARKET)],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("is_resident", [True, False])
@pytest.mark.parametrize(
    "form_type", [FormTypesData.INDIVIDUAL_RU, FormTypesData.LEGAL_ENTITY_RU]
)
def test_check_appform_blocks(
    get_user_with_empty_app_form,
    services,
    lang,
    additional_params,
    is_resident,
    form_type,
):
    api_client, user = get_user_with_empty_app_form
    AppFormBackend(
        api_client=api_client, fake_login=user, lang=lang, is_resident=is_resident
    ).check_appform_blocks(form_type=form_type, service=services)


@allure.id(784322)
@allure.title("Проверка блоков анкеты самозанятого - {lang}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.CONTENT_SITE), Service.TAXI)],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_check_self_employed_appform_blocks(
    get_user_with_empty_app_form, services, lang, additional_params
):
    api_client, user = get_user_with_empty_app_form
    AppFormBackend(
        api_client=api_client, fake_login=user, lang=lang
    ).check_appform_blocks(form_type=FormTypesData.SELF_EMPLOYED_RU, service=services)


@allure.id(784323)
@allure.title("Проверка заполнения анкеты физического лица - {lang} - {services}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.CONTENT_SITE), Service.TRAVEL)],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("is_resident", [True, False])
def test_check_app_form_individual(
    get_user_with_empty_app_form, services, lang, additional_params, is_resident
):
    api_client, user = get_user_with_empty_app_form
    AppFormBackend(
        api_client=api_client, fake_login=user, lang=lang, is_resident=is_resident
    ).check_fill_appform(form_type=FormTypesData.INDIVIDUAL_RU, service=services)


@allure.id(784321)
@allure.title("Проверка заполнения анкеты самозанятого - {lang} - {services}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.CONTENT_SITE), Service.MARKET)],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_check_app_form_self_employed(
    get_user_with_empty_app_form, services, lang, additional_params
):
    api_client, user = get_user_with_empty_app_form
    AppFormBackend(
        api_client=api_client, fake_login=user, lang=lang
    ).check_fill_appform(form_type=FormTypesData.SELF_EMPLOYED_RU, service=services)


@allure.id(784324)
@allure.title("Проверка заполнения анкеты юридического лица - {lang} - {services}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.CONTENT_SITE), Service.GAMES)],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("is_resident", [True, False])
def test_check_app_form_legal(
    get_user_with_empty_app_form, services, lang, additional_params, is_resident
):
    api_client, user = get_user_with_empty_app_form
    AppFormBackend(
        api_client=api_client, fake_login=user, lang=lang, is_resident=is_resident
    ).check_fill_legal_entity_appform(service=services)


@allure.id(784326)
@allure.title("Проверка отправки анкеты юридического лица - {lang} - {services}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.CONTENT_SITE), [Service.GAMES])],
)
@pytest.mark.parametrize("lang", ["ru"])
@pytest.mark.parametrize("is_resident", [True, False])
@flaky(max_runs=2)
def test_check_pdf_app_form_legal(
    get_registered_user_with_app_form, services, lang, additional_params, is_resident
):
    api_client, user = get_registered_user_with_app_form
    app_form = AppFormBackend(
        api_client=api_client, fake_login=user.login, lang=lang, is_resident=is_resident
    )
    app_form.fill_appform(form_type=FormTypesData.LEGAL_ENTITY_RU)
    app_form.check_download_pdf()
    app_form.fill_pdf(form_type=FormTypesData.LEGAL_ENTITY_RU, services=services)


@allure.id(784327)
@allure.title("Проверка отправки анкеты физического лица - {lang} - {services}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.CONTENT_SITE), [Service.TRAVEL])],
)
@pytest.mark.parametrize("lang", ["en"])
@pytest.mark.parametrize("is_resident", [True, False])
@flaky(max_runs=2)
def test_check_pdf_app_form_individual(
    get_registered_user_with_app_form, services, lang, additional_params, is_resident
):
    api_client, user = get_registered_user_with_app_form
    app_form = AppFormBackend(
        api_client=api_client, fake_login=user.login, lang=lang, is_resident=is_resident
    )
    app_form.fill_appform(form_type=FormTypesData.INDIVIDUAL_RU)
    app_form.check_download_pdf()
    app_form.fill_pdf(form_type=FormTypesData.INDIVIDUAL_RU, services=services)


@allure.id(784325)
@allure.title("Проверка отправки анкеты самозанятого - {lang} - {services}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.CONTENT_SITE), [Service.MARKET])],
)
@pytest.mark.parametrize("lang", ["ru"])
@flaky(max_runs=2)
def test_check_pdf_app_form_self_employed(
    get_registered_user_with_app_form, services, lang, additional_params
):
    api_client, user = get_registered_user_with_app_form
    app_form = AppFormBackend(api_client=api_client, fake_login=user.login, lang=lang)
    app_form.fill_appform(form_type=FormTypesData.SELF_EMPLOYED_RU)
    app_form.check_download_pdf()
    app_form.fill_pdf(form_type=FormTypesData.SELF_EMPLOYED_RU, services=services)


@allure.id(784329)
@allure.title(
    "Проверка автоотклонения программы, при заполнении анкеты не подходящего типа"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services", "form_type"),
    [
        (
            dict(type_place=TypePlace.CONTENT_SITE),
            [Service.EDA, Service.TRAVEL],
            FormTypesData.INDIVIDUAL_RU,
        )
    ],
)
@pytest.mark.parametrize("lang", ["ru"])
@pytest.mark.parametrize("is_resident", [True, False])
@flaky(max_runs=2)
def test_check_autoreject_program(
    get_registered_user_with_app_form,
    services,
    lang,
    additional_params,
    is_resident,
    form_type,
):
    api_client, user = get_registered_user_with_app_form
    games_service, travel_service = services
    app_form = AppFormBackend(
        api_client=api_client, fake_login=user.login, lang=lang, is_resident=is_resident
    )
    app_form.fill_appform(form_type=form_type)
    app_form.fill_pdf(form_type=form_type, services=[travel_service])
    Places(api_client=api_client, fake_login=user.login).get_place_by_program(
        program=games_service.get_program_name(), status_slug=StTransition.REJECTED
    )


@allure.id(784328)
@allure.title("Проверка перехода с физлица к статусу самозанятого")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.TELEGRAM), [Service.MARKET, Service.TRAVEL])],
)
@pytest.mark.parametrize("form_type", [FormTypesData.INDIVIDUAL_RU])
@flaky(max_runs=2)
def test_check_change_type_to_self_employed(
    get_registered_user_with_app_form,
    services,
    additional_params,
    form_type,
):
    api_client, user = get_registered_user_with_app_form
    market_service, travel_service = services
    app_form = AppFormBackend(api_client=api_client, fake_login=user.login)
    app_form.fill_appform(form_type=FormTypesData.INDIVIDUAL_RU)
    app_form.fill_pdf(form_type=form_type, services=[travel_service])
    app_form.fill_self_employed()
    app_form.fill_pdf(
        form_type=FormTypesData.SELF_EMPLOYED_RU, services=[market_service]
    )


@allure.id(794587)
@allure.title("Проверка отсутствия типа самозанятый для нерезидента")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.TELEGRAM), Service.MARKET)],
)
@pytest.mark.parametrize("form_type", [FormTypesData.SELF_EMPLOYED_RU])
@flaky(max_runs=2)
def test_check_no_self_employment_for_non_res(
    get_user_with_empty_app_form,
    services,
    additional_params,
    form_type,
):
    api_client, user = get_user_with_empty_app_form
    response = AppFormBackend(api_client=api_client, fake_login=user).set_signup_type(
        form_type=form_type,
        country=NOT_RESIDENT_COUNTRY.id,
        status_code=HTTPStatus.BAD_REQUEST,
    )
    assert Errors.ONLY_FROM_RUS.value in response.text, "Сообщение об ошибке"


@allure.id(794586)
@allure.title(
    "Проверка попадания на последний шаг анкеты при подключении к новой программе"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.TELEGRAM), [Service.MARKET, Service.REALTY])],
)
@pytest.mark.parametrize("form_type", [FormTypesData.LEGAL_ENTITY_RU])
@flaky(max_runs=2)
def test_check_appform_step_resident(
    get_registered_user_with_app_form,
    services,
    additional_params,
    form_type,
):
    api_client, user = get_registered_user_with_app_form
    market_service, realty_service = services
    app_form = AppFormBackend(api_client=api_client, fake_login=user.login)
    app_form.fill_appform(form_type=FormTypesData.INDIVIDUAL_RU)
    app_form.fill_pdf(form_type=form_type, services=[market_service])
    assert app_form.get_signup_state() == States.LAST_STEP.value
    app_form.check_pdf_block(form_type, services=[realty_service])


@allure.id(794589)
@allure.title(
    "Проверка попадания на предпоследний шаг анкеты при подключении к новой программе нерезидента"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services", "form_type"),
    [
        (
            dict(type_place=TypePlace.TELEGRAM),
            [Service.MARKET, Service.TAXI],
            FormTypesData.LEGAL_ENTITY_RU,
        )
    ],
)
@flaky(max_runs=2)
def test_check_appform_step_non_resident(
    get_registered_user_with_app_form,
    services,
    additional_params,
    form_type,
):
    api_client, user = get_registered_user_with_app_form
    market_service, taxi_service = services
    app_form = AppFormBackend(
        api_client=api_client, fake_login=user.login, is_resident=False
    )
    app_form.fill_appform(form_type=form_type)
    app_form.fill_pdf(form_type=form_type, services=[market_service])
    assert app_form.get_signup_state() == States.CHANGE_BANK_STATE.value
    app_form.fill_bank(form_type=form_type)
    app_form.fill_pdf(form_type=form_type, services=[taxi_service])


@allure.id(794588)
@allure.title("Проверка отправки заявок для нескольких программ")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services", "form_type"),
    [
        (
            dict(type_place=TypePlace.CONTENT_SITE),
            [Service.MARKET, Service.TRAVEL, Service.TAXI, Service.GAMES],
            FormTypesData.LEGAL_ENTITY_RU,
        )
    ],
)
@flaky(max_runs=2)
def test_check_appform_for_all_programs(
    get_registered_user_with_app_form,
    services,
    additional_params,
    form_type,
):
    api_client, user = get_registered_user_with_app_form
    app_form = AppFormBackend(api_client=api_client, fake_login=user.login)
    app_form.fill_appform(form_type=form_type)
    app_form.check_pdf_block(form_type=form_type, services=services)
    app_form.fill_pdf(form_type=form_type, services=services)
    Contract(api_client=api_client, fake_login=user.login).check_contracts_services(
        services=services
    )


@allure.id(817415)
@allure.title(
    "Проверка возможности заключить договор в ДИ после заключения договора в РСЯдБ"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [
        (
            dict(type_place=TypePlace.CONTENT_SITE),
            [Service.MARKET],
        )
    ],
)
@pytest.mark.parametrize("form_type", [FormTypesData.LEGAL_ENTITY_RU])
@flaky(max_runs=2)
def test_check_submit_contract_after_submit_in_pb(
    get_user_with_contract_in_pb_and_empty_app_form,
    services,
    additional_params,
    form_type,
):
    api_client, user = get_user_with_contract_in_pb_and_empty_app_form
    AppFormBackend(api_client=api_client, fake_login=user).fill_pdf(
        form_type=form_type, services=services
    )
    Contract(api_client=api_client, fake_login=user).check_contracts_services(
        services=services
    )


@allure.id(856848)
@allure.title(
    "Проверка наличия сервисов на последнем шаге при заполнении анкеты как СМЗ через асессоров"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("service", "form_type"), [(Service.MARKET, FormTypeLabel.OFFER_SELF_EMPLOYED)]
)
def test_check_submit_state_for_assessor_appform(
    get_user_with_trial_and_appform, service, form_type
):
    api_client, user = get_user_with_trial_and_appform
    state = AppFormBackend(api_client=api_client, fake_login=user).get_pdf()
    assert state.services, "Отсутствует оферта для сервисов"


@allure.id(857296)
@allure.title("Проверка реального СМЗ")
@pytest.mark.smoke
@pytest.mark.parametrize("services", [Service.TRAVEL])
@pytest.mark.parametrize("test_user", [conf.test_users.user_1])
def test_real_self_employed(
    get_user_with_empty_app_form_and_inn_mock, services, test_user
):
    api_client, login = get_user_with_empty_app_form_and_inn_mock
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    app_form.fill_signup_type(form_type=FormTypesData.SELF_EMPLOYED_RU)
    app_form.fill_personal(
        first_name=test_user.FIRST_NAME,
        last_name=test_user.LAST_NAME,
        patronym=test_user.PATRONYM,
        pass_number=test_user.PASSPORT,
        birth_date=test_user.BIRTH_DATE,
    )
    get_result = app_form.get_self_employed()
    assert get_result.fns_status == BOUND_STATUS, "Неверный статус доступа к ЛК"
    app_form.fill_self_employed()
    assert (
        app_form.get_signup_state() == States.SNILS.value
    ), "Анкета не в том состоянии"


@allure.id(857298)
@allure.title("Проверка валидации подключения Яндекс Вертикалей для СМЗ")
@pytest.mark.smoke
@pytest.mark.parametrize("services", [Service.TRAVEL])
@pytest.mark.parametrize("test_user", [conf.test_users.user_2])
def test_real_self_employed_wo_vertical(
    get_user_with_empty_app_form_and_inn_mock, services, test_user
):
    api_client, login = get_user_with_empty_app_form_and_inn_mock
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    app_form.fill_signup_type(form_type=FormTypesData.SELF_EMPLOYED_RU)
    app_form.fill_personal(
        first_name=test_user.FIRST_NAME,
        last_name=test_user.LAST_NAME,
        patronym=test_user.PATRONYM,
        pass_number=test_user.PASSPORT,
        birth_date=test_user.BIRTH_DATE,
    )
    get_result = app_form.get_self_employed()
    assert get_result.fns_status == UNBOUND_STATUS, "Неверный статус доступа к ЛК"
    response = app_form.fill_self_employed(status_code=HTTPStatus.BAD_REQUEST)
    assert (
        response["content"] == Errors.NALOG_PERMISSIONS.value
    ), "Неверное сообщение об ошибке"
