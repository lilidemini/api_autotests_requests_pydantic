import re

from datetime import datetime

import allure

from common.common.ch_actions import (
    get_ch_data,
    get_order_data_from_ch,
    get_order_items_cost_from_ch,
    get_page_contracts,
)
from common.common.utills import (
    format_number_to_str,
    round_decimal,
)
from common.statistics.models import (
    BlocksModel,
    DescriptionModel,
    FilterModel,
    ItemsModel,
    OrderContentModel,
    OrderData,
    RewardModel,
    StatisticsTestData,
    TableData,
    TableInfo,
)
from common.statistics.test_data.columns import ALL_FIELDS
from common.statistics.test_data.orders import (
    MULTI_ORDER_DESCRIPTION,
    ORDER_CONTENT_DESCRIPTION,
    ORDERS_STATUSES,
)
from common.statistics.test_data.tables import (
    CURRENCY,
    DAYS,
    TablesData,
)
from common.users.db_actions import User


@allure.step("Сбор данных о пользователе для проверки суммарных значений таблицы")
def prepare_expected_table_total(expected_table: TableData, results: list):
    fields = list(
        {
            fields: result
            for fields, result in expected_table.totals[0][0].dict().items()
            if result is not None
        }.keys()
    )
    for field, result in get_total_params(fields, results).items():
        expected_table.totals[0][0].__setattr__(field, result)


@allure.step("Сбор данных о заказе для проверки детализации")
def prepare_expected_order_data(table_name: str, order_id: int):
    order_data_from_ch = get_order_data_from_ch(table_name, order_id)[0]
    order_status_id = order_data_from_ch["order_status_id"]
    partner_reward = get_order_partner_reward(
        order_data_from_ch["page"], order_data_from_ch["partner_reward"]
    )
    currency = CURRENCY.get(order_data_from_ch["currency"])
    status = ORDERS_STATUSES.get(order_status_id)

    items = [
        ItemsModel(
            reward=RewardModel(
                value=get_order_partner_reward(
                    order_data_from_ch["page"], order_item["partner_reward"][0]
                ),
                currency=currency,
            ),
            amount=RewardModel(value=order_item["billed_cost"][0], currency=currency),
        )
        for order_item in get_order_items_cost_from_ch(order_id)
    ]
    items.sort(key=lambda x: x.amount.value)
    return OrderData(
        number=order_id,
        created=order_data_from_ch["dt"].strftime("%Y-%m-%dT%H:%M:%S+03:00"),
        is_first_order=bool(order_data_from_ch["is_first_order"]),
        multi_order_description=MULTI_ORDER_DESCRIPTION
        if order_data_from_ch["multi_order_id"]
        else None,
        status=status,
        partner_reward=RewardModel(value=partner_reward, currency=currency),
        order_amount=RewardModel(
            value=round_decimal(order_data_from_ch["turnover"]), currency=currency
        ),
        paid_promo_amount=RewardModel(
            value=round_decimal(order_data_from_ch["paid_promo_amount"] / 100),
            currency=currency,
        ),
        order_content=OrderContentModel(
            description=DescriptionModel(
                text=ORDER_CONTENT_DESCRIPTION.get(order_status_id)
            ),
            items=items,
        ),
    )


@allure.step("Сбор данных о заказе для проверки детализации")
def prepare_expected_travel_order_data(table_name: str, order_id: int, statuses: dict):
    order_data_from_ch = get_order_data_from_ch(
        table_name, order_id, "travel_order_id"
    )[0]
    partner_reward = round_decimal(order_data_from_ch["partner_reward"])
    currency = CURRENCY.get(order_data_from_ch["currency"])
    if order_data_from_ch.get("status") == 1:
        check_in = order_data_from_ch["check_in"]
        check_out = order_data_from_ch["check_out"]
        if check_out and check_out <= datetime.date(datetime.now()):
            status = statuses.get(4)
        elif check_in and check_in <= datetime.date(datetime.now()):
            status = statuses.get(0)
        else:
            status = statuses.get(1)
    else:
        status = statuses.get(order_data_from_ch.get("status"))
    return OrderData(
        number=order_id,
        created=order_data_from_ch["dt"].strftime("%Y-%m-%d"),
        status=status,
        partner_reward=RewardModel(value=partner_reward, currency=currency),
        order_amount=RewardModel(
            value=round(
                float(order_data_from_ch["partner_reward"])
                / order_data_from_ch["commission"]
            ),
            currency=currency,
        ),
    )


@allure.step("Получение суммарных значений таблицы")
def get_total_params(fields: list, results):
    total_reward = sum_partner_rewards(
        results=results, currency=results[0].get("currency")
    )
    total_params = {
        "default_fixed_partner_reward_metric": total_reward,
        "mmarketapprovedordersstatistics_partner_wo_nds": total_reward,
        "mmarketcreatedordersstatistics_partner_wo_nds": total_reward,
        "marketordersstatistics_partner_wo_nds_alt": total_reward,
    }
    return {field: total_params[field] for field in fields if field in total_params}


@allure.step("Получение значений строк таблицы")
def get_row_params(fields: list, result, user, test_data: TablesData):
    partner_reward = get_partner_reward(result, currency=result.get("currency"))
    fields_mapping = {
        "default_field_dt": f"{result['dt'].strftime('%d.%m.%Y')}, {DAYS[result['dt'].weekday()]}",
        "default_field_pack_domain": result.get("pack_domain"),
        "default_fixed_partner_reward_metric": partner_reward,
        "default_field_clid": result.get("clid"),
        "default_field_clid_type_id": user.get_clid_type_id(
            program_id=test_data.value.service.value, type_id=result.get("clid_type_id")
        ),
        "default_field_vid": result.get("vid"),
        "default_field_order_id": result.get("order_id"),
        "mmarketcreatedordersstatistics_orders": result.get("count_1"),
        "mmarketcreatedordersstatistics_partner_wo_nds": partner_reward,
        "marketordersstatistics_partner_wo_nds": partner_reward,
    }
    return {
        field.field: fields_mapping[field.field]
        for field in fields
        if field.field in fields_mapping
    }


@allure.step("Получение значений строк таблицы")
def get_details_row_params(fields: list, result, user, test_data: TablesData):
    partner_reward = get_partner_reward(result, currency=result.get("currency"))
    fields_mapping = {
        "default_field_dt": result["dt"]
        .strftime("%d.%m.%Y %H:%M")
        .replace(" 00:00", ""),
        "default_field_pack_domain": result.get("pack_domain"),
        "default_field_clid": result.get("clid"),
        "default_field_clid_type_id": user.get_clid_type_id(
            program_id=test_data.value.service.value, type_id=result.get("clid_type_id")
        ),
        "default_field_vid": result.get("vid"),
        "default_field_order_id": result.get("order_id"),
        "default_field_simple_order_id": result.get("travel_order_id"),
        "mmarketcreatedordersstatistics_orders": result.get("count_1"),
        "mmarketcreatedordersstatistics_partner_wo_nds": partner_reward,
        "marketordersstatistics_all_wo_nds": get_turnover(
            result, currency=result.get("currency")
        ),
        "marketordersstatistics_partner_wo_nds": partner_reward,
        "traveldetails_hotel_partner_wo_nds": partner_reward,
        "traveldetails_hotel_commission": get_commission(result),
        "traveldetails_avia_partner_wo_nds": partner_reward,
    }
    return {
        field.field: fields_mapping[field.field]
        for field in fields
        if field.field in fields_mapping
    }


@allure.step("Подсчет комиссии")
def get_commission(result):
    if result.get("commission"):
        return f"{round_decimal(result.get('commission') * 100)}%"
    return None


@allure.step("Подсчет вознаграждения")
def get_partner_reward(result, currency=None):
    if check_page_has_valid_contract(result["page"]):
        return sum_partner_rewards(results=[result], currency=currency)
    return None


@allure.step("Подсчет вознаграждения за заказ")
def get_order_partner_reward(page_id: int, partner_reward: float):
    if check_page_has_valid_contract(page_id):
        return round_decimal(partner_reward)
    return 0.0


@allure.step("Проверка наличия действующего контракта")
def check_page_has_valid_contract(page_id: int) -> list[dict]:
    contracts = get_page_contracts(page_id)
    return contracts and [
        contract
        for contract in contracts
        if contract["date_end"] > datetime.now().date()
    ]


@allure.step("Суммирование вознаграждений")
def sum_partner_rewards(results, currency=None):
    return format_reward(
        sum(result["partner_reward"] for result in results), currency=currency
    )


@allure.step("Подсчет общего вознаграждения")
def get_turnover(result, currency=None):
    if result.get("turnover") is not None:
        return format_reward(result.get("turnover"), currency=currency)
    return None


def format_reward(reward, currency=None):
    reward = round_decimal(value=reward)
    reward = format_number_to_str(reward) if reward else reward
    if currency:
        reward = f"{reward} {CURRENCY.get(currency)}"
    return reward


def convert_reward_to_float(reward):
    if not reward:
        return None
    money_pattern = r"[₽|€|$|%]"
    if bool(re.search(money_pattern, reward)):
        return float("".join(re.sub(money_pattern, "", reward).split()))
    return float(reward.replace(" ", ""))


def get_currency_id(value: str):
    return next(iter(_id for _id, symbol in CURRENCY.items() if symbol == value))


@allure.step("Получение данных статистики из CH")
def get_expected_ch_data(
    user: User, period_in_days: int, expected_table: TableInfo, test_data: TablesData
):
    return (
        get_ch_data(
            user,
            columns=ALL_FIELDS,
            type_stats=expected_table.type_stats,
            period_in_days=period_in_days,
            service_id=test_data.value.service.value,
        ),
        expected_table,
    )


@allure.step("Удаление строк с последней датой")
def remove_last_date_rows(expected_rows: list, actual_rows: list):
    if not actual_rows:
        return expected_rows, actual_rows
    if isinstance(actual_rows[0], tuple):
        last_data = [row[0] for row in actual_rows][-1:][0]
        actual_rows = [row for row in actual_rows if row[0] > last_data]
        expected_rows = [row for row in expected_rows if row[0] > last_data]
    else:
        last_data = [row.default_field_dt for row in actual_rows][-1:][0]
        actual_rows = [row for row in actual_rows if row.default_field_dt > last_data]
        expected_rows = [
            row for row in expected_rows if row.default_field_dt > last_data
        ]
    return expected_rows, actual_rows


@allure.step("Проставление нужных параметров для настройки колонок таблицы")
def set_columns_filters(fields: list, expected_columns: list):
    for field in fields:
        field.value = field.id in [column.field for column in expected_columns]
    to_add = [
        column
        for column in expected_columns
        if column.field not in [field.id for field in fields]
    ]
    fields.extend(
        FilterModel(id=field.field, label=field.label, value=True, type="checkbox")
        for field in to_add
    )


@allure.step("Проставление всех параметров для настройки колонок таблицы")
def set_all_columns_filters(fields: list):
    for field in fields:
        field.value = True


@allure.step("Проставление значения фильтра временного промежутка")
def set_fixed_period_filter(filters: list[BlocksModel], period_in_days: int | str):
    fixed_period_filter = next(
        field for field in next(iter(filters)).fields if field.id == "fixed_period"
    )
    selected_choice = next(
        choice
        for choice in fixed_period_filter.choices
        if str(period_in_days) in choice.slug
    ).id
    fixed_period_filter.value = selected_choice


@allure.step(
    "Проставление значений фильтров для таблицы с вознаграждениями пользователей за период"
)
def set_financial_filters(
    blocks: list[BlocksModel],
    data_from: str,
    data_to: str,
    test_data: StatisticsTestData,
):
    _set_data(blocks, data_from, data_to)
    _set_measures(blocks, label="partner_reward", values=test_data.partner_rewards)
    _set_measures(blocks, label="All turnover", values=test_data.turnovers)
    _set_measures(blocks, label="analitics", values=test_data.analitics)
    _set_measures(blocks, label="Metrics", values=test_data.metrics)
    _set_login_filters(blocks)


def _set_data(blocks: list[BlocksModel], data_from: str, data_to: str):
    block = next(block for block in blocks if block.id == "filters")
    field = next(field for field in block.fields if field.id == "period")
    field.value = f"{data_from}-{data_to}"


def _set_measures(blocks: list[BlocksModel], label: str, values: list[str]):
    block = next(block for block in blocks if block.id == "measures")
    field = next(field for field in block.fields if field.id == label)
    for reward in [val for val in field.value if val["id"] in values]:
        reward["value"] = True


def _set_login_filters(blocks: list[BlocksModel]):
    block = next(block for block in blocks if block.id == "conditional_filters")
    field = next(field for field in block.fields if field.id == "Partners")
    user_login_container = next(
        val
        for val in field.value
        if val["id"] == "default_constructor_field_user_login_container"
    )
    login = next(
        val
        for val in user_login_container["value"]
        if val["id"] == "default_constructor_field_user_login_group"
    )
    login["value"] = True
