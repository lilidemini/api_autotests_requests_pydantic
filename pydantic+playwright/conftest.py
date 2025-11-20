import re

from datetime import (
    datetime,
    timedelta,
)

import allure
import pytest

from _pytest.config.argparsing import Parser
from _pytest.fixtures import SubRequest
from common.appform.constants import LegalForm
from common.appform.helpers import (
    AppForm,
    AppFormBackend,
)
from common.appform.test_data.form_types_data import FormTypesData
from common.appform.test_data.states import AppFormState
from common.assessor.helpers import Assessor
from common.assessor.test_data import FormTypeLabel
from common.common.api_client import ApiClient
from common.common.base_enums import (
    Environment,
    FormType,
    Platform,
    Site,
    UrlPath,
)
from common.common.base_models import PassportUserStructure
from common.common.db_client import DbClient
from common.common.db_utils_actions import add_info_into_inn_valid_rule
from common.common.passport_client import PassportClient
from common.common.roles import Role
from common.common.tus_client import TusClient
from common.contract.test_data import (
    ContractsStatus,
    Residency,
)
from common.frontend.conf_func import set_browser_params
from common.pg_queries.queries import AssessorQueries
from common.places.helpers import Places
from common.programs.helpers import Programs
from common.services.test_data import Service
from common.statistics.helpers.basic_stats import BasicStats
from common.statistics.helpers.ready_reports import ReadyReports
from common.statistics.test_data.tables import DEFAULT_TIME_PERIOD
from common.users.db_actions import (
    APPFORM_USERS_BLACKLIST,
    NON_RESIDENT_INVITED_USER,
    User,
)
from common.users.helpers import AdminUser
from common.users.test_data import get_read_only_user
from conf_func import (
    f_get_admin_with_fake_login,
    f_get_client_with_new_user,
    f_get_registered_user,
    f_get_user_with_app_form,
    f_process_moderation_and_review,
)
from config import conf
from playwright.sync_api import (
    BrowserContext,
    Page,
)


def pytest_addoption(parser: Parser) -> None:
    parser.addoption(
        "--base_url",
        action="store",
        help="product application url",
    )
    parser.addoption(
        "--backend_url",
        action="store",
        help="product backend url",
    )


def pytest_collection_modifyitems(
    config: pytest.Config, items: list[pytest.Function]
) -> None:
    """Проставление домен марок в рантайме для всех тестов"""
    skipped_items = []
    selected_items = []
    for item in items:
        path_steps = item.fspath.dirname.split(item.fspath.sep)
        suite = path_steps[-1]
        item.add_marker(allure.suite(suite))
        item.add_marker(suite)
        item.add_marker(path_steps[path_steps.index("qa") + 1])
        item.add_marker(path_steps[path_steps.index("qa") + 2])
        if "frontend" in path_steps:
            item.add_marker(re.sub(r"(test_check_|\.py)", "", item.parent.name))
        if any(mark.name in ("skip", "promo") for mark in item.own_markers):
            skipped_items.append(item)
        else:
            selected_items.append(item)
    config.hook.pytest_deselected(items=skipped_items)
    items[:] = selected_items


@pytest.fixture(scope="session", autouse=True)
def extra_params(request: SubRequest) -> None:
    base_url = request.config.getoption("base_url")
    backend_url = request.config.getoption("backend_url")

    conf.base_url = base_url or conf.base_url
    conf.backend_url = backend_url or conf.backend_url
    conf.environ = conf.current_env
    conf.is_dev = conf.environ in (
        Environment.dev_di,
        Environment.dev_pb,
        Environment.beta_di,
        Environment.beta_pb,
    )
    conf.is_ts = conf.environ in (Environment.test_di, Environment.test_pb)
    conf.is_pb = UrlPath.PARTNER_BLOGGERS in conf.base_url


@pytest.fixture(scope="session")
def get_client_with_new_user_s() -> tuple[ApiClient, PassportUserStructure]:
    api, user = f_get_client_with_new_user()
    yield api, user
    TusClient().unlock_account(uid=user.uid)


@pytest.fixture
def platform():
    return Platform.DESKTOP


@pytest.fixture
def browser_context_args(browser_context_args, playwright, platform: Platform):
    browser_context_args = {
        **browser_context_args,
        "base_url": conf.base_url,
        "ignore_https_errors": True,
    }
    if platform == Platform.MOBILE:
        browser_context_args.update(**playwright.devices["iPhone 15"])
    return browser_context_args


@pytest.fixture
def get_client_with_new_user() -> tuple[ApiClient, PassportUserStructure]:
    api, user = f_get_client_with_new_user()
    yield api, user
    TusClient().unlock_account(uid=user.uid)


@pytest.fixture
def get_pure_api_client() -> ApiClient:
    return ApiClient(base_url=conf.base_url)


@pytest.fixture
def get_dev_client() -> ApiClient:
    return ApiClient(base_url=conf.backend_url)


@pytest.fixture
def get_active_di_users(get_dev_client, users_count: int):
    users = User.get_active_di_users(users_count=users_count)
    if not users:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, users


@pytest.fixture
def get_registered_user(
    get_client_with_new_user, additional_params
) -> tuple[ApiClient, PassportUserStructure]:
    api_client, user = get_client_with_new_user
    return f_get_registered_user(api_client=api_client, user=user, **additional_params)


@pytest.fixture
def get_registered_user_with_app_form(
    turn_on_moderation, get_client_with_new_user, services, additional_params
) -> tuple[ApiClient, PassportUserStructure]:
    api_client, user = get_client_with_new_user
    return f_get_user_with_app_form(
        api_client=api_client, user=user, services=services, **additional_params
    )


@pytest.fixture
def legal_form():
    return None


@pytest.fixture
def signup_site():
    return Site.DI


@pytest.fixture
def get_user_with_app_form_in_state(
    get_dev_client,
    state: AppFormState,
    form_type: FormType,
    legal_form: LegalForm,
    signup_site: Site,
):
    user = User.get_user_by_appform_state(
        state=state, form_type=form_type, legal_form=legal_form, signup_site=signup_site
    )
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, user


@pytest.fixture
def get_user_with_empty_app_form(
    get_dev_client, services: list[Service] | Service
) -> tuple[ApiClient, str]:
    login = User.get_user_by_empty_app_form(
        services=services if isinstance(services, list) else [services]
    )
    if not login:
        pytest.skip("Не найден подходящий пользователь")
    yield get_dev_client, login
    APPFORM_USERS_BLACKLIST.remove(login)


@pytest.fixture
def get_user_with_empty_app_form_and_inn_mock(get_user_with_empty_app_form, test_user):
    api_client, login = get_user_with_empty_app_form
    add_info_into_inn_valid_rule(inn=test_user.INN)
    return api_client, login


# use only in read only mode
@pytest.fixture
def get_client_with_secret_user(
    secret_user: dict[str, str]
) -> tuple[ApiClient, PassportUserStructure]:
    secret_user = {
        "pdd": conf.users.pdd,
        "administrator": conf.users.administrator,
        "market_manager": conf.users.market_manager,
    }[secret_user]
    user = get_read_only_user(secret_user)
    cookies = PassportClient().authorize(user=user).cookies
    return ApiClient(base_url=conf.base_url, cookie_jar=cookies), user


@pytest.fixture
@allure.title("Получение пользователя с созданными креативами")
def get_user_with_creatives(get_dev_client):
    user = User.get_user_with_creatives()
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, user


@pytest.fixture
@allure.title("Получение пользователя с подключенными программами")
def get_user_with_connected_program(get_user_with_confirmed_place, service):
    api_client, user = get_user_with_confirmed_place
    place_id = (
        Places(api_client=api_client, fake_login=user.login)
        .get_empty_places_info()[0]
        .id
    )
    Programs(api_client=api_client, fake_login=user.login).connect_to_programs(
        services=[service], place_id=place_id
    )
    return api_client, user


@pytest.fixture
@allure.title("Получение пользователя с триальным периодом")
def get_user_with_trial(get_dev_client, service: Service):
    login = User.get_user_with_trial(services=[service])
    if not login:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, login


@pytest.fixture
@allure.title("Получение пользователя с триальным периодом и заполненной анкетой")
def get_user_with_trial_and_appform(get_user_with_trial, form_type: FormTypeLabel):
    api_client, login = get_user_with_trial
    Assessor(api_client=api_client).fill_signup_form(
        user_login=login, form_type=form_type
    )
    return api_client, login


@pytest.fixture
@allure.title("Получение пользователя с расторгнутым договором")
def get_user_with_terminated_contract(service: Service):
    login = User.get_user_with_terminated_contract(service=service)
    if not login:
        pytest.skip("Не найден подходящий пользователь")
    return login


@pytest.fixture
def get_user_with_contract(get_dev_client, service: Service, status: ContractsStatus):
    user = (
        User.get_user_with_active_contract(service=service)
        if status == ContractsStatus.ACTIVE
        else User.get_user_with_terminated_contract(service=service)
    )
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, user


@pytest.fixture
def get_user_with_active_contract(get_dev_client, service: Service):
    user = User.get_user_with_active_contracts(services=[service])
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, user


@pytest.fixture
def get_user_with_active_contracts(get_dev_client, services: list[Service]):
    user = User.get_user_with_active_contracts(services=services)
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, user


@pytest.fixture
def get_invited_user_with_contract(
    get_dev_client, residency: Residency, contracts_number: int = 1
):
    user = (
        User.get_invited_user_with_contracts(contracts_number=contracts_number)
        if residency == Residency.RESIDENT
        else User.get_user_by_id(user_id=NON_RESIDENT_INVITED_USER)
    )
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, user


@pytest.fixture(scope="session")
def get_partner_with_active_contracts(
    services: list[Service], lang: str = "ru"
) -> ApiClient:
    user = User.get_user_with_active_contracts(services=services)
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return f_get_admin_with_fake_login(user=user, lang=lang)


@pytest.fixture
def get_user_with_processed_documents(
    get_user_with_confirmed_place, service, form_type: FormTypeLabel | FormTypesData
):
    api_client, user = get_user_with_confirmed_place
    places_info = Places(
        api_client=api_client, fake_login=user.login
    ).get_empty_places_info()[0]
    Programs(api_client=api_client, fake_login=user.login).connect_to_programs(
        services=[service], place_id=places_info.id
    )
    f_process_moderation_and_review(
        api_client=api_client,
        services=[service],
        user_login=user.login,
        places_info=places_info,
    )
    assessor = Assessor(api_client=api_client)
    if isinstance(form_type, FormTypeLabel):
        assessor.fill_signup_form(user_login=user.login, form_type=form_type)
    else:
        AppFormBackend(api_client=api_client, fake_login=user.login).fill_appform(
            form_type=form_type
        )
    AppForm(api_client=api_client).submit_programs(programs=[service])
    api_client.base_url = conf.backend_url
    assessor.process_documents(user_login=user.login)
    return api_client, user


@pytest.fixture
def get_user_with_rejected_place(get_dev_client, service: Service):
    user = User.get_user_with_rejected_place(service=service)
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, user


@pytest.fixture(scope="session")
def turn_on_moderation():
    with DbClient() as db:
        moderation_info = db.get_first_value(
            query=AssessorQueries.NEW_MODERATION.get_query()
        )
        if not moderation_info:
            db.cursor.execute(query=AssessorQueries.INSERT_NEW_MODERATION.get_query())


@pytest.fixture(scope="session")
def get_admin_client(lang: str = "ru") -> ApiClient:
    admin = AdminUser(url=conf.base_url)
    admin.set_admin_cookies(lang=lang)
    return admin.api


@pytest.fixture(scope="session")
def get_manager_client(role: Role, lang: str = "ru") -> ApiClient:
    user = User.get_manager_by_role(role=role)
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return f_get_admin_with_fake_login(user=user, lang=lang)


@pytest.fixture
@allure.title("Получение пользователя с подтвержденной площадкой")
def get_user_with_confirmed_place(get_registered_user):
    api_client, user = get_registered_user
    Places(api_client=api_client, fake_login=user.login).confirm_place()
    return api_client, user


@pytest.fixture
def get_user_with_statistics(get_dev_client, test_data):
    user_found = False
    retries = 3
    basic_stats = BasicStats(
        api_client=get_dev_client, fake_login=conf.users.administrator.login
    )
    while not user_found and retries:
        login = basic_stats.get_user_with_statistics(
            data_from=(
                datetime.now() - timedelta(days=DEFAULT_TIME_PERIOD - 1)
            ).strftime("%Y.%m.%d"),
            data_to=datetime.now().strftime("%Y.%m.%d"),
            test_data=test_data.value,
        )
        user_found = ReadyReports(
            api_client=get_dev_client, fake_login=login
        ).get_tabs_with_slug(test_data.value.slug)
        retries -= 1
    if not user_found:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, login


@pytest.fixture
def get_authorize_user(
    get_registered_user, context: BrowserContext, page: Page, lang: str
):
    api_client, user = get_registered_user
    set_browser_params(api_client, context, lang)
    return user, api_client


@pytest.fixture
def get_authorize_user_with_added_place(
    get_authorize_user: tuple[PassportUserStructure, ApiClient],
):
    user, api_client = get_authorize_user
    places = Places(api_client=api_client, fake_login=user.login)
    return places.get_empty_places_info()[0], user, api_client


@pytest.fixture
def get_empty_user(
    get_client_with_new_user,
    context: BrowserContext,
    page: Page,
    service: Service,
    lang: str,
):
    api_client, _ = get_client_with_new_user
    set_browser_params(api_client, context, lang)
    page.service = service
