from datetime import (
    datetime,
    timedelta,
)

import pytest

from common.common.db_client import DbClient
from common.pg_queries.queries import ContractsQueries
from common.services.test_data import Service
from common.users.db_actions import User
from psycopg2.extras import RealDictCursor


@pytest.fixture
def get_user_to_check_notifications(get_dev_client, service: Service):
    start_date = datetime.now() - timedelta(weeks=6)
    with DbClient(cursor_factory=RealDictCursor) as db:
        for user in User.get_users_with_contract(service):
            end_date_query = ContractsQueries.CONTRACT_DATES.get_query(
                login=user, service_id=service
            )
            contract_info = db.select_all(end_date_query)[0]
            if contract_info.get("start_date") <= start_date.date():
                return get_dev_client, user
    pytest.skip("Не найден подходящий пользователь")
