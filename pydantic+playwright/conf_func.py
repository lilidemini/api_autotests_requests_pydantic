import allure

from common.assessor.helpers import Assessor
from common.common.api_client import ApiClient
from common.common.base_models import PassportUserStructure
from common.common.passport_client import PassportClient
from common.common.tus_client import TusClient
from common.places.helpers import Places
from common.places.models import (
    EmptyPlaceStructure,
    PlacesStructure,
)
from common.programs.helpers import Programs
from common.registration.helpers import (
    Registration,
    create_query,
)
from common.services.test_data import Service
from common.users.helpers import AdminUser
from config import conf


def f_get_client_with_new_user() -> tuple[ApiClient, PassportUserStructure]:
    user = TusClient().get_account()
    cookies = PassportClient().authorize(user=user).cookies
    url = conf.backend_url
    AdminUser(url=url).remove_user(user_name=user.login)
    return ApiClient(base_url=conf.base_url, cookie_jar=cookies), user


def f_get_registered_user(
    api_client: ApiClient, user: PassportUserStructure, **additional_params
) -> tuple[ApiClient, PassportUserStructure]:
    query = create_query(user=user, **additional_params)
    registration = Registration(api_client=api_client)
    registration.open_start_partner_form(
        referrer=additional_params.get("referrer", "new")
    )
    registration.create_new_account(query=query)
    return api_client, user


def f_get_user_with_app_form(
    api_client: ApiClient,
    user: PassportUserStructure,
    services: list[Service],
    **additional_params,
) -> tuple[ApiClient, PassportUserStructure]:
    api_client, user = f_get_registered_user(
        api_client=api_client, user=user, **additional_params
    )
    places = Places(api_client=api_client, fake_login=user.login)
    places.confirm_place()
    places_info = places.get_empty_places_info()[0]
    Programs(api_client=api_client, fake_login=user.login).connect_to_programs(
        services=services, place_id=places_info.id
    )
    f_process_moderation_and_review(
        api_client=api_client,
        services=services,
        user_login=user.login,
        places_info=places_info,
    )
    return api_client, user


def f_get_admin_with_fake_login(user: str, lang: str) -> ApiClient:
    admin = AdminUser(url=conf.base_url)
    admin.set_admin_cookies(lang=lang)
    with allure.step(f"Фейклогин под пользователем {user}"):
        admin.api.set_cookie(key="fakelogin", value=user)
    return admin.api


def f_process_moderation_and_review(
    api_client: ApiClient,
    services: list[Service],
    user_login: str,
    places_info: EmptyPlaceStructure | PlacesStructure,
):
    assessor = Assessor(api_client=api_client)
    for service in services:
        assessor.process_moderation(
            user_login=user_login, service=service, place_info=places_info
        )
    for service in services:
        assessor.check_review(place_name=places_info.link, service=service)
