import allure
import pytest

from common.common.base_enums import (
    FormType,
    Site,
)
from common.contract.helpers import Contract
from common.registration.models import (
    ServiceSelfBranch,
    TypePlace,
)
from common.services.test_data import Service
from common.users.db_actions import User
from common.users.test_data import get_fake_login_user

from distribution_interface.backend.appform.helpers import AppFormBackend
from distribution_interface.backend.appform.test_data import (
    AppFormState,
    FormTypesData,
)
from distribution_interface.backend.appform.utils import select_country
from distribution_interface.frontend.pages.appform_page import AppformPage


@allure.id(798693)
@allure.title("[UI] [Анкета] Проверка первого шага анкеты на {lang} языке")
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("additional_params", "services"),
    ServiceSelfBranch.get_services_for_app_form(),
)
def test_check_appform_first_step(
    get_user_with_empty_app_form, additional_params, services, lang, page
):
    user, api_client = get_user_with_empty_app_form
    api = AppFormBackend(api_client=api_client, fake_login=user, lang=lang)
    AppformPage(page=page, lang=lang) \
        .open_page() \
        .check_first_step(signup_type_info=api.get_signup_type(), country=select_country(lang=lang))


@allure.id(798697)
@allure.title(
    "[UI] [Анкета] Проверка шага анкеты с персональными данными на {lang} языке"
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("additional_params", "state", "form_type"),
    [
        (
            dict(type_place=TypePlace.CONTENT_SITE),
            AppFormState.PERSONAL,
            FormType.INDIVIDUAL,
        ),
        (
            dict(type_place=TypePlace.CONTENT_SITE),
            AppFormState.PERSONAL,
            FormType.SELF_EMPLOYED,
        ),
    ],
)
def test_check_appform_personal_step(
    get_user_with_app_form_state, additional_params, state, form_type, lang, page
):
    user, api_client = get_user_with_app_form_state
    personal_data, _ = AppFormBackend(
        api_client=api_client, fake_login=user, lang=lang
    ).prepare_personal()
    AppformPage(page=page, lang=lang) \
        .open_page() \
        .check_personal_step(personal_data) \
        .fill_personal_step(personal_data)


@allure.id(798696)
@allure.title("[UI] [Анкета] Проверка шага анкеты со СНИЛС-ом на {lang} языке")
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("additional_params", "state", "form_type"),
    [
        (dict(type_place=TypePlace.CONTENT_SITE), AppFormState.SNILS, FormType.INDIVIDUAL)
    ],
)
def test_check_appform_snils_step(
    get_user_with_app_form_state,
    additional_params,
    state,
    form_type,
    lang,
    page,
):
    user, api_client = get_user_with_app_form_state
    api = AppFormBackend(api_client=api_client, fake_login=user, lang=lang)
    AppformPage(page=page, lang=lang) \
        .open_page() \
        .check_snils_step() \
        .fill_snils_step(api.fill_snils())


@allure.id(798695)
@allure.title(
    "[UI] [Анкета] Проверка шага анкеты с банковскими реквизитами на {lang} языке"
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.CONTENT_SITE)])
@pytest.mark.parametrize(
    ("state", "form_type", "is_resident"),
    [
        (AppFormState.PAYMENT_DETAILS, FormType.INDIVIDUAL, True),
        (AppFormState.PAYMENT_DETAILS, FormType.LEGAL_ENTITY, True),
        (AppFormState.PAYMENT_DETAILS_LEGAL, FormType.INDIVIDUAL_NON_RES, False),
        (AppFormState.PAYMENT_DETAILS_LEGAL, FormType.LEGAL_ENTITY_NON_RES, False),
    ],
)
def test_check_appform_payment_details_step(
    get_user_with_app_form_state,
    additional_params,
    state,
    form_type,
    is_resident,
    lang,
    page,
):
    user, api_client = get_user_with_app_form_state
    api = AppFormBackend(
        api_client=api_client, fake_login=user, lang=lang, is_resident=is_resident
    )
    AppformPage(page=page, lang=lang) \
        .open_page() \
        .check_payment_details_step(form_type) \
        .fill_payment_details_step(api.prepare_bank_info(form_type=form_type), form_type)


@allure.id(798700)
@allure.title(
    "[UI] [Анкета] Проверка шага анкеты с реквизитами организации на {lang} языке"
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.CONTENT_SITE)])
@pytest.mark.parametrize(
    ("state", "form_type", "is_resident"),
    [
        (AppFormState.COMPANY_DETAILS, FormType.LEGAL_ENTITY, True),
        (AppFormState.COMPANY_DETAILS_NON_RES, FormType.LEGAL_ENTITY_NON_RES, False),
    ],
)
def test_check_appform_legal_entity_step(
    get_user_with_app_form_state,
    additional_params,
    state,
    form_type,
    is_resident,
    lang,
    page,
):
    user, api_client = get_user_with_app_form_state
    api = AppFormBackend(
        api_client=api_client, fake_login=user, lang=lang, is_resident=is_resident
    )
    AppformPage(page=page, lang=lang, is_resident=is_resident) \
        .open_page() \
        .check_legal_entity() \
        .fill_legal_entity_step(api.prepare_legal_entity(), api.fill_legal_entity())


@allure.id(798702)
@allure.title("[UI] [Анкета] Проверка шага анкеты с подписантом на {lang} языке")
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.CONTENT_SITE)])
@pytest.mark.parametrize(
    ("state", "form_type"), [(AppFormState.SIGNER, FormType.LEGAL_ENTITY)]
)
def test_check_appform_signer_step(
    get_user_with_app_form_state, additional_params, state, form_type, lang, page
):
    AppformPage(page=page, lang=lang) \
        .open_page() \
        .check_signer() \
        .fill_signer_step()


@allure.id(798694)
@allure.title("[UI] [Анкета] Проверка шага анкеты с самозанятостью на {lang} языке")
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("additional_params", "state", "form_type"),
    [
        (
            dict(type_place=TypePlace.CONTENT_SITE),
            AppFormState.PERSONAL,
            FormType.SELF_EMPLOYED,
        )
    ],
)
def test_check_appform_self_employed_step(
    get_user_with_app_form_state, additional_params, state, form_type, lang, page
):
    user, api_client = get_user_with_app_form_state
    personal_data, _ = AppFormBackend(
        api_client=api_client, fake_login=user, lang=lang
    ).prepare_personal()
    AppformPage(page=page, lang=lang) \
        .open_page() \
        .fill_personal_step(personal_data) \
        .check_self_employed() \
        .fill_self_employed_step()


@allure.id(798699)
@allure.title("[UI] [Анкета] Проверка последнего шага анкеты на {lang} языке")
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("additional_params", "state", "form_type"),
    [
        (
            dict(type_place=TypePlace.CONTENT_SITE),
            AppFormState.SUBMIT,
            FormType.LEGAL_ENTITY,
        )
    ],
)
def test_check_appform_submit_step(
    get_user_with_app_form_state, additional_params, state, form_type, lang, page
):
    user, _ = get_user_with_app_form_state
    AppformPage(page=page, lang=lang, fake_login=user) \
        .open_page() \
        .check_submit_step()


@allure.id(798703)
@allure.title("[UI] [Анкета] Проверка заполнения анкеты физическим лицом")
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [
        (dict(type_place=TypePlace.CONTENT_SITE), [Service.TRAVEL])
    ],
)
def test_check_fill_appform_individual(
    get_registered_user_with_empty_app_form, additional_params, services, page
):
    api_client, user = get_registered_user_with_empty_app_form
    api = AppFormBackend(api_client=api_client, fake_login=user.login)
    personal_data, _ = api.prepare_personal()
    services = User(
        structure=get_fake_login_user(user.login)
    ).get_user_connected_programs()
    bank_info = api.prepare_bank_info(form_type=FormType.INDIVIDUAL)
    AppformPage(page=page) \
        .open_page() \
        .fill_first_step(form_type=FormTypesData.INDIVIDUAL_RU, country=select_country()) \
        .fill_personal_step(personal_data) \
        .fill_snils_step(api.fill_snils()) \
        .fill_payment_details_step(bank_info, form_type=FormType.INDIVIDUAL) \
        .fill_submit_step(services)
    Contract(api_client=api_client, fake_login=user.login).check_contracts_services(
        services=services
    )


@allure.id(798701)
@allure.title("[UI] [Анкета] Проверка заполнения анкеты юридическим лицом")
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.CONTENT_SITE), [Service.GAMES, Service.TAXI])],
)
@pytest.mark.parametrize("is_resident", [False])
def test_check_fill_appform_legal(
    get_registered_user_with_empty_app_form,
    additional_params,
    services,
    is_resident,
    page,
):
    api_client, user = get_registered_user_with_empty_app_form
    api = AppFormBackend(
        api_client=api_client, fake_login=user.login, is_resident=is_resident
    )
    services = User(
        structure=get_fake_login_user(user.login)
    ).get_user_connected_programs()
    bank_info = api.prepare_bank_info(form_type=FormType.LEGAL_ENTITY)
    AppformPage(page=page, is_resident=is_resident) \
        .open_page() \
        .fill_first_step(form_type=FormTypesData.LEGAL_ENTITY_RU, country=select_country(is_resident=is_resident)) \
        .fill_legal_entity_step(api.prepare_legal_entity(), api.fill_legal_entity()) \
        .fill_signer_step() \
        .fill_payment_details_step(bank_info, form_type=FormType.LEGAL_ENTITY_NON_RES) \
        .fill_submit_step(services)
    Contract(api_client=api_client, fake_login=user.login).check_contracts_services(
        services=services
    )


@allure.id(798698)
@allure.title("[UI] [Анкета] Проверка заполнения анкеты самозанятого")
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.CONTENT_SITE), [Service.MARKET])],
)
def test_check_fill_appform_self_employed(
    get_registered_user_with_empty_app_form,
    additional_params,
    services,
    page,
):
    api_client, user = get_registered_user_with_empty_app_form
    api = AppFormBackend(api_client=api_client, fake_login=user.login)
    personal_data, _ = api.prepare_personal()
    services = User(
        structure=get_fake_login_user(user.login)
    ).get_user_connected_programs()
    bank_info = api.prepare_bank_info(form_type=FormType.SELF_EMPLOYED)
    AppformPage(page=page) \
        .open_page() \
        .fill_first_step(form_type=FormTypesData.SELF_EMPLOYED_RU, country=select_country()) \
        .fill_personal_step(personal_data) \
        .fill_self_employed_step() \
        .fill_snils_step(api.fill_snils()) \
        .fill_payment_details_step(bank_info, form_type=FormType.SELF_EMPLOYED) \
        .fill_submit_step(services)
    Contract(api_client=api_client, fake_login=user.login).check_contracts_services(
        services=services
    )


@allure.id(798790)
@allure.title("[UI] [Анкета] Проверка отображения данных, заполненных при маркировке рекламы")
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("additional_params", "state", "form_type", "is_ord_filled", "signup_site"),
    [
        (dict(type_place=TypePlace.CONTENT_SITE), AppFormState.PERSONAL, FormType.INDIVIDUAL, True, Site.DI)
    ],
)
def test_check_data_from_labeling(
    get_user_with_app_form_and_ord_filled, additional_params, state, form_type, is_ord_filled, signup_site, lang, page
):
    AppformPage(page=page, lang=lang) \
        .open_page() \
        .check_pre_filled_data()


@allure.id(813403)
@allure.title("[UI] [Анкета] Проверка обновления блоков анкеты при изменении типа сотрудничества")
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [(dict(type_place=TypePlace.CONTENT_SITE), [Service.TRAVEL])]
)
@pytest.mark.parametrize("lang", ["ru"])
def test_check_blocks_after_change_form_type(
    get_user_with_empty_app_form, additional_params, services, lang, page
):
    user, api_client = get_user_with_empty_app_form
    api = AppFormBackend(api_client=api_client, lang=lang, fake_login=user)
    personal_data, _ = api.prepare_personal()
    AppformPage(page=page, lang=lang) \
        .open_page() \
        .fill_first_step(form_type=FormTypesData.INDIVIDUAL_RU, country=select_country(lang=lang)) \
        .check_personal_step(personal_data) \
        .step_back() \
        .fill_first_step(form_type=FormTypesData.LEGAL_ENTITY_RU, country=select_country(lang=lang)) \
        .check_legal_entity()


@allure.id(813402)
@allure.title("[UI] [Анкета] Проверка отсутствия сервисов, с которыми заключен договор в плашке анкеты")
@pytest.mark.parametrize(
    ("service", "appform_service", "form_type", "lang"),
    [
        (Service.MARKET, Service.MARKET_FOR_BUSINESS, FormTypesData.SELF_EMPLOYED_RU, "ru")
    ]
)
@pytest.mark.parametrize("additional_params", [(dict(type_place=TypePlace.CONTENT_SITE))])
def test_check_no_services_with_contracts_in_appform(
    get_user_with_contract_and_app_form, service, appform_service, form_type, additional_params, lang, page
):
    AppformPage(page=page) \
        .open_page() \
        .fill_first_step(form_type=FormTypesData.INDIVIDUAL_RU) \
        .check_unsupported_services(unsupported_services=[Service.MARKET_FOR_BUSINESS])
