from enum import Enum

from common.common.db_client import DbClient
from common.common.waiters import wait_for
from common.pg_queries.queries import (
    CommonQueries,
    UserSelectionQueries,
)


class CacheType(Enum):
    WALLET = 8


def invalidate_cache(login: str, cache_type: CacheType):
    with DbClient() as db:
        user_id = db.get_first_value(
            query=UserSelectionQueries.USER_ID.get_query(login=login)
        )
        db.cursor.execute(
            query=CommonQueries.INVALIDATE_CACHE.get_query(
                user_id=user_id, type=cache_type.value
            )
        )
    wait_for_cache_invalidated()


def wait_for_cache_invalidated():
    with DbClient() as db:
        wait_for(
            lambda: not db.select_all(
                query=CommonQueries.GET_INVALIDATE_CACHE.get_query()
            ),
            timeout=30,
        )


def add_info_into_inn_mock(passport: str, inn: str):
    """Добавление ИНН в мок для обхода падений на api-fns"""
    with DbClient() as db:
        db.cursor.execute(
            query=CommonQueries.INN_MOCK.get_query(passport=passport, inn=inn)
        )


def add_info_into_inn_valid_rule(inn: str):
    """Добавления ИНН в список для обходи уникальности"""
    with DbClient() as db:
        db.cursor.execute(query=CommonQueries.INN_VALID_RULE.get_query(inn=inn))
