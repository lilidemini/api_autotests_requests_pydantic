from __future__ import annotations

from enum import Enum

from common.services.test_data import Service
from pydantic import (
    BaseModel,
    Field,
    StrictStr,
)


class RegistrationBaseEnum(Enum):
    def __init__(self, self_id: int, label: str, slug: str) -> None:
        self.id = self_id
        self.label = label
        self.slug = slug

    def __new__(cls, *values):
        obj = object.__new__(cls)
        obj._value_ = values[0]
        for value in values[1:]:
            cls._value2member_map_[value] = obj
        obj.all_values = values
        return obj


class NotForChoice(Enum):
    TRUE = True
    FALSE = False


class TypePlace(RegistrationBaseEnum):
    def __init__(
        self, self_id: int, label: str, slug: str, not_for_choice: NotForChoice
    ) -> None:
        super().__init__(self_id, label, slug)
        self.not_for_choice = not_for_choice.value

    CONTENT_SITE = (1, "Контентный сайт", "content_site", NotForChoice.FALSE)
    SOCIAL_NETWORK = (
        17,
        "Группа в соцсети",
        "group_in_social_network",
        NotForChoice.FALSE,
    )
    ZEN_BLOG = (21, "Дзен блог", "zen_blog", NotForChoice.TRUE)
    TELEGRAM = (18, "Telegram канал", "telegram_channel", NotForChoice.TRUE)
    TIKTOK = (22, "TikTok канал", "tiktok_channel", NotForChoice.TRUE)
    TWITCH = (14, "Twitch канал", "twitch_channel", NotForChoice.TRUE)
    YOUTUBE = (15, "Youtube канал", "youtube_channel", NotForChoice.TRUE)
    AGGREGATOR = (5, "Агрегатор отзывов", "review_aggregator", NotForChoice.FALSE)
    COUPON_AGGREGATOR = (
        7,
        "Купонный или промокодный агрегатор",
        "coupon_aggregator",
        NotForChoice.FALSE,
    )
    CASH_BACK_SERVICE = (6, "Кэшбэк-сервис", "cashback_service", NotForChoice.FALSE)
    AFFILATE_NETWORK = (2, "Партнерская сеть", "affiliate_network", NotForChoice.FALSE)
    SOFTWARE_MANUFACTURERS = (
        11,
        "Разработчик ПО или Мобильное приложение",
        "software_manufacturers",
        NotForChoice.FALSE,
    )
    WEBSITES_WITH_PAID = (
        4,
        "Сайты, предлагающие платные услуги",
        "websites_with_paid_services",
        NotForChoice.FALSE,
    )
    BOOKING_SERVICES = (
        25,
        "Сервисы бронирований",
        "booking_services",
        NotForChoice.FALSE,
    )
    SHOW_CASE = (13, "Товарная витрина", "showcase", NotForChoice.FALSE)
    BANKS = (24, "Банки и банковские продукты", "banks", NotForChoice.FALSE)
    OTHER = (999, "Другое", "other", NotForChoice.FALSE)
    VK_GROUP = (26, "Группа в VK", "vk_group", NotForChoice.TRUE)
    RUTUBE_CHANNEL = (28, "Rutube канал", "Rutube channel", NotForChoice.TRUE)
    SERVICE_SERVICES = (29, "Сервисы услуг", "Services", NotForChoice.TRUE)
    MARKET_PROFILE = (30, "Профиль на Маркете", "Market profile", NotForChoice.TRUE)
    RYTHM_ACCOUNT = (
        31,
        "Аккаунт в Яндекс Ритм",
        "Yandex Rhythm account",
        NotForChoice.TRUE,
    )
    MOBILE_APP = (9, "Мобильное приложение", "Mobile app", NotForChoice.TRUE)

    @classmethod
    def get_all_types_place(cls, *, is_pb: bool = False):
        return [
            RegistrationPossibleTypePlace(
                id=type_place.id,
                label=type_place.label,
                not_for_choice=type_place.not_for_choice,
                slug=type_place.slug,
            )
            for type_place in (cls.get_pb_types_place() if is_pb else cls)
        ]

    @classmethod
    def get_pb_types_place(cls):
        return (
            cls.TELEGRAM,
            cls.YOUTUBE,
            cls.RUTUBE_CHANNEL,
            cls.VK_GROUP,
        )

    @classmethod
    def get_type_info_by_id(cls, _id: int):
        return next(type_place for type_place in cls if type_place.id == _id)

    @classmethod
    def get_type_info_by_label(cls, label: str):
        return next(type_place for type_place in cls if type_place.label == label)


class ServiceSelfBranch(Enum):
    TAXI = "go"
    TRAVEL = "travel"
    DESKTOP = "desktop"
    MAIL360 = "360_business"
    BUSINESS = "business"
    PREMIUM_360 = "360_premium"
    MARKET = "market"
    GAMES = "games"
    MARKET_FOR_STORES = "referral_program_ext"
    CORP_BROWSER = "corp_browser"
    NEW = "new"
    MARKET_FOR_RETAILERS = "referral_program"
    MARKET_FOR_BUSINESS = "market_for_business"
    EDA = "eda"
    DIRECT = "direct"
    YA_BROWSER_CASHBACK = "yabrowsercashback"
    REALTY = "realty"
    CPA = "cpa"
    RSYA = "rsya"

    @classmethod
    def get_actual_services(cls) -> list[ServiceSelfBranch]:
        return [
            service
            for service in cls
            if service not in (cls.CPA, cls.MARKET_FOR_RETAILERS)
        ]

    @classmethod
    def get_services_with_self_branch(cls) -> list[ServiceSelfBranch]:
        return [
            service
            for service in cls
            if service not in (cls.NEW, cls.MARKET_FOR_RETAILERS, cls.CPA)
        ]

    @classmethod
    def get_services_for_app_form(cls):
        return [
            (
                dict(referrer=service.value, type_place=TypePlace.CONTENT_SITE),
                Service[service.name],
            )
            for service in cls
            if service not in (cls.NEW, cls.MARKET_FOR_RETAILERS, cls.CPA)
        ]


class UniqueVisitors(RegistrationBaseEnum):
    LESS_100 = (1, "меньше 100", "less_100")
    MORE_100 = (2, "100 - 500", "more_100")
    MORE_500 = (3, "500 - 1 000", "more_500")
    MORE_1000 = (4, "1 000 - 5 000", "more_1000")
    MORE_5000 = (5, "5 000 - 10 000", "more_5000")
    MORE_10000 = (6, "10 000 - 50 000", "more_10000")
    MORE_50000 = (7, "50 000 - 100 000", "more_50000")
    MORE_100000 = (8, "100 000 - 500 000", "more_100000")
    MORE_500000 = (9, "500 000 и более", "more_500000")

    @classmethod
    def get_all_unique_visitors(cls) -> list[RegistrationPossibleUniqueVisitors, ...]:
        return [
            RegistrationPossibleUniqueVisitors(
                id=type_place.id,
                label=type_place.label,
                slug=type_place.slug,
            )
            for type_place in cls
        ]


class BaseStructure(BaseModel):
    id: int
    label: StrictStr
    slug: StrictStr


class BaseRegistrationPlace(BaseModel):
    key: str | None
    name: StrictStr
    type_place: int | None
    link: StrictStr
    trial_agree: bool


class RegistrationPlace(BaseRegistrationPlace):
    internal_key: StrictStr | None = Field(alias="internalKey")
    has_name_been_manually_changed: bool | None = Field(
        alias="hasNameBeenManuallyChanged"
    )

    class Config:
        allow_population_by_field_name = True


class RegistrationPossibleTypePlace(BaseStructure):
    not_for_choice: bool


class RegistrationPossibleUniqueVisitors(BaseStructure):
    pass


class RegistrationQuery(BaseModel):
    login: StrictStr
    email: StrictStr
    additional_emails: list[str]
    phone: StrictStr
    places: list[RegistrationPlace]
    possible_type_places: list[RegistrationPossibleTypePlace]
    possible_unique_visitors: list[RegistrationPossibleUniqueVisitors]
    newsletter: bool
    enabled_add: bool
    can_change_account: bool


class RegistrationModelRequest(BaseModel):
    page: str
    query: RegistrationQuery


class RegistrationModelResponse(BaseModel):
    places: list[BaseRegistrationPlace]


class NestedErrors(BaseModel):
    field: StrictStr
    description: StrictStr
    message: list[StrictStr, ...]


class ErrorData(BaseModel):
    field: StrictStr
    description: StrictStr | None
    message: StrictStr | None
    nested_errors: list[list[NestedErrors, ...]]


class RegistrationModelResponseWithErrors(BaseModel):
    result: StrictStr
    data: list[ErrorData]
