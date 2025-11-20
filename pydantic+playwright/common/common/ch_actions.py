from datetime import (
    datetime,
    timedelta,
)

from clickhouse_driver.dbapi.extras import DictCursor
from common.ch_queries.queries import StatisticsQueries
from common.common.ch_client import CHClient
from common.core.clids.test_data import ClidType
from common.statistics.test_data.tables import DETAILS_TABLE_MAPPING
from common.users.db_actions import User

TOO_BIG_COLUMNS = ("partner_reward", "turnover", "count_1", "count_2")


def get_str_ch_columns(ch_fields) -> tuple[str, str]:
    columns = ", ".join(
        [
            column
            if column not in TOO_BIG_COLUMNS
            else f"CAST (Sum({column}) AS Decimal64(10)) as {column}"
            for column in ch_fields
        ]
    )
    pure_columns = ", ".join(
        [column for column in ch_fields if column not in TOO_BIG_COLUMNS]
    )
    return columns, pure_columns


def get_type_stat_format(ch_type_stat):
    return (
        f"type_stat IN ({', '.join(str(ts.value) for ts in ch_type_stat)})"
        if isinstance(ch_type_stat, list)
        else f"type_stat={ch_type_stat}"
    )


def get_additional_filters(**filters):
    return " and " + " and ".join(
        [
            f"{k} {v[0]} {v[1]}" if v[0].upper() != "IN" else f"{k} {v[0]} ({v[1]})"
            for k, v in filters.items()
        ]
    )


def get_ch_data(
    user: User,
    columns: str,
    type_stats: list,
    period_in_days: int,
    service_id: int,
    clid_type: ClidType = None,
):
    with CHClient(cursor_factory=DictCursor) as ch_db:
        columns, pure_columns = get_str_ch_columns(ch_fields=columns)
        return ch_db.select_all(
            query=StatisticsQueries.PARTNER_REWARD.get_query(
                columns=columns,
                clids=user.get_user_clids_by_service(service_id=service_id),
                date_from=(
                    datetime.now() - timedelta(days=period_in_days - 1)
                ).strftime("%Y-%m-%d"),
                date_to=datetime.now().strftime("%Y-%m-%d"),
                types_stat=type_stats,
                pure_columns=pure_columns,
                additional_params=f"and dg.clid_type_id = {clid_type.value}"
                if clid_type
                else "",
            )
        )


def get_orders_info_from_ch(
    user: User, service_id: int, period_in_days: int, table_name: str, types_stat: list
):
    with CHClient() as ch_db:
        pages_id = ch_db.get_list(
            query=StatisticsQueries.PAGE_ID.get_query(
                clids=user.get_user_clids_by_service(service_id=service_id),
                date_from=(
                    datetime.now() - timedelta(days=period_in_days - 1)
                ).strftime("%Y-%m-%d"),
                date_to=datetime.now().strftime("%Y-%m-%d"),
            )
        )
    query_type = (
        StatisticsQueries.MARKET_ORDERS
        if service_id == 1
        else StatisticsQueries.TRAVEL_ORDERS
    )
    with CHClient(cursor_factory=DictCursor) as ch_db:
        return ch_db.select_all(
            query=query_type.get_query(
                page_ids=pages_id,
                table_name=DETAILS_TABLE_MAPPING.get(table_name),
                types_stat=types_stat,
            )
        )


def get_order_data_from_ch(table_name: str, order_id: int, param: str = "order_id"):
    with CHClient(cursor_factory=DictCursor) as ch_db:
        return ch_db.select_all(
            query=StatisticsQueries.MARKET_ORDER_DATA.get_query(
                table_name=DETAILS_TABLE_MAPPING.get(table_name),
                param=param,
                order_id=order_id,
            )
        )


def get_order_items_cost_from_ch(order_id: int):
    with CHClient(cursor_factory=DictCursor) as ch_db:
        return ch_db.select_all(
            query=StatisticsQueries.ORDER_ITEMS_COST.get_query(order_id=order_id)
        )


def get_page_contracts(page_id: int):
    with CHClient(cursor_factory=DictCursor) as ch_db:
        return ch_db.select_all(
            query=StatisticsQueries.PAGE_CONTRACTS.get_query(page_id=page_id)
        )
