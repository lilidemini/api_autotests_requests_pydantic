import re

from enum import (
    Enum,
    IntEnum,
    unique,
)

from common.core.intake.yt_models import (
    ApprovedAviaOrdersTravel,
    ApprovedHotelOrdersTravel,
    ApprovedOrdersMarket,
    ApprovedTrainOrdersTravel,
    CreatedOrdersMarket,
    MarketVisits,
    OrdersByCategories,
    TravelDetails,
    TravelVisits,
)
from config import conf


@unique
class TravelOrderStatus(IntEnum):
    CREATED = 0
    HOLD = 1
    CONFIRMED = 2
    CANCELLED = 3
    CHECK_IN = 4
    CHECK_OUT = 5


@unique
class TravelCategories(IntEnum):
    HOTELS = 34
    TRAIN = 35
    AVIA = 36


class TypeStat(IntEnum):
    CREATED_ORDERS_MARKET = 23
    APPROVED_ORDERS_MARKET = 24
    ORDERS_BY_CATEGORIES_MARKET = 26
    APPROVED_HOTEL_ORDERS_TRAVEL = 31
    APPROVED_TRAIN_ORDERS_TRAVEL = 32
    APPROVED_AVIA_ORDERS_TRAVEL = 33
    DETAILS_TRAVEL_HOTELS = TravelCategories.HOTELS
    DETAILS_TRAVEL_TRAIN = TravelCategories.TRAIN
    DETAILS_TRAVEL_AVIA = TravelCategories.AVIA
    REVENUE_BUSINESS = 37
    MARKET_VISITS = 27
    TRAVEL_HOTELS_VISITS = 40
    TRAVEL_TRAIN_VISITS = 41
    TRAVELS_AVIA_VISITS = 42


class BaseIntake(Enum):
    def __init__(self, *dct) -> None:
        self.result = dct[0]
        self.metric_label = self.result["metric_label"]
        self.pay_type_id = self.result["pay_type_id"]
        self.ch_type_stat = self.result["ch_type_stat"]
        self.yt_path = self.result["yt_path"]
        self.ch_fields = self.result["ch_fields"]
        self.structure = self.result["structure"]

    def get_intake_task(self):
        env = re.sub(r"_di|_pb", "", conf.current_env)
        self.yt_path = self.yt_path.format(env_type=env)
        return self

    @classmethod
    def get_all_intake_tasks(cls):
        return [task.get_intake_task() for task in cls]


@unique
class IntakeTasks(BaseIntake):
    CREATED_ORDERS_MARKET = dict(
        metric_label="(80001) Заказы Маркета (Созданные) (Заказы маркета (Созданные))",
        pay_type_id=80001,
        ch_type_stat=TypeStat.CREATED_ORDERS_MARKET,
        yt_path="//home/distribution-statistics/test/autotests/intake-tests-tables/{env_type}/market/created",
        ch_fields=[
            "clid",
            "vid",
            "promocode",
            "dt",
            "is_first_orders",
            "partner_reward",
        ],
        structure=CreatedOrdersMarket,
    )
    APPROVED_ORDERS_MARKET = dict(
        metric_label="(80002) Заказы Маркета (Подтверждённые) (Заказы маркета (Подтверждённые))",
        pay_type_id=80002,
        ch_type_stat=TypeStat.APPROVED_ORDERS_MARKET,
        yt_path="//home/distribution-statistics/test/autotests/intake-tests-tables/{env_type}/market/approved",
        ch_fields=[
            "clid",
            "vid",
            "promocode",
            "dt",
            "is_first_orders",
            "partner_reward",
        ],
        structure=ApprovedOrdersMarket,
    )
    ORDERS_BY_CATEGORIES_MARKET = dict(
        metric_label="(80003) Заказы Маркета по категориям (Заказы маркета по категориям)",
        pay_type_id=80003,
        ch_type_stat=TypeStat.ORDERS_BY_CATEGORIES_MARKET,
        yt_path="//home/distribution-statistics/test/autotests/intake-tests-tables/{env_type}/market/categories",
        ch_fields=["clid", "vid", "promocode", "dt", "category_id", "partner_reward"],
        structure=OrdersByCategories,
    )
    APPROVED_BOOKING_HOTEL = dict(
        metric_label="(80020) Бронирования отелей (Подтвержденные) "
        "(Путешествия - Бронирования отелей (Подтвержденные))",
        pay_type_id=80020,
        ch_type_stat=TypeStat.APPROVED_HOTEL_ORDERS_TRAVEL,
        yt_path="//home/distribution-statistics/test/autotests/intake-tests-tables/{env_type}/travel/approved",
        ch_fields=[
            "clid",
            "dt",
            "vid",
            "country",
            "count_1",
            "partner_reward",
            "turnover",
        ],
        structure=ApprovedHotelOrdersTravel,
    )
    APPROVED_ORDERS_TRAIN = dict(
        metric_label="(80021) Покупки ЖД-билетов (Подтвержденные) (Путешествия - Покупки ЖД-билетов (Подтвержденные))",
        pay_type_id=80021,
        ch_type_stat=TypeStat.APPROVED_TRAIN_ORDERS_TRAVEL,
        yt_path="//home/distribution-statistics/test/autotests/intake-tests-tables/{env_type}/travel/approved",
        ch_fields=[
            "clid",
            "dt",
            "vid",
            "country",
            "count_1",
            "partner_reward",
            "turnover",
        ],
        structure=ApprovedTrainOrdersTravel,
    )
    APPROVED_ORDERS_AVIA = dict(
        metric_label="(80022) Покупки авиабилетов (Подтверженные) (Путешествия - Покупки авиабилетов (Подтвержденные))",
        pay_type_id=80022,
        ch_type_stat=TypeStat.APPROVED_AVIA_ORDERS_TRAVEL,
        yt_path="//home/distribution-statistics/test/autotests/intake-tests-tables/{env_type}/travel/approved",
        ch_fields=[
            "clid",
            "dt",
            "vid",
            "country",
            "count_1",
            "partner_reward",
            "turnover",
        ],
        structure=ApprovedAviaOrdersTravel,
    )


@unique
class VisitsIntakeTasks(BaseIntake):
    MARKET_VISITS = dict(
        metric_label="(80004) Визиты маркета (по виджетам) (Визиты на Маркет (по виджетам))",
        pay_type_id=80004,
        ch_type_stat=TypeStat.MARKET_VISITS,
        yt_path="//home/distribution-statistics/test/autotests/intake-tests-tables/{env_type}/market/dm_visit",
        ch_fields=[],
        structure=MarketVisits,
    )
    TRAVEL_HOTELS_VISITS = dict(
        metric_label="(80040) Визиты (бронирования) (Визиты (бронирования))",
        pay_type_id=80040,
        ch_type_stat=TypeStat.TRAVEL_HOTELS_VISITS,
        yt_path="//home/distribution-statistics/test/autotests/intake-tests-tables/{env_type}/travel/clicks",
        ch_fields=[],
        structure=TravelVisits,
    )
    TRAVEL_TRAIN_VISITS = dict(
        metric_label="(80041) Визиты (ЖД-билеты) (Визиты (ЖД-билеты))",
        pay_type_id=80041,
        ch_type_stat=TypeStat.TRAVEL_TRAIN_VISITS,
        yt_path="//home/distribution-statistics/test/autotests/intake-tests-tables/{env_type}/travel/clicks",
        ch_fields=[],
        structure=TravelVisits,
    )
    TRAVEL_AVIA_VISITS = dict(
        metric_label="(80042) Визиты (авиабилеты) (Визиты (авиабилеты))",
        pay_type_id=80042,
        ch_type_stat=TypeStat.TRAVELS_AVIA_VISITS,
        yt_path="//home/distribution-statistics/test/autotests/intake-tests-tables/{env_type}/travel/clicks",
        ch_fields=[],
        structure=TravelVisits,
    )


@unique
class DetailsIntakeTasks(BaseIntake):
    DETAILS_TRAVEL = dict(
        metric_label="(80033) Детали по заказам для путешествий (Заказы Путешествий (Детализация))",
        pay_type_id=80033,
        ch_type_stat=[
            TypeStat.DETAILS_TRAVEL_TRAIN,
            TypeStat.DETAILS_TRAVEL_AVIA,
            TypeStat.DETAILS_TRAVEL_HOTELS,
        ],
        yt_path="//home/distribution-statistics/test/autotests/intake-tests-tables/{env_type}/travel/detailed",
        ch_fields=[
            "clid",
            "type_stat",
            "travel_order_id",
            "booking_partner_name",
            "dt",
            "updated_at",
            "travel_country",
            "hotel_city",
            "vid",
            "status",
            "commission",
            "partner_reward",
            "check_in",
            "check_out",
            "promocode",
            "source_platform",
            "cancellation_reason",
        ],
        structure=TravelDetails,
    )


MONEY_METRIC_MULTIPLIER = 1e10

DETAILS_CH_TRAVEL_TABLE = "travel_details_view"
