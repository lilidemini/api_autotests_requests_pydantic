import allure
import playwright
import pytest

from common.common.api_client import ApiClient
from common.common.base_models import PassportUserStructure
from common.frontend.conf_func import set_browser_params
from common.places.helpers import Places
from common.places.models import (
    EmptyPlaceStructure,
    PlacesStructure,
)
from common.registration.models import (
    ServiceSelfBranch,
    TypePlace,
)
from common.services.test_data import Service
from common.users.db_actions import PartnerBloggersUser
from conf_func import f_get_registered_user
from partner_bloggers.backend.posts.constants import PostStatus
from playwright.sync_api import (
    BrowserContext,
    Page,
)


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


@pytest.fixture
def lang():
    return "ru"


@pytest.fixture
@allure.step("Получение пользователя с подтвержденной площадкой в Дистрибуции")
def get_pb_user_with_di_confirmed_place(
    get_di_user_with_confirmed_place,
    context: BrowserContext,
    page: Page,
    lang: str,
    additional_params,
) -> tuple[EmptyPlaceStructure, PassportUserStructure, ApiClient]:
    api_client, user, _ = get_di_user_with_confirmed_place

    additional_params = additional_params | dict(referrer=ServiceSelfBranch.CPA.value)
    api_client, user = f_get_registered_user(
        api_client=api_client, user=user, **additional_params
    )
    set_browser_params(api_client, context, lang)
    places = Places(api_client=api_client, fake_login=user.login)
    pb_place = places.get_empty_places_info()[-1]
    places.delete_place(place_id=pb_place.id)
    return places.get_empty_places_info()[0], user, api_client


@pytest.fixture
def get_authorize_user_with_confirmed_place(
    get_authorize_user: tuple[PassportUserStructure, ApiClient]
) -> tuple[PlacesStructure, PassportUserStructure, ApiClient]:
    user, api_client = get_authorize_user
    places = Places(api_client=api_client, fake_login=user.login)
    places.confirm_place()
    return places.get_places_info()[0], user, api_client


@pytest.fixture
def get_authorized_user_without_place(
    get_authorize_user: tuple[PassportUserStructure, ApiClient]
) -> tuple[PassportUserStructure, ApiClient]:
    user, api_client = get_authorize_user
    places = Places(api_client=api_client, fake_login=user.login)
    pb_place = places.get_empty_places_info()[0]
    places.delete_place(place_id=pb_place.id)
    return user, api_client


@pytest.fixture
def get_authorize_user_with_approved_place(
    get_user_with_approved_place: tuple[ApiClient, PassportUserStructure],
    context: BrowserContext,
    lang: str,
) -> tuple[PlacesStructure, PassportUserStructure, ApiClient]:
    api_client, user = get_user_with_approved_place
    set_browser_params(api_client, context, lang)
    places = Places(api_client=api_client, fake_login=user.login)
    return places.get_places_info()[0], user, api_client


@pytest.fixture
def get_authorize_user_with_posts(
    get_user_with_post,
    context: BrowserContext,
    lang: str,
) -> tuple[str, ApiClient]:
    api_client, login, _ = get_user_with_post
    set_browser_params(api_client, context, lang, login)
    return login, api_client


@pytest.fixture
def get_authorize_user_without_posts(
    get_admin_client,
    context: BrowserContext,
    lang: str,
) -> tuple[str, ApiClient]:
    login = PartnerBloggersUser.get_user_without_post(service=Service.CPA)
    if not login:
        pytest.skip("Не найден подходящий пользователь")
    set_browser_params(get_admin_client, context, lang)
    return login, get_admin_client


@pytest.fixture
def get_authorize_user_without_rejected_posts(
    get_admin_client,
    context: BrowserContext,
    lang: str,
    post_status: PostStatus,
    type_place: TypePlace,
) -> tuple[str, ApiClient]:
    login = PartnerBloggersUser.get_user_without_rejected_post(
        service=Service.CPA, post_status=post_status, type_place=type_place
    )
    if not login:
        pytest.skip("Не найден подходящий пользователь")
    set_browser_params(get_admin_client, context, lang, login)
    return login, get_admin_client
