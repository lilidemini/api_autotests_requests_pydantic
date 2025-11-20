from enum import Enum

from common.statistics.models import ColumnModel

ALL_FIELDS = [
    "dt",
    "clid",
    "clid_type_id",
    "currency",
    "pack_domain",
    "page",
    "partner_reward",
    "vid",
    "count_1",
]
DEFAULT_FIELDS = ["dt", "page_id", "vid"]

DEFAULT_COLUMNS = [
    ColumnModel(field="default_field_dt", label="Дата"),
    ColumnModel(field="default_field_pack_domain", label="Домен пакета"),
    ColumnModel(field="default_field_clid", label="Clid"),
    ColumnModel(field="default_field_clid_type_id", label="Тип клида"),
    ColumnModel(field="default_field_vid", label="VID"),
]


class Columns(Enum):
    DEFAULT_PARTNER_REWARD = "default_fixed_partner_reward_metric"
    WIDGET_CLICKS = "mmarketpartnerwidgetstatistics_widget_clicks"
    WIDGET_SHOWS = "mmarketpartnerwidgetstatistics_widget_shows"
    WIDGET_VISITS = "mmarketwidgetvisitsstatistics_widget_visits"
    CTR_WIDGET = "mmarketpartnerwidgetstatistics_ctr_market_widget"
    CREATED_ORDERS = "mmarketcreatedordersstatistics_orders"
    CREATED_ORDERS_REWARD = "mmarketcreatedordersstatistics_partner_wo_nds"
    APPROVED_ORDERS = "mmarketapprovedordersstatistics_orders"
    APPROVED_ORDERS_REWARD = "mmarketapprovedordersstatistics_partner_wo_nds"
    ORDER_REWARD = "marketordersstatistics_partner_wo_nds"
    ALL_ORDER_REWARD = "marketordersstatistics_all_wo_nds"
    ALT_ORDER_REWARD = "marketordersstatistics_partner_wo_nds_alt"
    APPROVED_HOTEL_ORDERS = "mtravelapprovedordershotel_orders"
    APPROVED_HOTEL_REWARD = "mtravelapprovedordershotel_partner_wo_nds"
    DETAILS_HOTEL_REWARD = "traveldetails_hotel_partner_wo_nds"
    DETAILS_HOTEL_COMMISSION = "traveldetails_hotel_commission"
    HOTEL_VISITS = "mtravelcreatedordershotel_visits"
    CREATED_HOTEL_ORDERS = "mtravelcreatedordershotel_orders"
    HOTEL_VISITS_TO_ORDER = "mtravelcreatedordershotel_conversion_visits_to_order"
    CREATED_HOTEL_REWARD = "mtravelcreatedordershotel_partner_wo_nds"
    TRAIN_ORDERS = "mtravelapprovedorderstrain_orders"
    TRAIN_REWARD = "mtravelapprovedorderstrain_partner_wo_nds"
    TRAIN_DETAILS_REWARD = "traveldetails_train_partner_wo_nds"
    TRAIN_VISITS = "mtravelcreatedorderstrain_visits"
    CREATED_TRAIN_ORDERS = "mtravelcreatedorderstrain_orders"
    TRAIN_VISITS_TO_ORDER = "mtravelcreatedorderstrain_conversion_visits_to_order"
    CREATED_TRAIN_REWARD = "mtravelcreatedorderstrain_partner_wo_nds"
    APPROVED_AVIA_ORDERS = "mtravelapprovedordersavia_orders"
    APPROVED_AVIA_REWARD = "mtravelapprovedordersavia_partner_wo_nds"
    AVIA_DETAILS_REWARD = "traveldetails_avia_partner_wo_nds"
    AVIA_VISITS = "mtravelcreatedordersavia_visits"
    CREATED_AVIA_ORDERS = "mtravelcreatedordersavia_orders"
    AVIA_VISITS_TO_ORDER = "mtravelcreatedordersavia_conversion_visits_to_order"
    CREATED_AVIA_REWARD = "mtravelcreatedordersavia_partner_wo_nds"


COLUMNS_TO_CHECK = {
    Columns.WIDGET_CLICKS: ColumnModel(
        columns=["count_1", "dt", *DEFAULT_FIELDS], type_stats=[10]
    ),
    Columns.WIDGET_VISITS: ColumnModel(
        columns=["count_1", *DEFAULT_FIELDS], type_stats=[27]
    ),
    Columns.WIDGET_SHOWS: ColumnModel(
        columns=["count_2", *DEFAULT_FIELDS], type_stats=[10]
    ),
    Columns.CREATED_ORDERS: ColumnModel(
        columns=["count_1", *DEFAULT_FIELDS], type_stats=[23]
    ),
    Columns.CTR_WIDGET: None,
    Columns.ALL_ORDER_REWARD: ColumnModel(
        columns=["turnover", "currency", "trial", *DEFAULT_FIELDS], type_stats=[24]
    ),
    Columns.ORDER_REWARD: ColumnModel(
        columns=["partner_reward", "currency", "trial", *DEFAULT_FIELDS],
        type_stats=[26],
    ),
    Columns.APPROVED_ORDERS: ColumnModel(
        columns=["count_1", *DEFAULT_FIELDS], type_stats=[24]
    ),
    Columns.APPROVED_ORDERS_REWARD: ColumnModel(
        columns=["partner_reward", "currency", "trial", *DEFAULT_FIELDS],
        type_stats=[24],
    ),
    Columns.CREATED_ORDERS_REWARD: ColumnModel(
        columns=["partner_reward", "currency", "trial", *DEFAULT_FIELDS],
        type_stats=[23],
    ),
    Columns.APPROVED_HOTEL_ORDERS: ColumnModel(
        columns=["count_1", "country", *DEFAULT_FIELDS], type_stats=[31]
    ),
    Columns.APPROVED_HOTEL_REWARD: ColumnModel(
        columns=["partner_reward", "country", "currency", "trial", *DEFAULT_FIELDS],
        type_stats=[31],
    ),
    Columns.DETAILS_HOTEL_REWARD: ColumnModel(
        columns=["count_1", "dt", "trial"], type_stats=[10]
    ),
    Columns.DETAILS_HOTEL_COMMISSION: ColumnModel(
        columns=["count_1", "dt"], type_stats=[10]
    ),
    Columns.HOTEL_VISITS: ColumnModel(
        columns=["count_1", "country", *DEFAULT_FIELDS], type_stats=[40]
    ),
    Columns.CREATED_HOTEL_ORDERS: ColumnModel(
        columns=["count_1", "country", *DEFAULT_FIELDS], type_stats=[28]
    ),
    Columns.HOTEL_VISITS_TO_ORDER: ColumnModel(
        columns=["count_1", "dt"], type_stats=[10]
    ),
    Columns.CREATED_HOTEL_REWARD: ColumnModel(
        columns=["partner_reward", "country", "currency", "trial", *DEFAULT_FIELDS],
        type_stats=[28],
    ),
    Columns.TRAIN_ORDERS: ColumnModel(
        columns=["count_1", "dt", "country", "page_id", "vid"], type_stats=[32]
    ),
    Columns.TRAIN_REWARD: ColumnModel(
        columns=["partner_reward", "country", "currency", "trial", *DEFAULT_FIELDS],
        type_stats=[32],
    ),
    Columns.TRAIN_DETAILS_REWARD: ColumnModel(
        columns=["count_1", "dt", "trial"], type_stats=[10]
    ),
    Columns.TRAIN_VISITS: ColumnModel(
        columns=["count_1", *DEFAULT_FIELDS], type_stats=[41]
    ),
    Columns.CREATED_TRAIN_ORDERS: ColumnModel(
        columns=["count_1", *DEFAULT_FIELDS], type_stats=[29]
    ),
    Columns.TRAIN_VISITS_TO_ORDER: ColumnModel(
        columns=["count_1", "dt"], type_stats=[10]
    ),
    Columns.CREATED_TRAIN_REWARD: ColumnModel(
        columns=["partner_reward", "currency", "trial", *DEFAULT_FIELDS],
        type_stats=[29],
    ),
    Columns.APPROVED_AVIA_ORDERS: ColumnModel(
        columns=["count_1", "country", *DEFAULT_FIELDS], type_stats=[33]
    ),
    Columns.APPROVED_AVIA_REWARD: ColumnModel(
        columns=["partner_reward", "country", "currency", "trial", *DEFAULT_FIELDS],
        type_stats=[33],
    ),
    Columns.AVIA_DETAILS_REWARD: ColumnModel(
        columns=["count_1", "dt", "trial"], type_stats=[10]
    ),
    Columns.AVIA_VISITS: ColumnModel(
        columns=["count_1", "country", *DEFAULT_FIELDS], type_stats=[42]
    ),
    Columns.CREATED_AVIA_ORDERS: ColumnModel(
        columns=["count_1", *DEFAULT_FIELDS], type_stats=[30]
    ),
    Columns.AVIA_VISITS_TO_ORDER: ColumnModel(
        columns=["count_1", "dt", "page_id"], type_stats=[10]
    ),
    Columns.CREATED_AVIA_REWARD: ColumnModel(
        columns=["partner_reward", "currency", "trial", *DEFAULT_FIELDS],
        type_stats=[30],
    ),
}
