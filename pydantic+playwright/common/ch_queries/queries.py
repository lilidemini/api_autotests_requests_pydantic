from enum import Enum
from pathlib import Path


class BaseQuery(Enum):
    __ALIAS__: str = ""

    def get_query(self, **kwargs) -> str:
        return _read_query_from_file(Path(self.__ALIAS__) / self.value, **kwargs)


class StatisticsQueries(BaseQuery):
    __ALIAS__ = "statistics"
    PARTNER_REWARD = "get_partner_reward.sql"
    PARTNER_REWARD_WO_GROUP_BY = "get_partner_reward_wo_group_by.sql"
    MARKET_ORDERS = "get_market_orders.sql"
    MARKET_ORDER_DATA = "get_market_order_data.sql"
    TRAVEL_ORDERS = "get_travel_orders.sql"
    ORDER_ITEMS_COST = "get_order_items_cost.sql"
    PAGE_ID = "get_page_id.sql"
    PAGE_CONTRACTS = "get_page_contracts.sql"


def _read_query_from_file(path: str, **kwargs) -> str:
    with Path(Path(__file__).parent / path).open() as file:
        return file.read().format(**kwargs)
