from dataclasses import fields

from common.common.db_client import DbClient
from common.core.intake.test_data import (
    MONEY_METRIC_MULTIPLIER,
    TravelCategories,
    TravelOrderStatus,
)
from common.pg_queries.queries import ClidsQueries

from distribution_interface.backend.appform.test_data import RESIDENT_COUNTRY


def get_float_field_type_value(value):
    return round(float(value or 0) * MONEY_METRIC_MULTIPLIER / 100)


def get_country_value(value):
    if value and value.replace('"', "") == RESIDENT_COUNTRY.label:
        return 225
    return -3


def get_state_category_value(field_name, value):
    return (
        TravelOrderStatus[value].value
        if field_name == "state"
        else TravelCategories[value.upper()].value
    )


def get_clid_vid_value(field_name, value):
    if value:
        value = int(value) if field_name == "clid" else value.strip()
    return value


def get_float_value(field_type, value):
    if "float" in field_type:
        value = get_float_field_type_value(value)
    return value or None


def set_attributes(field, vlu):
    field_type = str(field.type)
    field_name = field.name
    value = getattr(vlu, field_name)
    match field_name:
        case "partner_payment_no_vat" | "partner_payment_no_vat_max":
            value = (
                round(float(value / 100) * MONEY_METRIC_MULTIPLIER / 100)
                if value
                else None
            )
        case "vid" | "clid":
            value = get_clid_vid_value(field_name, value)
        case "state" | "category":
            value = get_state_category_value(field_name, value)
        case "country" | "country_type":
            value = get_country_value(value)
        case "is_first_order":
            value = value or False
        case _:
            value = get_float_value(field_type, value)
    setattr(vlu, field_name, value)


def yt_data_formatter(vlu):
    for field in fields(vlu):
        set_attributes(field, vlu)
    return vlu


def ch_data_formatter(vlu):
    for field in fields(vlu):
        field_type = str(field.type)
        field_name = field.name
        value = getattr(vlu, field_name)
        if not value and "bool" not in field_type:
            setattr(vlu, field_name, None)
        elif "float" in field_type:
            setattr(
                vlu, field_name, round(float(value) * MONEY_METRIC_MULTIPLIER / 100)
            )
        elif field_name == "vid" and value == "-1":
            setattr(vlu, field_name, None)
        elif field_name in (
            "date",
            "dt",
            "created_at",
            "updated_at",
            "check_in",
            "check_out",
        ):
            setattr(vlu, field_name, value.strftime("%Y-%m-%d"))
    return vlu


def merged_orders(orders: list) -> list:
    if not orders:
        return orders
    temp_dct = {}
    float_fields = [
        field.name for field in fields(orders[0]) if "float" in str(field.type)
    ]
    for order in orders:
        key = "_".join(
            [
                str(getattr(order, field.name))
                for field in fields(order)
                if "float" not in str(field.type)
            ]
        )
        if temp_dct.get(key):
            for field in float_fields:
                value_temp = getattr(temp_dct[key], field)
                value = value_temp + getattr(order, field) if value_temp else None
                setattr(temp_dct[key], field, value)
            continue
        if any(getattr(order, field) for field in float_fields):
            temp_dct[key] = order
    return [v for _, v in temp_dct.items()]


def remove_clids_not_from_distribution(orders: list) -> list:
    temp_orders = []
    with DbClient() as db:
        temp_orders.extend(
            order
            for order in orders
            if db.get_first_value(query=ClidsQueries.CLID.get_query(clid=order.clid))
        )
    return temp_orders
