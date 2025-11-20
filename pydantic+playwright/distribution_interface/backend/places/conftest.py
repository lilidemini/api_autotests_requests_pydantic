import pytest

from common.common.db_client import DbClient
from common.common.utills import format_place_name
from common.pg_queries.queries import PlacesQueries
from common.places.helpers import Places


@pytest.fixture
def delete_place(get_dev_client, additional_params):
    link = additional_params.get("link")
    with DbClient() as db:
        login = db.get_first_value(
            query=PlacesQueries.PLACE_OWNER.get_query(
                place_name=format_place_name(name=link)
            )
        )
        place_id = db.get_first_value(
            query=PlacesQueries.PLACE_ID_BY_OWNER.get_query(login=login)
        )
    if place_id:
        Places(api_client=get_dev_client, fake_login=login).delete_place(
            place_id=place_id
        )
