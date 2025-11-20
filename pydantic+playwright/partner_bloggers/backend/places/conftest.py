import pytest

from common.common.db_client import DbClient
from common.common.utills import format_place_name
from common.pg_queries.queries import PlacesQueries
from common.registration.models import TypePlace
from common.services.test_data import Service
from common.users.db_actions import PartnerBloggersUser
from common.users.helpers import AdminUser
from config import conf


@pytest.fixture
def get_pb_user_with_not_moderated_place(
    get_dev_client, type_place: TypePlace, service: Service
):
    user_with_with_not_moderated_place = (
        PartnerBloggersUser.get_pb_user_with_not_moderated_place(
            type_place=type_place, service=service
        )
    )
    if not user_with_with_not_moderated_place:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, *user_with_with_not_moderated_place


@pytest.fixture
def remove_user_with_place(additional_params: dict):
    query = PlacesQueries.PLACE_OWNER.get_query(
        place_name=format_place_name(name=additional_params["link"])
    )
    with DbClient() as db:
        login = db.get_first_value(query=query)
    if login:
        AdminUser(url=conf.backend_url).remove_user(user_name=login)
