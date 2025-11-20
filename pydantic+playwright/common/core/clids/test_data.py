from enum import Enum

from common.core.clids.models import (
    AutogenInfoModel,
    Dimension,
    FilterModel,
)


class ExpectedAutogenData(Enum):
    MARKET = (
        AutogenInfoModel(
            soft_id=1046, clid_type_id=26, is_payable=2, pay_type=(13, 128)
        ),
        AutogenInfoModel(
            soft_id=1046, clid_type_id=27, is_payable=2, pay_type=(13, 128)
        ),
        AutogenInfoModel(
            soft_id=1046, clid_type_id=34, is_payable=2, pay_type=(13, 128)
        ),
        AutogenInfoModel(
            soft_id=1046, clid_type_id=2021, is_payable=2, pay_type=(13, 128)
        ),
        AutogenInfoModel(
            soft_id=1046, clid_type_id=100021, is_payable=2, pay_type=(13, 128)
        ),
        AutogenInfoModel(
            soft_id=1046, clid_type_id=100029, is_payable=2, pay_type=(13, 128)
        ),
        AutogenInfoModel(
            soft_id=1046, clid_type_id=100052, is_payable=2, pay_type=(13, 128)
        ),
        AutogenInfoModel(
            soft_id=1046, clid_type_id=100056, is_payable=2, pay_type=(13, 128)
        ),
        AutogenInfoModel(
            soft_id=1046, clid_type_id=100063, is_payable=2, pay_type=(128,)
        ),
    )
    TAXI = (
        AutogenInfoModel(
            soft_id=1040,
            clid_type_id=2007,
            is_payable=2,
            pay_type=(18, 24, 25, 26, 41, 42, 43, 44, 45, 46, 50, 51),
        ),
        AutogenInfoModel(
            soft_id=1040, clid_type_id=100036, is_payable=2, pay_type=(26, 42, 46, 117)
        ),
        AutogenInfoModel(
            soft_id=1392, clid_type_id=100036, is_payable=2, pay_type=(115,)
        ),
    )
    DESKTOP = (
        AutogenInfoModel(soft_id=8, clid_type_id=100001, is_payable=2, pay_type=(3,)),
        AutogenInfoModel(
            soft_id=1391, clid_type_id=100057, is_payable=2, pay_type=(114,)
        ),
        AutogenInfoModel(
            soft_id=1425, clid_type_id=100059, is_payable=2, pay_type=(119, 127)
        ),
        # TODO: https://st.yandex-team.ru/DI-10533#68b554e830e6cb24931dde50
        # AutogenInfoModel(
        #     soft_id=1494, clid_type_id=1, is_payable=1, pay_type=(7,)
        # ),
        # AutogenInfoModel(
        #     soft_id=1494, clid_type_id=5, is_payable=2, pay_type=(3,)
        # ),
        # AutogenInfoModel(
        #     soft_id=1494, clid_type_id=6, is_payable=2, pay_type=(3,)
        # ),
        # AutogenInfoModel(
        #     soft_id=1494, clid_type_id=8, is_payable=2, pay_type=(3,)
        # ),
        # AutogenInfoModel(
        #     soft_id=1494, clid_type_id=100057, is_payable=2, pay_type=(114,)
        # ),
    )
    ADAPTER = (
        AutogenInfoModel(soft_id=11, clid_type_id=1, is_payable=0, pay_type=(7,)),
        AutogenInfoModel(soft_id=11, clid_type_id=24, is_payable=0, pay_type=(3,)),
        AutogenInfoModel(soft_id=11, clid_type_id=1002, is_payable=0, pay_type=(3,)),
        AutogenInfoModel(soft_id=11, clid_type_id=1003, is_payable=0, pay_type=(3,)),
        AutogenInfoModel(soft_id=11, clid_type_id=1004, is_payable=0, pay_type=(3,)),
        AutogenInfoModel(soft_id=11, clid_type_id=1010, is_payable=0, pay_type=(3,)),
        AutogenInfoModel(soft_id=11, clid_type_id=2023, is_payable=0, pay_type=(3,)),
        AutogenInfoModel(soft_id=1021, clid_type_id=5, is_payable=0, pay_type=(3,)),
        AutogenInfoModel(soft_id=1021, clid_type_id=1005, is_payable=0, pay_type=(3,)),
        AutogenInfoModel(soft_id=1021, clid_type_id=1007, is_payable=0, pay_type=(3,)),
        AutogenInfoModel(soft_id=1044, clid_type_id=2017, is_payable=2, pay_type=(20,)),
    )
    BUSINESS = (
        AutogenInfoModel(
            soft_id=1169, clid_type_id=100017, is_payable=2, pay_type=(99, 132)
        ),
        AutogenInfoModel(
            soft_id=1169, clid_type_id=100045, is_payable=2, pay_type=(99, 132)
        ),
    )
    TRAVEL = (
        AutogenInfoModel(
            soft_id=1168, clid_type_id=100015, is_payable=2, pay_type=(52, 67, 72)
        ),
        AutogenInfoModel(
            soft_id=1168, clid_type_id=100022, is_payable=2, pay_type=(52, 67, 72)
        ),
        AutogenInfoModel(
            soft_id=1168, clid_type_id=100039, is_payable=2, pay_type=(52,)
        ),
    )
    GAMES = (
        AutogenInfoModel(
            soft_id=1170, clid_type_id=100016, is_payable=2, pay_type=(53, 59)
        ),
        AutogenInfoModel(
            soft_id=1170, clid_type_id=100035, is_payable=2, pay_type=(53, 59)
        ),
        AutogenInfoModel(
            soft_id=1324, clid_type_id=100049, is_payable=2, pay_type=(100, 101)
        ),
        AutogenInfoModel(
            soft_id=1324, clid_type_id=100050, is_payable=2, pay_type=(100, 101)
        ),
    )
    MAIL360 = (
        AutogenInfoModel(
            soft_id=1171, clid_type_id=100018, is_payable=2, pay_type=(58,)
        ),
        AutogenInfoModel(
            soft_id=1171, clid_type_id=100019, is_payable=2, pay_type=(58,)
        ),
    )
    MARKET_B2B = (
        AutogenInfoModel(
            soft_id=1282, clid_type_id=100031, is_payable=2, pay_type=(76,)
        ),
    )
    MARKET_FOR_STORES = (
        AutogenInfoModel(
            soft_id=1284, clid_type_id=100032, is_payable=2, pay_type=(79,)
        ),
    )
    MARKET_FOR_RETAILERS = (
        AutogenInfoModel(
            soft_id=1284, clid_type_id=100032, is_payable=2, pay_type=(79,)
        ),
    )
    PREMIUM_360 = (
        AutogenInfoModel(
            soft_id=1318, clid_type_id=100038, is_payable=2, pay_type=(85, 86)
        ),
    )
    CORP_BROWSER = (
        AutogenInfoModel(
            soft_id=1321, clid_type_id=100042, is_payable=2, pay_type=(88,)
        ),
    )
    CPA = (
        AutogenInfoModel(
            soft_id=1323, clid_type_id=100048, is_payable=2, pay_type=(98, 110, 111)
        ),
    )
    MARKET_FOR_BUSINESS = (
        AutogenInfoModel(
            soft_id=1322, clid_type_id=100043, is_payable=2, pay_type=(89,)
        ),
    )
    EDA = (
        AutogenInfoModel(
            soft_id=1319, clid_type_id=100036, is_payable=2, pay_type=(83,)
        ),
    )
    DIRECT = (
        AutogenInfoModel(
            soft_id=1357, clid_type_id=100053, is_payable=2, pay_type=(107, 108, 130)
        ),
    )
    YA_BROWSER_CASHBACK = (
        AutogenInfoModel(
            soft_id=1390, clid_type_id=100055, is_payable=2, pay_type=(116,)
        ),
    )
    REALTY = (
        AutogenInfoModel(
            soft_id=1043, clid_type_id=100054, is_payable=2, pay_type=(113,)
        ),
    )
    RYTHM = (
        AutogenInfoModel(
            soft_id=1493, clid_type_id=100062, is_payable=2, pay_type=(98,)
        ),
    )
    RSYA = (
        AutogenInfoModel(
            soft_id=1495, clid_type_id=100064, is_payable=2, pay_type=(129,)
        ),
    )

    @classmethod
    def get_all_expected_autogen_data(cls):
        return list(cls)

    @classmethod
    def get_expected_autogen_data(cls, service_name):
        return next(data for data in cls if data.name == service_name)


class ClidType(Enum):
    PARTNER_WIDGETS = 34


class DimensionType(Enum):
    CLID = "clid"
    SET = "set"
    PACK = "pack"


class Dimensions(Enum):
    CLID = Dimension(type=DimensionType.CLID, label="clid", db_field="clid")
    CLID_SET_ID = Dimension(type=DimensionType.CLID, label="set_id", db_field="set_id")
    CLID_TYPE_ID = Dimension(
        type=DimensionType.CLID, label="clid_type_id", db_field="clid_type_id"
    )
    SET_ID = Dimension(type=DimensionType.SET, label="set_id", db_field="id")
    SET_PACK_ID = Dimension(
        type=DimensionType.SET, label="set_pack_id", db_field="pack_id"
    )
    PACK_ID = Dimension(type=DimensionType.PACK, label="pack_id", db_field="id")
    PACK_DOMAIN = Dimension(
        type=DimensionType.PACK, label="pack_domain", db_field="domain"
    )

    @classmethod
    def get_all(cls):
        return list(cls)


class Filters(Enum):
    LOGIN = FilterModel(label="user_login", symbol="=")
    CLID_TYPE = FilterModel(label="clid_type_id", symbol="IN")
    PAYABLE = FilterModel(label="payable_id", symbol="<>")
    CONTRACT = FilterModel(label="contract_id", symbol=">")

    @classmethod
    def get_all(cls):
        return list(cls)
