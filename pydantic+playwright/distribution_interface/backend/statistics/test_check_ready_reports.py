import random

import allure
import pytest

from common.common.ch_actions import get_order_data_from_ch
from common.common.utills import flat_list
from common.contract.test_data import ContractsStatus
from common.core.clids.test_data import ClidType
from common.registration.models import ServiceSelfBranch
from common.services.test_data import Service
from common.statistics.columns_utils import (
    convert_column_to_datetime,
    prepare_actual_column_data,
    prepare_expected_column_data,
    remove_zero_rewards,
)
from common.statistics.helpers.basic_stats import BasicStats
from common.statistics.helpers.ready_reports import ReadyReports
from common.statistics.models import DetailsRowModel
from common.statistics.test_data.columns import Columns
from common.statistics.test_data.filters_tabs import (
    ExpectedFilters,
    ExpectedTabs,
)
from common.statistics.test_data.orders import (
    HOTEL_ORDERS_STATUSES,
    TRAIN_ORDERS_STATUSES,
)
from common.statistics.test_data.tables import (
    DEFAULT_TIME_PERIOD,
    MAXIMUM_ROWS_NUMBER,
    TABLE_CHART_MAPPING,
    Tables,
    TablesData,
)
from common.statistics.utils import (
    prepare_expected_order_data,
    prepare_expected_travel_order_data,
    remove_last_date_rows,
)
from common.users.db_actions import User
from flaky import flaky


@allure.id(723271)
@allure.title("Проверка базовых фильтров готовых отчетов")
@pytest.mark.smoke
@pytest.mark.parametrize("contracts_number", [1, 2])
@pytest.mark.parametrize("expected_filters", [ExpectedFilters.get_base_filters()])
def test_base_ready_reports_filters(get_dev_client, expected_filters, contracts_number):
    user = User.get_user_with_contracts(contracts_number=contracts_number)
    filters = ReadyReports(api_client=get_dev_client, fake_login=user).get_filters()
    for exp_filter, act_filter in zip(
        filters[0].fields, expected_filters, strict=False
    ):
        assert (
            act_filter == exp_filter
        ), f"Полученные фильтры - {act_filter} не совпадают с ожидаемыми - {exp_filter}"


@allure.id(723273)
@allure.title("Проверка индивидуальных фильтров готовых отчетов")
@pytest.mark.smoke
@pytest.mark.parametrize("expected_filters", [ExpectedFilters.get_program_filters()])
@flaky(max_runs=2)
def test_user_specific_ready_reports_filters(get_dev_client, expected_filters):
    user = User.get_user_with_contracts(contracts_number=1)
    ReadyReports(api_client=get_dev_client, fake_login=user).validate_filters(
        expected_filters=expected_filters
    )


@allure.id(723272)
@allure.title("Проверка индивидуальных фильтров готовых отчетов (Все программы)")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "expected_filters", [ExpectedFilters.get_all_programs_filters()]
)
@flaky(max_runs=2)
def test_user_specific_all_programs_ready_reports_filters(
    get_dev_client, expected_filters
):
    user = User.get_user_with_contracts(contracts_number=3)
    ReadyReports(api_client=get_dev_client, fake_login=user).validate_filters(
        expected_filters=expected_filters
    )


@allure.id(723269)
@allure.title("Проверка вкладок готовых фильтров")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "test_data",
    [
        TablesData.MARKET,
        TablesData.TRAVEL,
        TablesData.GAMES,
        TablesData.TAXI,
        TablesData.EDA,
        TablesData.CORP_BROWSER,
        TablesData.BUSINESS,
        TablesData.MARKET_FOR_RETAILERS,
    ],
)
def test_ready_reports_tabs(get_user_with_statistics, test_data):
    api_client, login = get_user_with_statistics
    ready_reports = ReadyReports(api_client=api_client, fake_login=login)
    expected_tabs = ready_reports.prepare_expected_tabs(test_data=test_data)
    actual_tabs = ready_reports.get_tabs_with_exact_slug(slug=expected_tabs[0].slug)
    if test_data == TablesData.GAMES:
        actual_tabs[1].name = actual_tabs[1].name.replace("  ", " ")
    assert (
        actual_tabs == expected_tabs
    ), f"Полученные вкладки - {actual_tabs} не совпадают с ожидаемыми - {expected_tabs}"


@allure.id(723274)
@allure.title("Проверка вкладок готовых фильтров (маркет для бизнеса)")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("service", "status", "expected_tabs"),
    [
        (
            Service.MARKET_FOR_BUSINESS,
            ContractsStatus.ACTIVE,
            ExpectedTabs.MARKET_FOR_BUSINESS,
        )
    ],
)
def test_ready_reports_tabs_market_for_business(
    get_user_with_contract, service, status, expected_tabs
):
    api_client, user = get_user_with_contract
    actual_tabs = ReadyReports(
        api_client=api_client, fake_login=user
    ).get_tabs_with_exact_slug(slug=expected_tabs.value[0].slug)
    assert (
        actual_tabs == expected_tabs.value
    ), f"Полученные вкладки - {actual_tabs} не совпадают с ожидаемыми - {expected_tabs}"


@allure.id(778609)
@allure.title("Проверка сохранения настроек колонок таблицы")
@pytest.mark.smoke
@pytest.mark.parametrize("test_data", [TablesData.MARKET])
def test_columns_setting(get_user_with_statistics, test_data):
    api_client, login = get_user_with_statistics
    ready_reports = ReadyReports(api_client=api_client, fake_login=login)
    table_data = Tables[test_data.name].value
    tables = ready_reports.get_tables(
        slug=test_data.value.slug, to_check=test_data.value.tables_to_check
    )
    tables = [table for table in tables if table.preset_slug in table_data]
    expected_columns = table_data.get(tables[0].preset_slug).columns
    ready_reports.set_table_columns(tables[0].hash, expected_columns[3:])
    ready_reports.check_column_settings(tables[0].hash, turned_on=expected_columns[3:])


@allure.id(727637)
@allure.title(
    "Проверка графиков готовых отчетов (Вознаграждение + суммарное вознаграждение)"
)
@pytest.mark.parametrize(
    "test_data",
    [
        TablesData.MARKET,
        TablesData.TRAVEL,
        TablesData.GAMES,
        TablesData.TAXI,
        TablesData.EDA,
        TablesData.MARKET_FOR_RETAILERS,
        TablesData.CORP_BROWSER,
    ],
)
@flaky(max_runs=2)
def test_ready_reports_rewards(get_user_with_statistics_data, test_data):
    api_client, login, tables, charts = get_user_with_statistics_data
    ready_reports = ReadyReports(api_client=api_client, fake_login=login)
    for table in tables:
        actual_table = BasicStats(api_client=api_client, fake_login=login).get_table(
            _hash=table.hash,
            filters=ready_reports.get_filters(),
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        actual_graph = BasicStats(api_client=api_client, fake_login=login).get_graph(
            table=table,
            charts=charts,
            filters=ready_reports.get_filters(),
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        expected_table, expected_graph = ready_reports.get_expected_table(
            test_data=test_data,
            table_name=table.preset_slug,
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        columns_to_check = (
            Tables[test_data.name].value.get(table.preset_slug).columns_to_check
        )
        with allure.step("Проверка суммарного вознаграждения"):
            if actual_table.totals:
                ready_reports.compare_rewards(
                    expected_reward=expected_table.totals[0][0].__getattribute__(
                        columns_to_check[0].value
                    ),
                    actual_rewards=[
                        actual_table.totals[0][0].__getattribute__(
                            columns_to_check[0].value
                        )
                    ],
                )
        ready_reports.assert_rows(
            expected_table.rows[:MAXIMUM_ROWS_NUMBER],
            actual_table.rows,
            columns_to_check,
        )
        ready_reports.assert_charts(actual_graph, expected_graph)


@allure.id(732835)
@allure.title("Проверка готовых отчетов (Маркет Эффективность виджетов)")
@pytest.mark.parametrize("test_data", [TablesData.MARKET_EFFICIENCY])
@flaky(max_runs=2)
def test_ready_reports_rewards_market_widgets(get_user_with_statistics_data, test_data):
    api_client, login, tables, charts = get_user_with_statistics_data
    ready_reports = ReadyReports(api_client=api_client, fake_login=login)
    for table in tables:
        actual_table = BasicStats(api_client=api_client, fake_login=login).get_table(
            _hash=table.hash,
            filters=ready_reports.get_filters(),
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        actual_graph = BasicStats(api_client=api_client, fake_login=login).get_graph(
            table=table,
            charts=charts,
            filters=ready_reports.get_filters(),
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        totals = {}
        expected_graph = Tables[test_data.name].value.get(
            TABLE_CHART_MAPPING.get(table.preset_slug)
        )
        for column in (
            Tables[test_data.name].value.get(table.preset_slug).columns_to_check
        ):
            if column == Columns.CTR_WIDGET:
                expected_columns, total = ready_reports.count_ctr_market_widget(
                    test_data, expected_graph
                )
            else:
                expected_columns, total = prepare_expected_column_data(
                    login, test_data, column, ClidType.PARTNER_WIDGETS
                )
            expected_graph = ready_reports.prepare_expected_graph_series(
                expected_graph, column, expected_columns
            )
            expected_rows, actual_rows = remove_last_date_rows(
                expected_columns, prepare_actual_column_data(actual_table.rows, column)
            )
            remove_zero_rewards(test_data, table, actual_rows)
            for expected_column in expected_rows:
                assert (
                    expected_column in actual_rows
                ), f"Проверка строк таблицы со столбцом - {column.value}"
            totals[column.value] = total
        ready_reports.assert_totals(actual_table, expected_totals=totals)
        ready_reports.assert_charts(actual_graph, expected_graph)


@allure.id(732833)
@allure.title("Проверка готовых отчетов (Маркет Заказы)")
@pytest.mark.parametrize("test_data", [TablesData.MARKET_ORDERS])
@flaky(max_runs=2)
def test_ready_reports_rewards_market_orders(get_user_with_statistics_data, test_data):
    api_client, login, tables, charts = get_user_with_statistics_data
    ready_reports = ReadyReports(api_client=api_client, fake_login=login)
    for table in tables:
        actual_table = BasicStats(api_client=api_client, fake_login=login).get_table(
            _hash=table.hash,
            filters=ready_reports.get_filters(),
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        actual_graph = BasicStats(api_client=api_client, fake_login=login).get_graph(
            table=table,
            charts=charts,
            filters=ready_reports.get_filters(),
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        totals = {}
        expected_graph = Tables[test_data.name].value.get(
            TABLE_CHART_MAPPING.get(table.preset_slug)
        )
        for column in (
            Tables[test_data.name].value.get(table.preset_slug).columns_to_check
        ):
            actual_rows = prepare_actual_column_data(actual_table.rows, column)
            expected_rows, total = prepare_expected_column_data(
                login, test_data, column
            )
            totals[column.value] = total
            expected_graph = ready_reports.prepare_expected_graph_series(
                expected_graph, column, expected_rows
            )
            expected_rows, actual_rows = remove_last_date_rows(
                expected_rows, actual_rows
            )
            remove_zero_rewards(test_data, table, actual_rows)
            for expected_row in expected_rows[: len(actual_rows)]:
                assert (
                    expected_row in actual_rows
                ), f"Проверка строк таблицы со столбцом - {column.value}"
        ready_reports.assert_totals(actual_table, expected_totals=totals)
        ready_reports.assert_charts(actual_graph, expected_graph)


@allure.id(733044)
@allure.title("Проверка готовых отчетов (Таблица детализации маркета)")
@pytest.mark.parametrize("test_data", [TablesData.MARKET_DETAILS])
@flaky(max_runs=2)
def test_ready_reports_rewards_market_details(get_user_with_statistics_data, test_data):
    api_client, login, tables, _ = get_user_with_statistics_data
    ready_reports = ReadyReports(api_client=api_client, fake_login=login)
    for table in tables:
        actual_table = BasicStats(api_client=api_client, fake_login=login).get_table(
            _hash=table.hash,
            filters=ready_reports.get_filters(),
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        expected_table = ready_reports.get_expected_details_table(
            test_data=test_data,
            table_name=table.preset_slug,
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        actual_rows = convert_column_to_datetime(
            rows=[
                DetailsRowModel(**row.dict()) for row in flat_list(actual_table.rows)
            ],
            column="default_field_dt",
            datetime_format="%d.%m.%Y",
        )
        expected_rows = convert_column_to_datetime(
            rows=flat_list(expected_table.rows),
            column="default_field_dt",
            datetime_format="%d.%m.%Y",
        )
        expected_rows, actual_rows = remove_last_date_rows(expected_rows, actual_rows)
        remove_zero_rewards(test_data, table, actual_rows)
        for expected_row in expected_rows:
            assert (
                expected_row in actual_rows
            ), "Проверка строк таблицы с детализацией заказов"


@allure.id(732836)
@allure.title("Проверка готовых отчетов (Детализация заказов маркета)")
@pytest.mark.parametrize("test_data", [TablesData.MARKET_DETAILS])
@flaky(max_runs=2)
def test_ready_reports_order_details(get_user_with_statistics_data, test_data):
    api_client, login, tables, _ = get_user_with_statistics_data
    for table in tables:
        basic_stats = BasicStats(api_client=api_client, fake_login=login)
        actual_table = basic_stats.get_table(
            _hash=table.hash,
            filters=ReadyReports(api_client=api_client, fake_login=login).get_filters(),
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        if not actual_table:
            continue
        order_id = random.choice(actual_table.rows[0]).default_field_order_id
        actual_order_data = basic_stats.get_order_data(
            service_name=ServiceSelfBranch.MARKET.value, default_field_order_id=order_id
        )
        expected_order_data = prepare_expected_order_data(
            table_name=table.preset_slug, order_id=order_id
        )
        actual_order_data.order_content.items.sort(key=lambda x: x.amount.value)
        assert expected_order_data == actual_order_data, "Проверка детализации заказа"


@allure.id(734841)
@allure.title("Проверка готовых отчетов (Путешествия)")
@pytest.mark.parametrize(
    "test_data",
    [TablesData.TRAVEL_HOTEL, TablesData.TRAVEL_TRAIN, TablesData.TRAVEL_AVIA],
)
@flaky(max_runs=2)
def test_ready_reports_rewards_travel(get_user_with_statistics_data, test_data):
    api_client, login, tables, charts = get_user_with_statistics_data
    ready_reports = ReadyReports(api_client=api_client, fake_login=login)
    for table in tables:
        actual_table = BasicStats(api_client=api_client, fake_login=login).get_table(
            _hash=table.hash,
            filters=ready_reports.get_filters(),
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        actual_graph = BasicStats(api_client=api_client, fake_login=login).get_graph(
            table=table,
            charts=charts,
            filters=ready_reports.get_filters(),
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        totals = {}
        expected_graph = Tables[test_data.name].value.get(
            TABLE_CHART_MAPPING.get(table.preset_slug)
        )
        for column in (
            Tables[test_data.name].value.get(table.preset_slug).columns_to_check
        ):
            actual_rows = prepare_actual_column_data(actual_table.rows, column)
            expected_rows, total = ready_reports.prepare_expected_rows_and_total(
                column, test_data
            )
            totals[column.value] = total
            expected_graph = ready_reports.prepare_expected_graph_series(
                expected_graph, column, expected_rows
            )
            expected_rows, actual_rows = remove_last_date_rows(
                expected_rows, actual_rows
            )
            remove_zero_rewards(test_data, table, actual_rows)
            for expected_row in expected_rows[: len(actual_rows)]:
                assert (
                    expected_row in actual_rows
                ), f"Проверка строк таблицы со столбцом - {column.value}"
        ready_reports.assert_totals(actual_table, expected_totals=totals)
        ready_reports.assert_charts(actual_graph, expected_graph)


@allure.id(734840)
@allure.title("Проверка готовых отчетов (Таблица детализации путешествий)")
@pytest.mark.parametrize(
    "test_data",
    [
        TablesData.TRAVEL_HOTEL_DETAILS,
        TablesData.TRAVEL_TRAIN_DETAILS,
        TablesData.TRAVEL_AVIA_DETAILS,
    ],
)
@flaky(max_runs=2)
def test_ready_reports_rewards_travel_details(get_user_with_statistics_data, test_data):
    api_client, login, tables, _ = get_user_with_statistics_data
    ready_reports = ReadyReports(api_client=api_client, fake_login=login)
    for table in tables:
        actual_table = BasicStats(api_client=api_client, fake_login=login).get_table(
            _hash=table.hash,
            filters=ready_reports.get_filters(),
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        expected_table = ready_reports.get_expected_details_table(
            test_data=test_data,
            table_name=table.preset_slug,
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        actual_rows = convert_column_to_datetime(
            rows=[
                DetailsRowModel(**row.dict()) for row in flat_list(actual_table.rows)
            ],
            column="default_field_dt",
            datetime_format="%d.%m.%Y",
        )
        expected_rows = convert_column_to_datetime(
            rows=flat_list(expected_table.rows),
            column="default_field_dt",
            datetime_format="%d.%m.%Y",
        )
        expected_rows, actual_rows = remove_last_date_rows(expected_rows, actual_rows)
        remove_zero_rewards(test_data, table, actual_rows)
        for expected_row in expected_rows:
            assert (
                expected_row in actual_rows
            ), "Проверка строк таблицы с детализацией заказов"


@allure.id(734839)
@allure.title("Проверка готовых отчетов (Детализация заказов путешествий)")
@pytest.mark.parametrize(
    ("test_data", "statuses"),
    [
        (TablesData.TRAVEL_HOTEL_DETAILS, HOTEL_ORDERS_STATUSES),
        (TablesData.TRAVEL_TRAIN_DETAILS, TRAIN_ORDERS_STATUSES),
        (TablesData.TRAVEL_AVIA_DETAILS, TRAIN_ORDERS_STATUSES),
    ],
)
@flaky(max_runs=2)
def test_ready_reports_order_details_travel(
    get_user_with_statistics_data, test_data, statuses
):
    api_client, login, tables, _ = get_user_with_statistics_data
    for table in tables:
        basic_stats = BasicStats(api_client=api_client, fake_login=login)
        actual_table = basic_stats.get_table(
            _hash=table.hash,
            filters=ReadyReports(api_client=api_client, fake_login=login).get_filters(),
            period_in_days=DEFAULT_TIME_PERIOD,
        )
        if not actual_table:
            continue
        order_id = random.choice(actual_table.rows[0]).default_field_simple_order_id
        order_data_from_ch = get_order_data_from_ch(
            table.preset_slug, param="travel_order_id", order_id=order_id
        )[0]
        actual_order_data = basic_stats.get_order_data(
            service_name="travel",
            default_field_simple_order_id=order_id,
            booking_partner_name=order_data_from_ch.get("booking_partner_name"),
        )
        actual_order_data.order_amount.value = round(
            actual_order_data.order_amount.value
        )
        expected_order_data = prepare_expected_travel_order_data(
            table_name=table.preset_slug, order_id=order_id, statuses=statuses
        )
        assert expected_order_data == actual_order_data, "Проверка детализации заказа"


@allure.id(737108)
@allure.title("Проверка сохранения настроек графиков")
@pytest.mark.smoke
@pytest.mark.parametrize("test_data", [TablesData.MARKET_EFFICIENCY])
def test_graph_setting(get_user_with_statistics_data, test_data):
    api_client, login, tables, charts = get_user_with_statistics_data
    ready_reports = ReadyReports(api_client=api_client, fake_login=login)
    table_data = Tables[test_data.name].value
    expected_columns = table_data.get(tables[0].preset_slug).columns

    ready_reports.set_table_columns(charts[0].hash, expected_columns[:6])
    ready_reports.check_column_settings(charts[0].hash, turned_on=expected_columns[:6])
