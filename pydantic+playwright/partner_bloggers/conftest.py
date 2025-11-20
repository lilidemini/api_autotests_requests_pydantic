import allure
import pytest

from common.assessor.helpers import Assessor
from common.assessor.test_data import FormTypeLabel
from common.common.api_client import ApiClient
from common.common.base_models import PassportUserStructure
from common.places.helpers import Places
from common.registration.helpers import create_query
from common.registration.models import (
    RegistrationQuery,
    TypePlace,
)
from common.services.test_data import Service
from common.users.db_actions import User
from conf_func import f_process_moderation_and_review
from config import conf
from partner_bloggers.backend.posts.constants import (
    PostStatus,
    ScenarioType,
)
from partner_bloggers.backend.registration.helpers import PartnerBloggersRegistration
from partner_bloggers.backend.registration.utils import switch_to_distribution_env

from distribution_interface.backend.appform.helpers import AppForm


@pytest.fixture
def get_user_with_processed_documents(get_registered_user, service: Service):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    places_info = places.get_empty_places_info()[0]
    places.confirm_place()
    f_process_moderation_and_review(
        api_client=api_client,
        services=[service],
        user_login=user.login,
        places_info=places_info,
    )
    assessor = Assessor(api_client=api_client)
    assessor.fill_signup_form(user_login=user.login, form_type=FormTypeLabel.OFFER)
    AppForm(api_client=api_client).submit_programs(programs=[service])
    api_client.base_url = conf.backend_url
    assessor.process_documents(user_login=user.login)
    return api_client, user


@pytest.fixture
def get_user_with_approved_place(get_user_with_confirmed_place):
    api_client, user = get_user_with_confirmed_place
    places = Places(api_client=api_client, fake_login=user.login)
    places_info = places.get_places_info()[0]
    f_process_moderation_and_review(
        api_client=api_client,
        services=[Service.CPA],
        user_login=user.login,
        places_info=places_info,
    )
    return api_client, user


@pytest.fixture
@allure.step("Получение пользователя, зарегистрированного в Дистрибуции")
def get_di_registered_user(
    get_client_with_new_user, additional_params
) -> tuple[ApiClient, PassportUserStructure, RegistrationQuery]:
    api_client, user = get_client_with_new_user
    with switch_to_distribution_env():
        api_client.base_url = conf.base_url
        query = create_query(user=user, **additional_params)
        registration = PartnerBloggersRegistration(api_client=api_client)
        registration.open_start_partner_form(
            referrer=additional_params.get("referrer", "new")
        )
        registration.create_new_account(query=query)
    api_client.base_url = conf.base_url
    return api_client, user, query


@pytest.fixture
@allure.step("Получение пользователя с подтвержденной площадкой в Дистрибуции")
def get_di_user_with_confirmed_place(
    get_di_registered_user,
) -> tuple[ApiClient, PassportUserStructure, RegistrationQuery]:
    api_client, user, query = get_di_registered_user
    with switch_to_distribution_env():
        places = Places(api_client=api_client, fake_login=user.login)
        places.confirm_place()
    api_client.base_url = conf.base_url
    return api_client, user, query


@pytest.fixture
def get_user_with_post(
    get_admin_client,
    type_place: TypePlace,
    post_status: PostStatus,
    scenario_type: ScenarioType,
):
    user_with_post = User.get_user_with_post(
        post_status=post_status,
        scenario_type=scenario_type,
        type_place=type_place,
        service=Service.CPA,
    )
    if not user_with_post:
        pytest.skip("Не найден подходящий пользователь")
    return get_admin_client, *user_with_post
