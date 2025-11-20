from __future__ import annotations

from enum import Enum

from config import conf


class Role(Enum):
    PARTNER_TRAVEL = "Партнер Путешествий"
    PARTNER_TRAVEL_TRIAL = "Партнер Путешествий тестовый"
    PARTNER_TAXI = "Партнер Такси"
    PARTNER_TAXI_TRIAL = "Партнер автодистрибуции Такси тестовый"
    PARTNER_MARKET = "Партнер Маркета"
    PARTNER_MARKET_TRIAL = "Партнер автодистрибуции Маркета тестовый"
    PARTNER_GAMES = "Партнер Игр"
    PARTNER_ADAPTER = "Партнер Адаптера"
    PARTNER_MARKET_B2B = "Партнер Маркета B2B"
    PARTNER_MARKET_FOR_RETAILERS = "Партнер Маркета для продавцов"
    PARTNER_MARKET_FOR_STORES = "Партнер Маркета для магазинов"
    PARTNER_MARKET_FOR_STORES_TRIAL = "Партнер Маркета для магазинов тестовый"
    PARTNER_MAIL360 = "Партнер 360 для бизнеса"
    PARTNER_BUSINESS = "Партнер Рекламы"
    PARTNER_BUSINESS_TRIAL = "Партнер Рекламы тестовый"
    PARTNER_DESKTOP = "Партнер Дистрибуции"
    PARTNER_DESKTOP_TRIAL = "Партнер Дистрибуции тестовый"
    PARTNER_CPA = "Партнер CPA"
    PARTNER_CPA_TRIAL = "Партнер CPA тестовый"
    PARTNER_MARKET_FOR_BUSINESS = "Партнер Маркета для бизнеса"
    PARTNER_MARKET_FOR_BUSINESS_TRIAL = "Партнер Маркета для бизнеса тестовый"
    PARTNER_PREMIUM_360 = "Партнер Премиум 360"
    PARTNER_BROWSER_FOR_ORGANISATION = "Партнер Браузера для организаций"
    PARTNER_BROWSER_FOR_ORGANISATION_TRIAL = "Партнер Браузера для организаций тестовый"
    PARTNER_EDA = "Партнер Еды"
    PARTNER_EDA_TRIAL = "Партнер Еды тестовый"
    PARTNER_DIRECT = "Партнер Директа"
    PARTNER_DIRECT_TRIAL = "Партнер Директа тестовый"
    PARTNER_YA_BROWSER_CASHBACK = "Партнер Кешбэка в Яндекс Браузере"
    PARTNER_YA_BROWSER_CASHBACK_TRIAL = "Партнер Кешбэка в Яндекс Браузере тестовый"
    PARTNER_RSYA = "Партнер РСЯ"
    PARTNER_RSYA_TRIAL = "Партнер РСЯ тестовый"
    SYSTEM_AUTODISTRIBUTION_PARTNER = "Партнёр Автодистрибуция"

    MANAGER_TAXI = "Менеджер Такси"
    MANAGER_BUSINESS = "Менеджер Рекламы"
    MANAGER_TRAVEL = "Менеджер Путешествий"
    MANAGER_PREMIUM_360 = "Менеджер Премиум 360"
    MANAGER_MARKET = "Менеджер Маркета"
    MANAGER_GAMES = "Менеджер Игр"
    MANAGER_CPA = "Менеджер CPA"
    MANAGER_BROWSER_FOR_ORGANISATION = "Менеджер Браузера для организаций"
    MANAGER_DESKTOP = "Менеджер Дистрибуции"
    MANAGER_EDA = "Менеджер Еды"
    MANAGER_DIRECT = "Менеджер Директа"
    MANAGER_YA_BROWSER_CASHBACK = "Менеджер Кешбэка в Яндекс Браузере"
    MANAGER_RSYA = "Менеджер РСЯ"

    ADMIN = "Администратор"

    CPA_PIONEER = "Первопроходец в CPA"
    CPA_PIONEER_TEST = "Тестовый первопроходец в CPA"

    VIEWER_MARKET = "Смотритель Маркета"
    VIEWER_TRAVEL = "Смотритель Путешествий"
    VIEWER_MARKET_FOR_RETAILERS = "Смотритель Маркета для продавцов"

    @classmethod
    def get_all_roles(cls) -> list:
        return list(cls)

    @classmethod
    def get_partner_roles(cls) -> list:
        return [role for role in cls if role.name.startswith("PARTNER_")]


class Roles(Enum):
    DISTRIBUTION_INTERFACE = 136
    PARTNER_BLOGGERS = 878

    @classmethod
    def get_current_role(cls) -> Roles:
        return cls.PARTNER_BLOGGERS if conf.is_pb else cls.DISTRIBUTION_INTERFACE
