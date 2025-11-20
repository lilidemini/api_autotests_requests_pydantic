import re

from enum import Enum
from typing import Any

import allure

from common.common.api_client import (
    ApiClient,
    Headers,
)
from common.common.ch_actions import get_orders_info_from_ch
from common.common.db_client import DbClient
from common.common.utills import (
    count_sum,
    format_number_to_str,
    round_decimal,
)
from common.pg_queries.queries import StatisticsQueries
from common.places.models import PlaceStatusEnum
from common.registration.models import TypePlace
from common.services.test_data import (
    Service,
    ServiceTitle,
)
from common.statistics.columns_utils import (
    get_column_data_from_ch,
    prepare_expected_column_data,
)
from common.statistics.models import (
    BlockModel,
    BlockWithHashModel,
    ChoiceModel,
    DetailsRowModel,
    FilterModel,
    FiltersResponse,
    GraphInfo,
    RowModel,
    RowModelWithoutRewards,
    TableData,
    TableInfo,
    TabModel,
    TabsData,
    TabsResponse,
    TabsWithHashResponse,
    TotalModel,
)
from common.statistics.test_data.columns import (
    COLUMNS_TO_CHECK,
    Columns,
)
from common.statistics.test_data.filters_tabs import (
    ChoiceModels,
    ExpectedFilters,
    ExpectedTabs,
)
from common.statistics.test_data.tables import (
    COLUMNS_SERIES_MAPPING,
    DEVIATION,
    MAXIMUM_ROWS_NUMBER,
    ROWS_DEVIATION,
    TABLE_CHART_MAPPING,
    Tables,
    TablesData,
)
from common.statistics.utils import (
    convert_reward_to_float,
    get_details_row_params,
    get_expected_ch_data,
    get_row_params,
    prepare_expected_table_total,
    set_all_columns_filters,
    set_columns_filters,
)
from common.users.db_actions import User
from common.users.test_data import get_fake_login_user
from config import conf
from psycopg2.extras import RealDictCursor


class ReadyReportsEndpoints(Enum):
    FILTERS = "/ready_reports/filters/"
    FILTERS_FINANCIAL = "/ready_reports/filters/api_financial/"
    TABS = "/ready_reports/tabs/"
    FIELDS = "/ready_reports/fields/{id}/"
    SUBMIT_SETTINGS = "/ready_reports/fields/{id}/submit_settings/"


class ReadyReports:
    def __init__(
        self, api_client: ApiClient, fake_login: str, lang: str | None = None
    ) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.fake_login = fake_login
        self.lang = lang or "RU"
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return Headers.NONE_TYPE.value

    @allure.step("Настройка колонок таблицы")
    def set_table_columns(self, _hash: str, expected_columns: list | None = None):
        blocks = self.get_financial_blocks(_hash)
        if expected_columns:
            set_columns_filters(blocks[0].fields, expected_columns)
        else:
            set_all_columns_filters(blocks[0].fields)
        self.api.post(
            path=ReadyReportsEndpoints.SUBMIT_SETTINGS.value.format(id=_hash),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json={"blocks": [blocks[0].dict()]},
        )

    @allure.step("Проверка настроек колонок таблицы")
    def check_column_settings(self, _hash: str, turned_on: list):
        for actual_column in self.get_financial_blocks(_hash)[0].fields:
            assert actual_column.value == (
                actual_column.id in [field.field for field in turned_on]
            ), f"Проверка настройки колонки {actual_column.id}"

    @allure.step("Получение фильтров для настройки колонок таблицы")
    def get_financial_blocks(self, _hash: str) -> list:
        return FiltersResponse(
            **self.api.get(
                path=ReadyReportsEndpoints.FIELDS.value.format(id=_hash),
                additional_params=self.additional_params,
            ).json()
        ).data.blocks

    @allure.step("Получение фильтров статистики")
    def get_filters(self) -> list:
        return FiltersResponse(
            **self.api.get(
                path=ReadyReportsEndpoints.FILTERS.value,
                additional_params=self.additional_params,
            ).json()
        ).data.blocks

    @allure.step("Получение фильтров актов")
    def get_financial_filters(self) -> list:
        return FiltersResponse(
            **self.api.get(
                path=ReadyReportsEndpoints.FILTERS_FINANCIAL.value,
                additional_params=self.additional_params,
            ).json()
        ).data.blocks

    @allure.step("Получение контрактов из актов")
    def get_contracts_from_fin_filters(self) -> list:
        filters = self.get_financial_filters()
        contracts_filter = [
            field
            for _filter in filters
            for field in _filter.fields
            if _filter.id == "filters"
            and field.id == "default_field_external_id_parent"
        ]
        contracts = next(iter(contracts_filter)).choices
        return [contract.id for contract in contracts if contract.id != "-1"]

    @allure.step("Получение фильтров статистики с заданным периодом")
    def get_filters_with_period(self, start, stop) -> list:
        filters = self.get_filters()
        fixed_period = next(
            iter(field for field in filters[0].fields if field.id == "fixed_period")
        )
        fixed_period.value = ""
        period = next(
            iter(field for field in filters[0].fields if field.id == "period")
        )
        period.value = f"{start}–{stop}"
        return filters

    @allure.step("Получение вкладок статистики")
    def get_tabs(self, *, with_hash: bool = False) -> list[TabsData]:
        response = self.api.get(
            path=ReadyReportsEndpoints.TABS.value,
            additional_params=self.additional_params,
        ).json()
        return (
            TabsWithHashResponse(**response) if with_hash else TabsResponse(**response)
        ).data

    @allure.step("Получение вкладок статистики")
    def get_tabs_with_slug(self, slug: str, *, with_hash: bool = False):
        return [
            tab
            for tab in self.get_tabs(with_hash=with_hash)
            if tab.tabs[0].slug == slug
        ]

    @allure.step("Получение вкладок статистики для конкретного сервиса")
    def get_tabs_with_exact_slug(
        self, slug: str, *, with_hash: bool = False
    ) -> list[TabsData]:
        tabs = self.get_tabs_with_slug(slug, with_hash=with_hash)
        assert (
            tabs
        ), f"Не найдены вкладки статистики для пользователя {self.fake_login} со slug={slug}"
        return next(tab.tabs for tab in tabs)

    @allure.step("Получение таблицы вознаграждений для проверки кошелька")
    def get_table_for_wallet(
        self, slug: str
    ) -> tuple[BlockWithHashModel, list[BlockWithHashModel]]:
        tabs = self.get_tabs(with_hash=True)
        tables = [tab for tab in tabs if tab.tabs[0].slug == "all_reward"]
        if tables:
            services_tabs = [
                sub_tab for tab in tabs for sub_tab in tab.tabs if tab not in tables
            ]
            service_tables = self.get_service_tables(tabs=services_tabs)
        else:
            tables = [tab for tab in tabs if tab.tabs[0].slug == slug]
            service_tables = []
        return (
            self.get_table_reward_block(tables),
            service_tables,
        )

    @staticmethod
    def get_service_tables(tabs: list) -> list:
        blocks = [
            block for tab in tabs for block in tab.blocks if "_reward" in tab.slug
        ]
        return [block for block in blocks if "_table_reward" in block.preset_slug]

    @staticmethod
    def get_table_reward_block(tables):
        return next(
            iter(
                block
                for block in tables[0].tabs[0].blocks
                if "table_reward" in block.preset_slug
            )
        )

    @staticmethod
    @allure.step("Проставление фильтра с программами")
    def set_expected_program_filter(exp_filter: FilterModel, programs: list):
        for program in programs:
            if program == Service.DESKTOP:
                exp_filter.choices.append(
                    ChoiceModel(
                        id=str(Service.DISTRIBUTION_SEARCH),
                        label=ServiceTitle.get_service_title(
                            service=Service.DISTRIBUTION_SEARCH, lang="ru"
                        ).title,
                    )
                )
            else:
                title = ServiceTitle.get_service_title(
                    service=Service.get_service_by_id(service_id=program), lang="ru"
                ).title
                exp_filter.choices.append(ChoiceModel(id=str(program), label=title))
            exp_filter.value = str(program)
        if len(exp_filter.choices) > 1:
            exp_filter.value = "-1"
            exp_filter.choices.append(ChoiceModels.ALL_PROGRAMS.value)

    @staticmethod
    @allure.step("Проставление фильтра с площадками")
    def set_expected_places_filter(exp_filter: FilterModel, user: User):
        for place in user.get_user_places():
            exp_filter.choices.append(
                ChoiceModel(id=str(place.get("id")), label=place.get("name"))
            )

    @allure.step("Проставление фильтра с инструментами и промокодами")
    def set_expected_instruments_and_promocode_filter(
        self, exp_filter: FilterModel, user: User, programs: list
    ):
        clid_types = user.get_clid_types(program_id=programs[0])
        if exp_filter == ExpectedFilters.INSTRUMENTS.value:
            for clid_type in clid_types:
                exp_filter.choices.append(
                    ChoiceModel(
                        id=str(clid_type.get("id")),
                        label=clid_type.get("caption_ru"),
                    )
                )
        else:
            clid_type_ids = [
                clid_type.get("id")
                for clid_type in clid_types
                if "Промокод" in clid_type.get("caption_ru")
            ]
            assert (
                clid_type_ids
            ), f"Не найден тип клида для пользователя {self.fake_login}"
            exp_filter.show_if.values.extend(["-1", str(clid_type_ids[0])])

    @staticmethod
    @allure.step("Проставление фильтра с контрактами")
    def set_expected_contract_filter(exp_filter: FilterModel, user: User):
        for contract in user.get_user_contracts():
            exp_filter.choices.append(ChoiceModel(id=contract, label=contract))

    @staticmethod
    @allure.step("Проставление фильтра с группировкой и клидами")
    def set_expected_clid_and_group_by_filter(exp_filter: FilterModel, user: User):
        if exp_filter == ExpectedFilters.CLID.value:
            for clid_info in user.get_user_clids(place_status=PlaceStatusEnum.ACCEPTED):
                exp_filter.choices.append(ChoiceModels.get_clid_choice_model(clid_info))
        elif len(user.get_user_programs()) > 1:
            exp_filter.choices.append(ChoiceModels.BY_PROGRAM.value)

    @allure.step("Проставление ожидаемых фильтров готовых отчетов")
    def set_expected_filter(self, exp_filter: FilterModel, user: User, programs: list):
        match exp_filter:
            case ExpectedFilters.PLACES.value:
                self.set_expected_places_filter(exp_filter, user)
            case ExpectedFilters.CONTRACT.value:
                self.set_expected_contract_filter(exp_filter, user)
            case ExpectedFilters.PROGRAM.value:
                self.set_expected_program_filter(exp_filter, programs)
            case ExpectedFilters.INSTRUMENTS.value | ExpectedFilters.PROMOCODE.value:
                self.set_expected_instruments_and_promocode_filter(
                    exp_filter, user, programs
                )
            case ExpectedFilters.GROUP_BY.value | ExpectedFilters.CLID.value:
                self.set_expected_clid_and_group_by_filter(exp_filter, user)

    @allure.step("Сбор данных о пользователе для проверки фильтров готовых отчетов")
    def prepare_expected_filters(self, expected_filters: list[FilterModel]):
        user = User(structure=get_fake_login_user(self.fake_login))
        programs = user.get_user_programs()
        place_types = [place["type_place_id"] for place in user.get_user_places()]
        if (
            len(programs) == 1
            and programs[0] in Service.get_services_with_promocode()
            and any(_type in TypePlace.get_pb_types_place() for _type in place_types)
        ):
            expected_filters.append(ExpectedFilters.PROMOCODE.value)
        for exp_filter in expected_filters:
            self.set_expected_filter(exp_filter, user, programs)

    @allure.step("Проверка фильтров для готовых отчетов")
    def validate_filters(self, expected_filters: list[FilterModel]):
        self.prepare_expected_filters(expected_filters)
        actual_filters = self.get_filters()[0].fields
        [
            _filter.choices.sort(key=lambda x: x.id)
            for _filter in actual_filters
            if _filter.choices
        ]
        [
            _filter.choices.sort(key=lambda x: x.id)
            for _filter in expected_filters
            if _filter.choices
        ]

        for expected_filter in expected_filters:
            actual_filter = [
                act_filter
                for act_filter in actual_filters
                if act_filter == expected_filter
            ]
            assert (
                actual_filter
            ), f"Фильтр {expected_filter} для пользователя {self.fake_login} не найден"
            assert (
                next(iter(actual_filter)) == expected_filter
            ), f"Полученные фильтры - {actual_filter} не совпадают с ожидаемыми - {expected_filter}"

    @allure.step("Получение списка таблиц для конкретного сервиса")
    def get_tables(
        self, slug: str, to_check: list[str]
    ) -> list[BlockWithHashModel | BlockModel]:
        actual_tabs = self.get_tabs_with_exact_slug(slug=slug, with_hash=True)
        blocks = [
            block
            for tab in actual_tabs
            for block in tab.blocks
            if block.preset_slug in to_check
        ]
        blocks_to_return = []
        for table in to_check:
            if "container" in table:
                blocks_to_return.extend(
                    [
                        BlockWithHashModel(**table)
                        for block in blocks
                        for table in self.get_tables_by_container(
                            container=block.preset_slug
                        )
                    ]
                )
            else:
                blocks_to_return.extend(
                    [block for block in blocks if block.preset_slug == table]
                )
        return blocks_to_return

    @allure.step("Получение таблиц по названию контейнера")
    def get_tables_by_container(self, container: str) -> list[dict]:
        with DbClient(cursor_factory=RealDictCursor) as db:
            return db.select_all(
                query=StatisticsQueries.TABLES_BY_CONTAINER.get_query(
                    login=self.fake_login, container=container
                )
            )

    @allure.step("Сбор данных о пользователе для проверки таблицы готовых отчетов")
    def get_expected_table(
        self, test_data: TablesData, table_name: str, period_in_days: int
    ) -> (TableData, GraphInfo):
        expected_table, results = self.prepare_expected_table_rows(
            period_in_days=period_in_days,
            test_data=test_data,
            expected_table=Tables[test_data.name].value.get(table_name),
        )
        expected_graph = self.prepare_expected_graph(
            expected_graph=Tables[test_data.name].value.get(
                TABLE_CHART_MAPPING.get(table_name)
            ),
            results=results,
        )
        if results:
            prepare_expected_table_total(expected_table, results)
        return expected_table, expected_graph

    @allure.step(
        "Сбор данных о пользователе для проверки строк таблицы готовых отчетов"
    )
    def prepare_expected_table_rows(
        self, period_in_days: int, expected_table: TableInfo, test_data: TablesData
    ) -> tuple[TableData, list]:
        user = User(structure=get_fake_login_user(self.fake_login))
        results, expected_table = get_expected_ch_data(
            user=user,
            period_in_days=period_in_days,
            expected_table=expected_table,
            test_data=test_data,
        )
        for result in results:
            if result["partner_reward"] != 0:
                expected_table.rows.append(
                    [
                        RowModel(
                            **get_row_params(
                                fields=expected_table.columns,
                                result=result,
                                user=user,
                                test_data=test_data,
                            )
                        )
                    ]
                )
            if len(expected_table.rows) == MAXIMUM_ROWS_NUMBER:
                break
        return expected_table, results

    @allure.step("Сбор данных о пользователе для проверки графиков готовых отчетов")
    def prepare_expected_graph(self, expected_graph: GraphInfo, results: list):
        dates = [row["dt"] for row in results]
        for index in range(len(expected_graph.columns_to_check)):
            data = {
                date: count_sum(
                    list_to_sum=[
                        row["partner_reward"] for row in results if row["dt"] == date
                    ]
                )
                for date in dates
            }
            expected_graph.options.series[index].data = list(reversed(data.values()))
        return expected_graph

    @staticmethod
    @allure.step("Сбор данных о пользователе для проверки графиков готовых отчетов")
    def prepare_expected_graph_series(
        expected_graph: GraphInfo, column, rows: list[tuple]
    ):
        if column in expected_graph.columns_to_check and column != Columns.CTR_WIDGET:
            data = {}
            dates = sorted({row[0] for row in rows}, reverse=True)
            for date in dates:
                rows_to_sum = list(filter(lambda row: row[0] == date, rows))
                data = {
                    date: count_sum(
                        list_to_sum=[
                            convert_reward_to_float(row[1]) for row in rows_to_sum
                        ]
                    )
                }
            series = next(
                series
                for series in expected_graph.options.series
                if series.name == COLUMNS_SERIES_MAPPING.get(column)
            )
            series.data = list(reversed(data.values()))
        return expected_graph

    @allure.step("Сравнение строк таблицы вознаграждений")
    def assert_rows(self, expected_rows, actual_rows, columns_to_compare):
        actual_len = len(actual_rows)
        expected_len = len(expected_rows)
        assert (
            actual_len == expected_len
        ), "Количество строк таблицы не равно ожидаемому"
        if len(expected_rows) > MAXIMUM_ROWS_NUMBER - 1:
            last_data = [row[0].default_field_dt for row in actual_rows][-1:][0]
            actual_rows = [
                row for row in actual_rows if row[0].default_field_dt != last_data
            ]
            expected_rows = [
                row for row in expected_rows if row[0].default_field_dt != last_data
            ]
        for expected_row in expected_rows:
            self.assert_row(expected_row, actual_rows, columns_to_compare)

    @allure.step("Сравнение строки таблицы вознаграждений с ожидаемой")
    def assert_row(self, expected_row, actual_rows, columns_to_compare):
        for column in columns_to_compare:
            expected_partner_reward = getattr(expected_row[0], column.value, None)
            expected_row[0].__delattr__(column.value)
            actual_rows_wo_reward = [
                [RowModelWithoutRewards(**row[0].dict())] for row in actual_rows
            ]
            actual_row_indexes = [
                index
                for index, row in enumerate(actual_rows_wo_reward)
                if row[0] == RowModelWithoutRewards(**expected_row[0].dict())
            ]
            self.compare_rewards(
                expected_reward=expected_partner_reward,
                actual_rewards=[
                    actual_rows[index][0].__getattribute__(column.value)
                    for index in actual_row_indexes
                ],
            )

    @staticmethod
    @allure.step("Сравнение суммарных показателей")
    def assert_totals(actual_table, expected_totals):
        if not actual_table.totals:
            assert all(
                not value for value in expected_totals.values()
            ), "Суммарные показатели не равны нулю"
        else:
            assert actual_table.totals[0][0] == TotalModel(
                **expected_totals
            ), "Проверка суммарных показателей"

    @allure.step("Сравнение графиков")
    def assert_charts(self, actual_graph, expected_graph):
        assert actual_graph.label == expected_graph.label, "Проверка заголовка графика"
        if actual_graph.options.series:
            self._prepare_chart_data(actual_graph)
            self._prepare_chart_data(expected_graph)
            assert (
                actual_graph.options.title == expected_graph.options.title
            ), "Проверка заголовка опций"
            for act_series, exp_series in zip(
                actual_graph.options.series, expected_graph.options.series, strict=False
            ):
                assert act_series.name == exp_series.name, "Проверка имени"
                diffs = [
                    round(abs(act_data - exp_data), 2)
                    for act_data, exp_data in zip(
                        act_series.data, exp_series.data, strict=False
                    )
                ]
                assert any(
                    diff <= DEVIATION for diff in diffs
                ), "Погрешность данных графика больше допустимой"

    @staticmethod
    def _prepare_chart_data(graph):
        for series in graph.options.series:
            series.data = [data for data in series.data if data]
        graph.options.series = [
            series for series in graph.options.series if series.data
        ]

    @staticmethod
    @allure.step("Сравнение вознаграждений с учетом погрешности")
    def compare_rewards(expected_reward, actual_rewards):
        if not expected_reward:
            assert expected_reward in actual_rewards, "Вознаграждения не совпадают"
        else:
            expected_reward = float(
                "".join(re.sub(r"[^\d.]", "", expected_reward).split())
            )
            actual_rewards = [
                float("".join(re.sub(r"[^\d.]", "", reward).split()))
                for reward in actual_rewards
            ]
            diffs = [
                round(abs(expected_reward - reward), 2) for reward in actual_rewards
            ]
            assert any(
                diff <= DEVIATION for diff in diffs
            ), f"Погрешность вознаграждений больше допустимой: {expected_reward} - {actual_rewards}"

    @allure.step(
        "Сбор данных о заказах пользователя для проверки таблицы с детализацией"
    )
    def get_expected_details_table(
        self, test_data: TablesData, table_name: str, period_in_days: int
    ) -> TableData:
        user = User(structure=get_fake_login_user(self.fake_login))
        expected_table = Tables[test_data.name].value.get(table_name)
        results = get_orders_info_from_ch(
            user,
            test_data.value.service.value,
            period_in_days,
            table_name,
            expected_table.type_stats,
        )
        for result in results[: MAXIMUM_ROWS_NUMBER + ROWS_DEVIATION]:
            expected_table.rows.append(
                [
                    DetailsRowModel(
                        **get_details_row_params(
                            fields=expected_table.columns,
                            result=result,
                            user=user,
                            test_data=test_data,
                        )
                    )
                ]
            )
        return expected_table

    @allure.step("Подсчет CTR виджетов Маркета")
    def count_ctr_market_widget(self, test_data: TablesData, expected_graph):
        clicks_ch_data = get_column_data_from_ch(
            self.fake_login, test_data, Columns.WIDGET_CLICKS
        )
        widgets_ch_data = get_column_data_from_ch(
            self.fake_login, test_data, Columns.WIDGET_SHOWS
        )
        expected_rows = []
        for clicks in clicks_ch_data:
            widgets = next(
                widgets["count_2"]
                for widgets in widgets_ch_data
                if widgets["dt"] == clicks["dt"]
                and widgets["page_id"] == clicks["page_id"]
            )
            if widgets:
                ctr = format_number_to_str(
                    round_decimal(float(clicks["count_1"]) / float(widgets) * 100)
                )
                expected_rows.append((clicks["dt"], f"{ctr} %"))

        clicks_sum = sum(float(clicks["count_1"]) for clicks in clicks_ch_data)
        widgets_sum = sum(float(widgets["count_2"]) for widgets in widgets_ch_data)
        total = (
            f"{format_number_to_str(round_decimal(clicks_sum / widgets_sum * 100))} %"
            if widgets_sum
            else None
        )
        self.count_graph_data_for_ctr_market(
            clicks_ch_data, widgets_ch_data, expected_graph
        )
        return expected_rows, total

    @staticmethod
    def count_graph_data_for_ctr_market(
        clicks_ch_data, widgets_ch_data, expected_graph
    ):
        dates = [click_data["dt"] for click_data in clicks_ch_data]
        data = {}
        for date in dates:
            clicks = count_sum(
                [
                    click_data["count_1"]
                    for click_data in clicks_ch_data
                    if click_data["dt"] == date
                ]
            )
            widgets = count_sum(
                [
                    widget_data["count_2"]
                    for widget_data in widgets_ch_data
                    if widget_data["dt"] == date
                ]
            )
            if widgets:
                data[date] = round(round_decimal(clicks / widgets * 100), 2)
        series = next(
            series
            for series in expected_graph.options.series
            if series.name == COLUMNS_SERIES_MAPPING.get(Columns.CTR_WIDGET)
        )
        series.data = list(reversed(data.values()))

    @allure.step("Подсчет конверсий для Путешествий")
    def count_ctr_travel(
        self, test_data: TablesData, column_to_count, column_1, column_2
    ):
        column_to_count = COLUMNS_TO_CHECK.get(column_to_count)
        column_1_ch_data = get_column_data_from_ch(self.fake_login, test_data, column_1)
        column_2_ch_data = get_column_data_from_ch(self.fake_login, test_data, column_2)
        expected_rows = []
        for row_1 in column_1_ch_data:
            row_2 = [
                row_2[column_to_count.columns[0]]
                for row_2 in column_2_ch_data
                if row_2["dt"] == row_1["dt"]
                and row_2.get("vid") == row_1.get("vid")
                and row_2.get("page_id") == row_1.get("page_id")
                and row_2.get("country") == row_1.get("country")
            ]
            if row_2 and row_2[0]:
                ctr = format_number_to_str(
                    round_decimal(float(row_1["count_1"]) / float(row_2[0]) * 100)
                )
                expected_rows.append((row_1["dt"], f"{ctr} %"))

        clicks_sum = sum(float(clicks["count_1"]) for clicks in column_1_ch_data)
        widgets_sum = sum(float(widgets["count_1"]) for widgets in column_2_ch_data)
        total = round_decimal(clicks_sum / widgets_sum * 100) if widgets_sum else None
        total = f"{format_number_to_str(total)} %" if total else None
        return expected_rows, total

    @allure.step("Сбор ожидаемых строк и суммарных значений для столбца {column}")
    def prepare_expected_rows_and_total(self, column: Columns, test_data: TablesData):
        if column == Columns.HOTEL_VISITS_TO_ORDER:
            expected_rows, total = self.count_ctr_travel(
                test_data,
                column,
                Columns.CREATED_HOTEL_ORDERS,
                Columns.HOTEL_VISITS,
            )
        elif column == Columns.TRAIN_VISITS_TO_ORDER:
            expected_rows, total = self.count_ctr_travel(
                test_data,
                column,
                Columns.CREATED_TRAIN_ORDERS,
                Columns.TRAIN_VISITS,
            )
        elif column == Columns.AVIA_VISITS_TO_ORDER:
            expected_rows, total = self.count_ctr_travel(
                test_data, column, Columns.CREATED_AVIA_ORDERS, Columns.AVIA_VISITS
            )
        else:
            expected_rows, total = prepare_expected_column_data(
                self.fake_login, test_data, column
            )
        return expected_rows, total

    @allure.step("Получение ожидаемых табов для пользователя")
    def prepare_expected_tabs(self, test_data: TablesData) -> list[TabModel]:
        expected_tabs = ExpectedTabs.get_tab(test_data.name)
        enabled_tabs = self.get_enabled_tabs()
        return list(filter(lambda tab: tab.slug in enabled_tabs, expected_tabs.value))

    @allure.step("Получение включенных табов")
    def get_enabled_tabs(self) -> list[str]:
        with DbClient() as db:
            return db.get_list(
                query=StatisticsQueries.USERS_ENABLED_TABS.get_query(
                    login=self.fake_login
                )
            )
