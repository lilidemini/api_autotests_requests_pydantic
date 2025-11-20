import random

from datetime import datetime
from enum import Enum
from typing import Any

import allure
import pytest

from common.common.api_client import ApiClient
from common.common.db_client import DbClient
from common.common.roles import Role
from common.common.utills import (
    flat_list,
    format_number_to_str,
    round_decimal,
)
from common.pg_queries.queries import ActsQueries
from common.services.test_data import Service
from common.statistics.helpers.ready_reports import ReadyReports
from common.statistics.models import (
    BlocksModel,
    BlockWithHashModel,
    FiltersResponse,
    GraphData,
    GraphResponse,
    OrderData,
    OrderResponse,
    RowModel,
    StatisticsTestData,
    TableData,
    TableResponse,
    WalletData,
    WalletResponse,
)
from common.statistics.test_data.filters_tabs import ExpectedFilters
from common.statistics.test_data.tables import (
    CURRENCY,
    CURRENCY_BY_LABEL,
    DEFAULT_CURRENCY,
    MONTH_TIME_PERIOD,
    TABLE_CHART_MAPPING,
)
from common.statistics.utils import (
    convert_reward_to_float,
    set_financial_filters,
    set_fixed_period_filter,
)
from common.users.db_actions import (
    ACTIVE_USER_STATUS,
    User,
)
from common.users.test_data import get_fake_login_user
from config import conf


class BasicStatsEndpoints(Enum):
    TABLE = "/basic_stats/table_data/{hash}/table/"
    FINANCIAL_TABLE = "/basic_stats/table_data/financial_table/"
    GRAPH = "/basic_stats/graph_data/{hash}/graph/"
    CONSTRUCTOR_TABLE = "/basic_stats/table_data/constructor_table/"
    CONSTRUCTOR_FILTERS = "/api/v2/constructor_filters/constructor/"
    ORDERS_DATA = "/basic_stats/orders_data/{service_name}/"
    GET_WALLET = "/basic_stats/wallets/"


class BasicStats:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str,
        lang: str | None = None,
        ready_reports: ReadyReports | None = None,
    ) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.lang = lang or "RU"
        self.fake_login = fake_login
        self.ready_reports = ready_reports
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.title("Получение данных кошелька")
    def get_wallet_result(self) -> WalletData:
        return WalletResponse(
            **self.api.get(
                path=BasicStatsEndpoints.GET_WALLET.value,
                headers=self.api.get_headers,
                additional_params=self.additional_params,
            ).json()
        ).data[0]

    @allure.title("Получение значения кошелька")
    def get_wallet_value(self) -> str:
        value = self.get_wallet_result()
        amount = format_number_to_str(round_decimal(value.value))
        return f"{amount} {CURRENCY_BY_LABEL.get(value.currency)}"

    @allure.step("Получение таблицы статистики")
    def get_table(
        self, _hash: str, filters: list[BlocksModel], period_in_days: int | str | None
    ) -> TableData | None:
        if period_in_days:
            set_fixed_period_filter(filters, period_in_days)
        return TableResponse(
            **self.api.post(
                path=BasicStatsEndpoints.TABLE.value.format(hash=_hash),
                headers=self.get_headers,
                additional_params=self.additional_params,
                json={"blocks": [filters[0].dict()]},
            ).json()
        ).data

    @allure.step("Получение графика статистики")
    def get_graph(
        self,
        table: BlockWithHashModel,
        charts: list[BlockWithHashModel],
        filters: list,
        period_in_days: int,
    ) -> GraphData:
        graph = next(
            chart
            for chart in charts
            if chart.preset_slug == TABLE_CHART_MAPPING.get(table.preset_slug)
        )
        set_fixed_period_filter(filters, period_in_days)
        return GraphResponse(
            **self.api.post(
                path=BasicStatsEndpoints.GRAPH.value.format(hash=graph.hash),
                headers=self.get_headers,
                additional_params=self.additional_params,
                json={"blocks": [filters[0].dict()]},
            ).json()
        ).data

    @allure.step("Получение пользователя с нужными данными в статистике")
    def get_user_with_statistics(
        self, data_from: str, data_to: str, test_data: StatisticsTestData
    ) -> str:
        users = [
            row[0].default_field_user_login
            for row in self.get_financial_table(data_from, data_to, test_data).rows
        ]
        users_with_role = [
            user
            for user in users
            if User.check_user_has_role(
                login=user, role=Role.SYSTEM_AUTODISTRIBUTION_PARTNER
            )
            and User.get_user_status(login=user) == ACTIVE_USER_STATUS
            and User.get_contracts_info(login=user)
        ]
        if not users_with_role:
            pytest.skip("Не найден подходящий пользователь")
        return random.choice(users_with_role)

    @allure.step("Получение таблицы с вознаграждениями пользователя за период")
    def get_financial_table(
        self, data_from: str, data_to: str, test_data: StatisticsTestData
    ) -> TableData:
        data = FiltersResponse(
            **self.api.get(
                path=BasicStatsEndpoints.CONSTRUCTOR_FILTERS.value,
                additional_params=self.additional_params,
            ).json()
        ).data
        set_financial_filters(data.blocks, data_from, data_to, test_data)
        return TableResponse(
            **self.api.post(
                path=BasicStatsEndpoints.CONSTRUCTOR_TABLE.value,
                headers=self.get_headers,
                additional_params=self.additional_params,
                json={"blocks": data.dict()["blocks"]},
            ).json()
        ).data

    @allure.step("Получение таблицы с актами пользователя за период")
    def get_financial_act_table(
        self, contract: str, start_date: datetime
    ) -> list[RowModel]:
        filters = self.ready_reports.get_financial_filters()
        self._set_filter_value(
            filters,
            filter_name="period",
            value=f"{start_date.strftime('%Y.%m.%d')}–{datetime.now().strftime('%Y.%m.%d')}",
        )
        self._set_filter_value(
            filters, filter_name="default_field_external_id_parent", value=contract
        )
        rows = TableResponse(
            **self.api.post(
                path=BasicStatsEndpoints.FINANCIAL_TABLE.value,
                headers=self.get_headers,
                additional_params=self.additional_params,
                json={"blocks": [filters[0].dict()]},
            ).json()
        ).data.rows
        return flat_list(rows)

    @allure.step("Получение данных заказа")
    def get_order_data(self, service_name: str, **kwargs) -> OrderData:
        self.additional_params.update(kwargs)
        return OrderResponse(
            **self.api.get(
                path=BasicStatsEndpoints.ORDERS_DATA.value.format(
                    service_name=service_name
                ),
                headers=self.get_headers,
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Получение суммарного вознаграждения за период")
    def get_total_partner_reward(
        self,
        tables: list[BlockWithHashModel],
        filters: list[BlocksModel],
        time_period: str | None = None,
    ) -> dict:
        totals = {}
        for table in tables:
            actual_totals = self.get_table(
                _hash=table.hash,
                filters=filters,
                period_in_days=time_period,
            )
            if actual_totals and actual_totals.totals:
                total = actual_totals.totals[0][0]
                totals[table.preset_slug] = total.default_fixed_partner_reward_metric
        return totals

    @allure.step("Получение не выплаченного вознаграждения за предыдущие периоды")
    def get_previous_unpaid_reward(self) -> float | int:
        contracts = self.ready_reports.get_contracts_from_fin_filters()
        unpaid_reward = 0
        for contract in contracts:
            contract_info = User.get_contract_info(contract_id=contract)
            if contract_info.get("contract_end_dt_actual"):
                continue
            start_date = self.get_acts_last_payment_date(
                contract=contract
            ) or contract_info.get("contract_start_dt_actual")
            rows = self.get_financial_act_table(
                contract=contract, start_date=start_date
            )
            unpaid_reward += sum(
                convert_reward_to_float(row.acts_partner_wo_nds) for row in rows
            )
        return unpaid_reward

    @allure.step("Получение суммарного вознаграждения для кошелька")
    def get_partner_reward_for_wallet(self, table: BlockWithHashModel) -> str:
        filters = self.ready_reports.get_filters()
        month_reward = self._count_total_partner_reward(table=table, filters=filters)
        services = User(
            structure=get_fake_login_user(self.fake_login)
        ).get_user_connected_programs()
        if Service.CPA in services:
            service_filter = [
                field
                for field in filters[0].fields
                if field.id == ExpectedFilters.PROGRAM.value.id
            ]
            service_filter[0].value = str(Service.CPA)
            cpa_reward = self._count_total_partner_reward(table=table, filters=filters)
            month_reward = month_reward - cpa_reward
        previous_period_reward = self.get_previous_unpaid_reward()
        total_reward = round_decimal(month_reward + previous_period_reward)
        currency_id = (
            User(structure=get_fake_login_user(self.fake_login)).get_user_currency_id()
            or DEFAULT_CURRENCY
        )
        return f"{format_number_to_str(total_reward)} {CURRENCY.get(currency_id)}"

    @staticmethod
    @allure.step("Получение всех пороговых значений выплат")
    def get_acts_last_payment_date(contract: str) -> datetime:
        with DbClient() as db:
            return db.get_first_value(
                query=ActsQueries.LAST_PAYMENT_DATE.get_query(contract=contract)
            )

    @staticmethod
    def _set_filter_value(filters: list[BlocksModel], filter_name: str, value: Any):
        period = next(
            iter(field for field in filters[0].fields if field.id == filter_name)
        )
        period.value = value

    def _count_total_partner_reward(self, table, filters):
        month_rewards = self.get_total_partner_reward(
            tables=[table],
            filters=filters,
            time_period=MONTH_TIME_PERIOD,
        ).values()
        return sum(convert_reward_to_float(reward) for reward in month_rewards) or 0
