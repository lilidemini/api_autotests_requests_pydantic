import pytest

from common.assessor.helpers import Assessor
from common.common.base_enums import FeatureFlag
from common.common.db_client import DbClient
from common.common.roles import Role
from common.common.utills import format_place_name
from common.pg_queries.queries import (
    AssessorQueries,
    PlacesQueries,
)
from common.places.constants import PlaceStatus
from common.places.models import CheckOwnershipModel
from common.services.test_data import Service
from common.statistics.helpers.basic_stats import BasicStats
from common.users.db_actions import User
from common.users.helpers import AdminUser
from config import conf


@pytest.fixture
def get_registered_user_for_external(get_registered_user, role: Role):
    api_client, user = get_registered_user
    Assessor(api_client=api_client).add_role(role=role, login=user.login)
    return api_client, user


@pytest.fixture
def get_registered_user_with_app_form_for_external(
    get_registered_user_with_app_form, role: Role
):
    api_client, user = get_registered_user_with_app_form
    Assessor(api_client=api_client).add_role(role=role, login=user.login)
    return api_client, user


@pytest.fixture
def get_user_with_app_form_for_external(get_user_with_app_form_in_state, role: Role):
    api_client, login = get_user_with_app_form_in_state
    Assessor(api_client=api_client).add_role(role=role, login=login)
    return api_client, login


@pytest.fixture
def get_user_with_empty_app_form_for_external(get_user_with_empty_app_form, role: Role):
    api_client, login = get_user_with_empty_app_form
    Assessor(api_client=api_client).add_role(role=role, login=login)
    return api_client, login


@pytest.fixture
def get_user_with_empty_app_form_and_inn_mock_for_external(
    get_user_with_empty_app_form_and_inn_mock, role: Role
):
    api_client, login = get_user_with_empty_app_form_and_inn_mock
    Assessor(api_client=api_client).add_role(role=role, login=login)
    return api_client, login


@pytest.fixture
def get_user_by_place_status(
    get_dev_client, role: Role, service: Service, place_status: PlaceStatus
):
    user = User.get_user_by_place_status(place_status=place_status, service=service)
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    Assessor(api_client=get_dev_client).add_role(role=role, login=user)
    return get_dev_client, user


@pytest.fixture
def get_user_with_active_contract_for_external(
    get_user_with_active_contract, role: Role
):
    api_client, login = get_user_with_active_contract
    Assessor(api_client=api_client).add_role(role=role, login=login)
    return api_client, login


@pytest.fixture
def get_user_with_trial_for_external(get_dev_client, service: Service, role: Role):
    login = User.get_user_with_trial(services=[service])
    if not login:
        pytest.skip("Не найден подходящий пользователь")
    Assessor(api_client=get_dev_client).add_role(role=role, login=login)
    return get_dev_client, login


@pytest.fixture
def get_user_to_check_payment(get_dev_client, service: Service, role: Role):
    users = User.get_users_with_not_payed_acts(service=service)
    for user in users:
        wallet_data = BasicStats(
            api_client=get_dev_client, fake_login=user
        ).get_wallet_result()
        if wallet_data.value:
            Assessor(api_client=get_dev_client).add_role(role=role, login=user)
            return get_dev_client, user, wallet_data
    pytest.skip("Не найден подходящий пользователь")


@pytest.fixture
def remove_user_with_place(place: CheckOwnershipModel):
    with DbClient() as db:
        login = db.get_first_value(
            query=PlacesQueries.PLACE_OWNER.get_query(
                place_name=format_place_name(name=place.link)
            )
        )
    if login:
        AdminUser(url=conf.backend_url).remove_user(user_name=login)


@pytest.fixture
def turn_on_sync_ownership():
    with DbClient() as db:
        db.cursor.execute(
            query=AssessorQueries.TURN_ON_FEATURE_FLAG.get_query(
                flag=FeatureFlag.SYNC_OWNERSHIP.value
            )
        )


@pytest.fixture
def role():
    return Role.VIEWER_MARKET
