import allure
import pytest

from common.common.api_client import ApiClient
from common.common.db_utils_actions import (
    CacheType,
    invalidate_cache,
)
from common.common.roles import Role
from common.statistics.helpers.ready_reports import ReadyReports
from common.statistics.test_data.tables import Tables
from common.users.db_actions import User


@pytest.fixture
def get_user_with_statistics_data(get_user_with_statistics, test_data):
    api_client, login = get_user_with_statistics
    with allure.step(f"Получение таблиц статистики для пользователя - {login}"):
        ready_reports = ReadyReports(api_client=api_client, fake_login=login)
        table_data = Tables[test_data.name].value
        tables_and_charts = [
            item
            for item in ready_reports.get_tables(
                slug=test_data.value.slug, to_check=test_data.value.tables_to_check
            )
            if item.preset_slug in table_data
        ]
        tables = [
            table for table in tables_and_charts if "chart" not in table.preset_slug
        ]
        charts = [table for table in tables_and_charts if "chart" in table.preset_slug]
        for table in tables:
            ready_reports.set_table_columns(
                _hash=table.hash,
                expected_columns=table_data.get(table.preset_slug).columns,
            )
    return api_client, login, tables, charts


@pytest.fixture
def get_user_with_statistics_to_check_wallet(get_user_with_statistics, test_data):
    api_client, login = get_user_with_statistics
    invalidate_cache(login=login, cache_type=CacheType.WALLET)
    with allure.step(f"Получение таблицы вознаграждения для пользователя - {login}"):
        ready_reports = ReadyReports(api_client=api_client, fake_login=login)
        table, service_tables = ready_reports.get_table_for_wallet(
            slug=test_data.value.slug
        )
        ready_reports.set_table_columns(_hash=table.hash)
        for service_table in service_tables:
            ready_reports.set_table_columns(_hash=service_table.hash)
    return api_client, login, table


@pytest.fixture
def get_user_to_check_wallet(
    get_dev_client: ApiClient, role: Role
) -> tuple[ApiClient, str]:
    user = User.get_user_by_role(role=role)
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, user
