import re

from datetime import datetime

import allure

from common.common.ch_actions import get_ch_data
from common.common.utills import flat_list
from common.core.clids.test_data import ClidType
from common.services.test_data import Service
from common.statistics.models import (
    BlockWithHashModel,
    RowModel,
)
from common.statistics.test_data.columns import (
    COLUMNS_TO_CHECK,
    Columns,
)
from common.statistics.test_data.tables import (
    DEFAULT_TIME_PERIOD,
    Tables,
    TablesData,
)
from common.statistics.utils import (
    check_page_has_valid_contract,
    convert_reward_to_float,
    format_reward,
)
from common.users.db_actions import User
from common.users.test_data import get_fake_login_user


@allure.step("Сбор реальных значений столбца {column}")
def prepare_actual_column_data(actual_rows: list, column: Columns):
    actual_data = []
    for row in flat_list(actual_rows):
        date = re.search(
            r"[0-9]{2}(.+)[0-9]{2}(.+)[0-9]{4}", row.default_field_dt
        ).group(0)
        actual_data.append(
            (
                datetime.strptime(date, "%d.%m.%Y").date(),
                row.__getattribute__(column.value),
            )
        )
    return actual_data


@allure.step("Получение значений столбца {column} из CH")
def get_column_data_from_ch(
    login: str, test_data: TablesData, column: Columns, clid_type: ClidType = None
):
    exp_column = COLUMNS_TO_CHECK.get(column)
    return get_ch_data(
        User(structure=get_fake_login_user(login)),
        columns=exp_column.columns,
        type_stats=exp_column.type_stats,
        period_in_days=DEFAULT_TIME_PERIOD,
        service_id=test_data.value.service.value,
        clid_type=clid_type,
    )


@allure.step("Сбор ожидаемых значений столбца {column}")
def prepare_expected_column_data(
    login: str, test_data: TablesData, column: Columns, clid_type: ClidType = None
):
    ch_data = get_column_data_from_ch(login, test_data, column, clid_type)
    exp_column = COLUMNS_TO_CHECK.get(column)
    ch_data = (
        remove_rows_wo_contract(ch_data)
        if test_data.value.service == Service.MARKET
        else ch_data
    )
    column_data = [
        (
            row["dt"],
            format_reward(
                reward=row[exp_column.columns[0]], currency=row.get("currency")
            ),
        )
        for row in ch_data
        if row[exp_column.columns[0]] > 0
    ]
    total = sum(row[exp_column.columns[0]] for row in ch_data)
    total = (
        format_reward(reward=total, currency=ch_data[0].get("currency"))
        if total
        else None
    )
    return column_data, total


def remove_rows_wo_contract(ch_data):
    page_ids = {row["page_id"] for row in ch_data}
    page_ids_with_contract = [
        _id for _id in page_ids if check_page_has_valid_contract(_id)
    ]
    return [
        row
        for row in ch_data
        if row.get("page_id") in page_ids_with_contract or row.get("trial") == 1
    ]


def check_contract_for_reward(column: str, row: dict):
    return (
        check_page_has_valid_contract(row["page_id"])
        if column in ("partner_reward", "turnover")
        else True
    )


def convert_column_to_datetime(rows: list, column: str, datetime_format: str):
    [
        row.__setattr__(
            column,
            datetime.strptime(row.default_field_dt.split(" ")[0], datetime_format),
        )
        for row in rows
    ]
    return rows


def remove_zero_rewards(
    test_data: TablesData, table: BlockWithHashModel, actual_rows: list[RowModel]
):
    test_data = Tables.get_table_data_by_name(name=test_data.name).value.get(
        table.preset_slug
    )
    for column in test_data.columns_to_check:
        for row in actual_rows:
            if hasattr(row, column.value) and not convert_reward_to_float(
                getattr(row, column.value)
            ):
                setattr(row, column.value, None)
