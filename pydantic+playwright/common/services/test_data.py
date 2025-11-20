from __future__ import annotations

from enum import (
    Enum,
    IntEnum,
    unique,
)

from common.common.base_enums import FormType
from common.common.db_client import DbClient
from common.pg_queries.queries import CommonQueries
from common.programs.models import ProgramModel
from common.services.models import (
    ServiceConditionModel,
    ServiceInfoModel,
    ServiceTitleModel,
)
from psycopg2.extras import RealDictCursor


# TODO Перейти на Enum разработки
@unique
class Service(IntEnum):
    MARKET = 1
    TAXI = 2
    DESKTOP = 90
    MOBILE = 92
    DISTRIBUTION_SEARCH = 136
    ADAPTER_ARCHIVE = 91
    MARKET_ARCHIVE = 100
    AFISHA = 123
    AUTORU = 124
    ZEN = 125
    ADVISOR = 126
    EDADEAL = 127
    AVIA = 128
    ADAPTER = 129
    MAPS = 130
    SMARTTV = 131
    BUSINESS = 132
    TRAVEL = 133
    GAMES = 134
    MAIL360 = 135
    USLUGI = 137
    PAY = 139
    MARKET_B2B = 140
    MARKET_FOR_RETAILERS = 141
    MARKET_FOR_STORES = 143
    PREMIUM_360 = 144
    CORP_BROWSER = 145
    CPA = 146
    MARKET_FOR_BUSINESS = 147
    EDA = 148
    DIRECT = 149
    YA_BROWSER_CASHBACK = 150
    REALTY = 151
    RYTHM = 153
    RSYA = 154
    NEW = -1

    @classmethod
    def get_actual_services(cls) -> tuple[Service, ...]:
        return (
            cls.MARKET,
            cls.MARKET_FOR_STORES,
            cls.TRAVEL,
            cls.TAXI,
            cls.DESKTOP,
            cls.BUSINESS,
            cls.GAMES,
            cls.MAIL360,
            cls.MARKET_B2B,
            cls.PREMIUM_360,
            cls.CORP_BROWSER,
            cls.EDA,
            cls.DIRECT,
            cls.YA_BROWSER_CASHBACK,
            cls.REALTY,
            cls.RSYA,
        )

    @classmethod
    def get_partner_bloggers_services(cls) -> tuple[Service, ...]:
        return (cls.CPA,)

    @classmethod
    def get_service_by_id(cls, service_id: int):
        return next(service for service in cls if service.value == service_id)

    @classmethod
    def get_service_by_name(cls, service_name: str):
        return next(service for service in cls if service.name == service_name)

    @classmethod
    def is_trial(cls, service) -> bool:
        with DbClient() as db:
            return bool(
                db.get_first_value(
                    query=CommonQueries.SERVICE_ID.get_query(service=service.value)
                )
            )

    @classmethod
    def get_trial_services(cls):
        return [
            service
            for service in cls.get_actual_services()
            if service.is_trial(service)
        ]

    @classmethod
    def without_resident_individuals(cls, service) -> bool:
        # this services not working with individual residents (DI-7763)
        return service in (
            cls.CPA,
            cls.MARKET,
            cls.MARKET_B2B,
            cls.MARKET_FOR_BUSINESS,
        )

    @classmethod
    def with_auto_approve(cls, service) -> bool:
        return service in (
            cls.MARKET_FOR_STORES,
            cls.MARKET_FOR_RETAILERS,
            cls.CORP_BROWSER,
            cls.RYTHM,
        )

    @classmethod
    def get_services_with_promocode(cls):
        return cls.MARKET, cls.TRAVEL, cls.MARKET_FOR_BUSINESS

    def get_program_name(self) -> str:
        with DbClient() as db:
            return db.get_first_value(
                query=CommonQueries.PROGRAM_NAME.get_query(yandex_service_id=self)
            )

    @staticmethod
    def get_service_id_by_program_name(program_name: str) -> int:
        with DbClient() as db:
            service_id = db.get_first_value(
                query=CommonQueries.SERVICE_ID_BY_PROGRAM_NAME.get_query(
                    program_name=program_name
                )
            )
        assert service_id, "Сервиса с такой программой не существует"
        return service_id

    def get_all_programs(self) -> list[ProgramModel, ...]:
        with DbClient() as db:
            return [
                ProgramModel(id=program[0], name=program[1], title_ru=program[2])
                for program in db.select_all(
                    query=CommonQueries.ALL_PROGRAMS.get_query(yandex_service_id=self)
                )
            ]

    @staticmethod
    def get_service_info(service_id):
        with DbClient(cursor_factory=RealDictCursor) as db:
            result = db.select_all(
                query=CommonQueries.SERVICE_INFO.get_query(service_id=service_id)
            )[0]
        return ServiceInfoModel(**result)


class ServiceTitle(Enum):
    TAXI_RU = ServiceTitleModel(
        title="Яндекс Go",
        dative="Яндекс Go",
        instrumental="Яндекс Go",
    )
    TAXI_EN = ServiceTitleModel(
        title="Yandex Go",
        dative="Yandex Go",
        instrumental="Yandex Go",
    )
    MARKET_RU = ServiceTitleModel(
        title="Яндекс Маркет",
        dative="Яндекс Маркету",
        instrumental="Яндекс Маркетом",
        prepositional="Яндекс Маркете",
    )
    MARKET_EN = ServiceTitleModel(
        title="Yandex Market",
        dative="Yandex Market",
        instrumental="Yandex Market",
        prepositional="Yandex Market",
    )
    TRAVEL_RU = ServiceTitleModel(
        title="Яндекс.Путешествия",
        dative="Яндекс.Путешествиям",
        instrumental="Яндекс.Путешествиями",
    )
    TRAVEL_EN = ServiceTitleModel(
        title="Yandex Travel",
        dative="Yandex Travel",
        instrumental="Yandex Travel",
    )
    MARKET_FOR_STORES_RU = ServiceTitleModel(
        title="Яндекс Маркет для продавцов",
        dative="Яндекс Маркету для продавцов",
        instrumental="Яндекс Маркетом для продавцов",
        prepositional="Яндекс Маркете для продавцов",
    )
    MARKET_FOR_STORES_EN = ServiceTitleModel(
        title="Yandex Market for retailers",
        dative="Yandex Market for retailers",
        instrumental="Yandex Market for retailers",
        prepositional="Yandex Market for retailers",
    )
    MARKET_FOR_RETAILERS_RU = ServiceTitleModel(
        title="Яндекс Маркет для продавцов",
        dative="Яндекс Маркету для продавцов",
        instrumental="Яндекс Маркетом для продавцов",
    )
    MARKET_FOR_RETAILERS_EN = ServiceTitleModel(
        title="Yandex Market for retailers",
        dative="Yandex Market for retailers",
        instrumental="Yandex Market for retailers",
    )
    DESKTOP_RU = ServiceTitleModel(
        title="Яндекс.Браузер и Расширения Яндекса",
        dative="Яндекс.Браузеру и Расширениям Яндекса",
        instrumental="Яндекс.Браузером и Расширениями Яндекса",
        prepositional="Яндекс.Браузере и Расширениях Яндекса",
    )
    DESKTOP_EN = ServiceTitleModel(
        title="Yandex Browser and Yandex Extensions",
        dative="Yandex Browser and Yandex Extensions",
        instrumental="Yandex Browser and Yandex Extensions",
        prepositional="Yandex Browser and Yandex Extensions",
    )
    ADAPTER_RU = ServiceTitleModel(
        title="Настройка Устройств",
        dative="Настройке Устройств",
        instrumental="Настройкой Устройств",
    )
    ADAPTER_EN = ServiceTitleModel(
        title="Device Setup",
        dative="Device Setup",
        instrumental="Device Setup",
    )
    BUSINESS_RU = ServiceTitleModel(
        title="Яндекс Бизнес",
        dative="Яндекс Бизнесу",
        instrumental="Яндекс Бизнесом",
        prepositional="Яндекс Бизнесе",
    )
    BUSINESS_EN = ServiceTitleModel(
        title="Yandex Business",
        dative="Yandex Business",
        instrumental="Yandex Business",
        prepositional="Yandex Business",
    )
    GAMES_RU = ServiceTitleModel(
        title="Игровые сервисы Яндекса",
        dative="Игровым сервисам Яндекса",
        instrumental="Игровыми сервисами Яндекса",
    )
    GAMES_EN = ServiceTitleModel(
        title="Yandex Games Services",
        dative="Yandex Games Services",
        instrumental="Yandex Games Services",
    )
    MAIL360_RU = ServiceTitleModel(
        title="Яндекс 360 для бизнеса",
        dative="Яндекс 360 для бизнеса",
        instrumental="Яндекс 360 для бизнеса",
    )
    MAIL360_EN = ServiceTitleModel(
        title="Yandex 360 for Business",
        dative="Yandex 360 for Business",
        instrumental="Yandex 360 for Business",
    )
    MARKET_B2B_RU = ServiceTitleModel(
        title="Пригласите партнера в партнерскую сеть Маркета (Яндекс.Дистрибуция)",
        dative="Пригласите партнера в партнерскую сеть Маркета (Яндекс.Дистрибуция)",
        instrumental="Пригласите партнера в партнерскую сеть Маркета (Яндекс.Дистрибуция)",
    )
    MARKET_B2B_EN = ServiceTitleModel(
        title="Invite a partner to the Market affiliate network (Yandex Distribution)",
        dative="Invite a partner to the Market affiliate network (Yandex Distribution)",
        instrumental="Invite a partner to the Market affiliate network (Yandex Distribution)",
    )
    PREMIUM_360_RU = ServiceTitleModel(
        title="Яндекс 360 Премиум",
        dative="Яндекс 360 Премиум",
        instrumental="Яндекс 360 Премиум",
    )
    PREMIUM_360_EN = ServiceTitleModel(
        title="Yandex 360 Premium",
        dative="Yandex 360 Premium",
        instrumental="Yandex 360 Premium",
    )
    CORP_BROWSER_RU = ServiceTitleModel(
        title="Яндекс Браузер для организаций",
        dative="Яндекс Браузеру для организаций",
        instrumental="Яндекс Браузером для организаций",
        prepositional="Яндекс Браузере для организаций",
    )
    CORP_BROWSER_EN = ServiceTitleModel(
        title="Yandex Browser for organizations",
        dative="Yandex Browser for organizations",
        instrumental="Yandex Browser for organizations",
        prepositional="Yandex Browser for organizations",
    )
    CPA_RU = ServiceTitleModel(
        title="Предложения внешних рекламодателей",
        dative="Предложениям внешних рекламодателей",
        instrumental="Предложениями внешних рекламодателей",
        prepositional="Предложениях внешних рекламодателей",
    )
    CPA_EN = ServiceTitleModel(
        title="Offers from external advertisers",
        dative="Offers from external advertisers",
        instrumental="Offers from external advertisers",
        prepositional="Offers from external advertisers",
    )
    MARKET_FOR_BUSINESS_RU = ServiceTitleModel(
        title="Яндекс Маркет для бизнеса",
        dative="Яндекс Маркету для бизнеса",
        instrumental="Яндекс Маркетом для бизнеса",
    )
    MARKET_FOR_BUSINESS_EN = ServiceTitleModel(
        title="Yandex Market for business",
        dative="Yandex Market for business",
        instrumental="Yandex Market for business",
    )
    EDA_RU = ServiceTitleModel(
        title="Яндекс Еда",
        dative="Яндекс Еде",
        instrumental="Яндекс Едой",
    )
    EDA_EN = ServiceTitleModel(
        title="Yandex Eats",
        dative="Yandex Eats",
        instrumental="Yandex Eats",
    )
    DIRECT_RU = ServiceTitleModel(
        title="Яндекс Директ",
        dative="Яндекс Директу",
        instrumental="Яндекс Директом",
    )
    DIRECT_EN = ServiceTitleModel(
        title="Yandex Direct",
        dative="Yandex Direct",
        instrumental="Yandex Direct",
    )
    YA_BROWSER_CASHBACK_RU = ServiceTitleModel(
        title="Кешбэк в Яндекс Браузере",
        dative="Кешбэку в Яндекс Браузере",
        instrumental="Кешбэком в Яндекс Браузере",
    )
    YA_BROWSER_CASHBACK_EN = ServiceTitleModel(
        title="Cashback in Yandex Browser",
        dative="Cashback in Yandex Browser",
        instrumental="Cashback in Yandex Browser",
    )
    REALTY_RU = ServiceTitleModel(
        title="Яндекс Недвижимость",
        dative="Яндекс Недвижимости",
        instrumental="Яндекс Недвижимостью",
    )
    REALTY_EN = ServiceTitleModel(
        title="Yandex Realty",
        dative="Yandex Realty",
        instrumental="Yandex Realty",
    )
    DISTRIBUTION_SEARCH_RU = ServiceTitleModel(
        title="Дистрибуция поиска",
    )
    RYTHM_RU = ServiceTitleModel(
        title="Внешние товарные предложения для Яндекс Ритма",
        dative="Внешним товарным предложениям для Яндекс Ритма",
        instrumental="Внешними товарными предложениями для Яндекс Ритма",
    )
    RYTHM_EN = ServiceTitleModel(
        title="External product offers for Yandex Rythm",
        dative="External product offers for Yandex Rythm",
        instrumental="External product offers for Yandex Rythm",
    )
    RSYA_RU = ServiceTitleModel(
        title="Рекламная сеть Яндекса",
        dative="Рекламной сети Яндекса",
        instrumental="Рекламной сетью Яндекса",
    )
    RSYA_EN = ServiceTitleModel(
        title="Yandex Advertising Network",
        dative="Yandex Advertising Network",
        instrumental="Yandex Advertising Network",
    )

    @classmethod
    def get_service_title(cls, service: Service, lang: str = "ru") -> ServiceTitleModel:
        return cls[f"{service.name}_{lang.upper()}"].value

    @classmethod
    def get_actual_services_titles(cls, lang: str) -> list[str]:
        return [
            cls.get_service_title(service, lang).title
            for service in Service.get_actual_services()
        ]


class ServiceCondition(Enum):
    TAXI = ServiceConditionModel(
        form_types=[FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=True,
    )
    MARKET = ServiceConditionModel(
        form_types=[FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY, FormType.INDIVIDUAL],
        work_with_resident=True,
        work_with_non_resident=True,
    )
    TRAVEL = ServiceConditionModel(
        form_types=[FormType.INDIVIDUAL, FormType.LEGAL_ENTITY, FormType.SELF_EMPLOYED],
        work_with_resident=True,
        work_with_non_resident=True,
    )
    MARKET_FOR_STORES = ServiceConditionModel(
        form_types=[FormType.INDIVIDUAL, FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    DESKTOP = ServiceConditionModel(
        form_types=[FormType.INDIVIDUAL, FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=True,
    )
    ADAPTER = ServiceConditionModel(
        form_types=[FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    BUSINESS = ServiceConditionModel(
        form_types=[FormType.INDIVIDUAL, FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    GAMES = ServiceConditionModel(
        form_types=[FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=True,
    )
    MAIL360 = ServiceConditionModel(
        form_types=[FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    MARKET_B2B = ServiceConditionModel(
        form_types=[FormType.INDIVIDUAL, FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=True,
    )
    PREMIUM_360 = ServiceConditionModel(
        form_types=[FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    CORP_BROWSER = ServiceConditionModel(
        form_types=[FormType.INDIVIDUAL, FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    CPA = ServiceConditionModel(
        form_types=[FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    MARKET_FOR_BUSINESS = ServiceConditionModel(
        form_types=[FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    EDA = ServiceConditionModel(
        form_types=[FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    DIRECT = ServiceConditionModel(
        form_types=[FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    YA_BROWSER_CASHBACK = ServiceConditionModel(
        form_types=[FormType.INDIVIDUAL, FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    REALTY = ServiceConditionModel(
        form_types=[FormType.INDIVIDUAL, FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    RYTHM = ServiceConditionModel(
        form_types=[FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )
    RSYA = ServiceConditionModel(
        form_types=[FormType.SELF_EMPLOYED, FormType.LEGAL_ENTITY],
        work_with_resident=True,
        work_with_non_resident=False,
    )

    @classmethod
    def get_service_condition(cls, service: Service) -> ServiceConditionModel:
        return cls[service.name].value
