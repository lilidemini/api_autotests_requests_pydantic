import allure

from common.common.base_models import (
    BankInfo,
    PlaceStatuses,
)
from common.common.db_client import DbClient
from common.pg_queries.queries import (
    AssessorQueries,
    ContractsQueries,
    PlacesQueries,
)
from common.services.test_data import Service
from psycopg2.extras import RealDictCursor


@allure.step("Получение информации о банке из БД")
def get_bank_info_from_db(bank_id: str) -> BankInfo:
    with DbClient(cursor_factory=RealDictCursor) as db:
        result = db.select_all(
            query=ContractsQueries.BANK_INFO.get_query(bank_id=bank_id)
        )[0]
        return BankInfo(**result)


@allure.step("Получение айдишника пользователя")
def get_user_id(login: str) -> int:
    with DbClient() as db:
        return db.get_first_value(query=AssessorQueries.USER_ID.get_query(login=login))


@allure.step("Получение статусов площадки")
def get_place_statuses(place_id: int, service: Service) -> PlaceStatuses:
    with DbClient(cursor_factory=RealDictCursor) as db:
        result = db.select_all(
            query=PlacesQueries.STATUSES.get_query(
                place_id=place_id, service_id=service
            )
        )[0]
    return PlaceStatuses(**result)


@allure.step("Получение аудитории площадки")
def get_place_unique_visitors(place_id: int, service: Service) -> str:
    with DbClient() as db:
        return db.get_first_value(
            query=PlacesQueries.UNIQUE_VISITORS.get_query(
                place_id=place_id, service_id=service
            )
        )
