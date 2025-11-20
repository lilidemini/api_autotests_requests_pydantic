import allure
import pytest

from common.common.base_enums import Environment
from common.core.intake.helpers import Intake
from common.core.intake.test_data import (
    DetailsIntakeTasks,
    IntakeTasks,
    VisitsIntakeTasks,
)
from config import conf


@allure.id(163898)
@allure.title("Проверка Intake таски {intake_task.name}")
@pytest.mark.skipif(
    conf.current_env != Environment.autotest_di,
    reason="На текущий момент тесты работают только на АТС",
)
@pytest.mark.parametrize("intake_task", IntakeTasks.get_all_intake_tasks())
@pytest.mark.parametrize("admin_user", [conf.users.administrator.login])
@pytest.mark.parametrize("n_latest_tables", [3])
@pytest.mark.no_rerun
def test_check_base_intake(get_dev_client, intake_task, admin_user, n_latest_tables):
    intake = Intake(
        api_client=get_dev_client, fake_login=admin_user, intake_task=intake_task
    )
    dates_range, yt_tables = intake.get_daily_date_range_for_n_latest_tables(
        n_latest=n_latest_tables
    )
    metric = [intake.get_metric_id()]
    intake_info = intake.run_intake(metric=metric, period=dates_range)
    intake.wait_until_intakes_completed(
        intake_list=intake_info.data.intake_launches_data
    )
    intake.compare_data_from_yt_and_ch(yt_tables=yt_tables)


@allure.id(163897)
@allure.title("Проверка Intake таски визитов {intake_task.name}")
@pytest.mark.skipif(
    conf.current_env != Environment.autotest_di,
    reason="На текущий момент тесты работают только на АТС",
)
@pytest.mark.parametrize("intake_task", VisitsIntakeTasks.get_all_intake_tasks())
@pytest.mark.parametrize("admin_user", [conf.users.administrator.login])
@pytest.mark.parametrize("n_latest_tables", [3])
@pytest.mark.no_rerun
def test_check_visit_intakes(get_dev_client, intake_task, admin_user, n_latest_tables):
    api_client = get_dev_client
    intake = Intake(
        api_client=api_client, fake_login=admin_user, intake_task=intake_task
    )
    dates_range, yt_tables = intake.get_daily_date_range_for_n_latest_tables(
        n_latest=n_latest_tables
    )
    metric = [intake.get_metric_id()]
    intake_info = intake.run_intake(metric=metric, period=dates_range)
    intake.wait_until_intakes_completed(
        intake_list=intake_info.data.intake_launches_data
    )
    intake.check_ch_data_is_not_null(yt_tables=yt_tables)


@allure.id(862915)
@allure.title("Проверка Intake таски деталей {intake_task.name}")
@pytest.mark.skipif(
    conf.current_env != Environment.autotest_di,
    reason="На текущий момент тесты работают только на АТС",
)
@pytest.mark.parametrize("intake_task", DetailsIntakeTasks.get_all_intake_tasks())
@pytest.mark.parametrize("admin_user", [conf.users.administrator.login])
@pytest.mark.parametrize("n_latest_tables", [3])
@pytest.mark.no_rerun
def test_check_details_intake(get_dev_client, intake_task, admin_user, n_latest_tables):
    api_client = get_dev_client
    intake = Intake(
        api_client=api_client, fake_login=admin_user, intake_task=intake_task
    )
    dates_range, yt_tables = intake.get_daily_date_range_for_n_latest_tables(
        n_latest=n_latest_tables
    )
    metric = [intake.get_metric_id()]
    intake_info = intake.run_intake(metric=metric, period=dates_range)
    intake.wait_until_intakes_completed(
        intake_list=intake_info.data.intake_launches_data
    )
    intake.compare_travel_details(yt_tables=yt_tables)
