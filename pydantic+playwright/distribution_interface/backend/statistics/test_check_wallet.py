import allure
import pytest

from common.common.roles import Role
from common.statistics.helpers.basic_stats import BasicStats
from common.statistics.helpers.ready_reports import ReadyReports
from common.statistics.test_data.tables import TablesData
from flaky import flaky


@allure.id(17968)
@allure.title("Проверка доступности кошелька под ролью {role.value}")
@pytest.mark.smoke
@pytest.mark.parametrize("role", Role.get_partner_roles())
def test_check_wallet(get_user_to_check_wallet, role):
    api_client, user = get_user_to_check_wallet
    BasicStats(api_client=api_client, fake_login=user).get_wallet_result()


@allure.id(815208)
@allure.title("Проверка отображения вознаграждения в кошельке")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "test_data",
    [
        TablesData.MARKET,
        TablesData.TRAVEL,
        TablesData.TAXI,
    ],
)
@flaky(max_runs=2)
def test_check_reward_in_wallet(get_user_with_statistics_to_check_wallet, test_data):
    api_client, login, table = get_user_with_statistics_to_check_wallet
    basic_stat = BasicStats(
        api_client=api_client,
        fake_login=login,
        ready_reports=ReadyReports(api_client=api_client, fake_login=login),
    )
    partner_reward = basic_stat.get_partner_reward_for_wallet(table)
    wallet = basic_stat.get_wallet_value()
    assert (
        wallet == partner_reward
    ), "Значение кошелька не совпадает с общим вознаграждением"
