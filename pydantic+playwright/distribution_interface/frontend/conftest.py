import allure
import playwright
import pytest

from common.common.api_client import ApiClient
from common.common.base_enums import (
    FormType,
    Site,
)
from common.common.base_models import PassportUserStructure
from common.contract.test_data import (
    ContractsStatus,
    Residency,
)
from common.frontend.conf_func import set_browser_params
from common.places.helpers import Places
from common.places.models import EmptyPlaceStructure
from common.programs.helpers import Programs
from common.services.test_data import Service
from common.users.db_actions import User
from common.users.helpers import AdminUser
from conf_func import f_process_moderation_and_review
from config import conf
from playwright.sync_api import BrowserContext

from distribution_interface.backend.appform.test_data import AppFormState


@pytest.fixture
def get_authorize_user_with_confirm_place(
    get_authorize_user: tuple[PassportUserStructure, ApiClient]
):
    user, api_client = get_authorize_user

    places = Places(api_client=api_client, fake_login=user.login)
    places.confirm_place()

    return places.get_empty_places_info()[0], user, api_client


@pytest.fixture
def get_authorize_user_with_program(
    get_authorize_user_with_confirm_place: tuple[
        EmptyPlaceStructure, PassportUserStructure, ApiClient
    ],
    service: Service,
):
    place, user, api_client = get_authorize_user_with_confirm_place

    programs = Programs(api_client=api_client, fake_login=user.login)
    programs.connect_to_programs(services=[service], place_id=place.id)
    return place, api_client


@pytest.fixture
def get_user_with_contracts(
    context: BrowserContext,
    lang: str,
    is_resident: Residency,
    contracts_number: int = 4,
):
    admin = AdminUser(url=conf.base_url)
    admin.set_admin_cookies(lang=lang)
    user = User.get_user_with_contracts(
        contracts_number=contracts_number, is_resident=is_resident
    )
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    set_browser_params(admin.api, context, lang, user)
    return user, admin.api


@pytest.fixture
def get_invited_user_with_contracts(
    get_invited_user_with_contract, context: BrowserContext, lang: str
):
    _, user = get_invited_user_with_contract
    admin = AdminUser(url=conf.base_url)
    admin.set_admin_cookies(lang=lang)
    set_browser_params(admin.api, context, lang, user)
    return user, admin.api


@pytest.fixture
def get_user_with_contract(
    context: BrowserContext,
    lang: str,
    service: Service,
    status: ContractsStatus,
):
    admin = AdminUser(url=conf.base_url)
    admin.set_admin_cookies(lang=lang)
    user = (
        User.get_user_with_active_contract(service=service)
        if status == ContractsStatus.ACTIVE
        else User.get_user_with_terminated_contract(service=service)
    )
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    set_browser_params(admin.api, context, lang, user)
    return user, admin.api


@pytest.fixture
def get_user_with_empty_app_form(
    context: BrowserContext, lang: str, services: list[Service]
):
    admin = AdminUser(url=conf.base_url)
    admin.set_admin_cookies(lang=lang)
    user = User.get_user_by_empty_app_form(
        services=services if isinstance(services, list) else [services]
    )
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    set_browser_params(admin.api, context, lang, user)
    return user, admin.api


@pytest.fixture
def get_registered_user_with_empty_app_form(
    get_registered_user_with_app_form, context: BrowserContext, lang: str = "ru"
):
    api_client, user = get_registered_user_with_app_form
    set_browser_params(api_client, context, lang)
    return api_client, user


@pytest.fixture
def get_user_with_app_form_state(
    get_user_with_app_form_in_state,
    context: BrowserContext,
    lang: str,
):
    admin = AdminUser(url=conf.base_url)
    admin.set_admin_cookies(lang=lang)
    _, user = get_user_with_app_form_in_state
    set_browser_params(admin.api, context, lang, user)
    return user, admin.api


@pytest.fixture
def get_user_with_app_form_and_ord_filled(
    context: BrowserContext,
    lang: str,
    state: AppFormState,
    form_type: FormType,
    signup_site: Site,
):
    admin = AdminUser(url=conf.base_url)
    admin.set_admin_cookies(lang=lang)
    user = User.get_user_by_appform_state(
        state=state, form_type=form_type, is_ord_filled=True, signup_site=signup_site
    )
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    set_browser_params(admin.api, context, lang, user)
    return user, admin.api


@pytest.fixture
def get_registered_user_with_statistics(
    get_user_with_statistics, context: BrowserContext, lang: str = "ru"
):
    admin = AdminUser(url=conf.base_url)
    admin.set_admin_cookies(lang=lang)
    _, user = get_user_with_statistics
    set_browser_params(admin.api, context, lang, user)
    return admin.api, user


@pytest.fixture
def get_user_with_contract_and_app_form(
    get_user_with_processed_documents,
    context: BrowserContext,
    lang: str,
    appform_service: Service,
):
    api_client, user = get_user_with_processed_documents
    places_info = Places(
        api_client=api_client, fake_login=user.login
    ).get_places_info()[0]
    Programs(api_client=api_client, fake_login=user.login).connect_to_programs(
        services=[appform_service], place_id=places_info.id
    )
    f_process_moderation_and_review(
        api_client=api_client,
        services=[appform_service],
        user_login=user.login,
        places_info=places_info,
    )
    set_browser_params(api_client, context, lang)
    return user, api_client


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call) -> None:
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and call.excinfo:
        page = item.funcargs["page"]
        try:
            screenshot = page.screenshot(type="png")
        except playwright.sync_api.TimeoutError:
            screenshot = None
        if screenshot:
            allure.attach(
                screenshot,
                name=f"{item.nodeid}.png",
                attachment_type=allure.attachment_type.PNG,
            )
