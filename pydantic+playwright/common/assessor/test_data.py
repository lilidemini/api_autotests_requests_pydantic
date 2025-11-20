from __future__ import annotations

from enum import Enum

from common.services.test_data import Service


def service_to_user_mapper(service: Service | str) -> str:
    if service == "process":
        return "yndx-toster-process"
    return {
        Service.MARKET: "yndx-toster-market",
        Service.TAXI: "yndx-toster-taxi",
        Service.ADAPTER: "yndx-toster-adapter",
        Service.DESKTOP: "yndx-toster-desktop",
        Service.TRAVEL: "yndx-toster-travel",
        Service.GAMES: "yndx-toster-games",
        Service.MAIL360: "yndx-toster-360",
        Service.MARKET_B2B: "yndx-toster-b2b-mkt",
        Service.MARKET_FOR_RETAILERS: "yndx-toster-mkt-retailers",
        Service.MARKET_FOR_STORES: "yndx-toster-mkt-sr",
        Service.PREMIUM_360: "yndx-toster-premium",
        Service.CORP_BROWSER: "yndx-robot-toster-corp-br",
        Service.BUSINESS: "yndx-toster-biz",
        Service.MARKET_FOR_BUSINESS: "yndx-toster-mkt-biz",
        Service.CPA: "yndx-toster-cpa",
        Service.EDA: "yndx-toster-eda",
        Service.DIRECT: "yndx-robot-toster-direct",
        Service.YA_BROWSER_CASHBACK: "yndx-robot-toster-cshb-yb",
        Service.REALTY: "yndx-robot-toster-realty",
        Service.RYTHM: "yndx-robot-toster-rythm",
        Service.RSYA: "yndx-robot-toster-rsya",
    }[service]


class FormTypeLabel(Enum):
    OFFER_INDIVIDUAL = "offer_individual"
    OFFER_SELF_EMPLOYED = "offer_self_employed"
    OFFER_INDIVIDUAL_NONRESIDENT = "offer_individual_nonresident"
    OFFER_NONRESIDENT = "offer_nonresident"
    CONTRACTOR_FORM = "contractor_form"
    CONTRACTOR_FORM_NONRESIDENT = "contractor_form_nonresident"
    OFFER = "offer"
