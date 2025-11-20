from enum import Enum

from common.common.roles import Role
from common.common.utills import flat_list
from common.core.resource_availability.test_data import Resources
from common.services.test_data import Service


class ServiceAvailabilityStructure:
    role: Role
    service: Service
    resources: tuple[Resources, ...]

    @classmethod
    def get_resources(cls):
        return [(cls.role, resource) for resource in cls.resources]

    @classmethod
    def get_full_resources(cls):
        return [(cls.role, cls.service, resource) for resource in cls.resources]


class MarketTrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_MARKET_TRIAL
    service = Service.MARKET

    resources = (
        *Resources.get_base_offer_partner_resources(),
        Resources.MARKET_INSTRUMENTS,
        Resources.MARKET_LINKS,
        Resources.MARKET_WIDGETS,
        Resources.MARKET_PROMO_CODE,
        Resources.MARKET_PROMO_LINKS,
        Resources.MARKET_RULES,
        Resources.ARTICLES,
    )


class MarketResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_MARKET
    service = Service.MARKET

    resources = (*MarketTrialResources.resources, Resources.FINANCE)


class TravelTrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_TRAVEL_TRIAL
    service = Service.TRAVEL

    resources = (
        *Resources.get_base_offer_partner_resources(),
        Resources.TRAVEL_LINKS,
        Resources.TRAVEL_WIDGETS,
    )


class TravelResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_TRAVEL
    service = Service.TRAVEL

    resources = (*TravelTrialResources.resources, Resources.FINANCE)


class TaxiTrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_TAXI_TRIAL
    service = Service.TAXI

    resources = (
        *Resources.get_base_offer_partner_resources(),
        Resources.TAXI_APP_LINKS,
        Resources.TAXI_ORDER_LINKS,
        Resources.TAXI_RULES,
    )


class TaxiResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_TAXI
    service = Service.TAXI

    resources = (*TaxiTrialResources.resources, Resources.FINANCE)


class GamesResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_GAMES
    service = Service.GAMES
    resources = (*Resources.get_base_offer_partner_resources(), Resources.FINANCE)


class AdapterResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_ADAPTER
    service = Service.ADAPTER
    resources = Resources.get_base_offer_partner_resources()


class MarketB2BResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_MARKET_B2B
    service = Service.MARKET
    resources = (
        *Resources.get_base_offer_partner_resources(),
        Resources.MARKET_B2B_INVITE,
        Resources.FINANCE,
    )


class MarketForRetailersResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_MARKET_FOR_RETAILERS
    service = Service.MARKET_FOR_RETAILERS
    resources = (*Resources.get_base_offer_partner_resources(), Resources.FINANCE)


class MarketForStoresTrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_MARKET_FOR_STORES_TRIAL
    service = Service.MARKET_FOR_STORES
    resources = Resources.get_base_offer_partner_resources()


class MarketForStoresResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_MARKET_FOR_STORES
    service = Service.MARKET_FOR_STORES
    resources = (*MarketForStoresTrialResources.resources, Resources.FINANCE)


class Mail360Resources(ServiceAvailabilityStructure):
    role = Role.PARTNER_MAIL360
    service = Service.MAIL360
    resources = (
        *Resources.get_base_offer_partner_resources(),
        Resources.MAIL360_LINKS,
        Resources.FINANCE,
    )


class BusinessTrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_BUSINESS_TRIAL
    service = Service.BUSINESS
    resources = (
        *Resources.get_base_offer_partner_resources(),
        Resources.BUSINESS_PROMO_CODE,
        Resources.BUSINESS_WIDGETS,
        Resources.BUSINESS_REF_LINKS,
    )


class BusinessResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_BUSINESS
    service = Service.BUSINESS
    resources = (*BusinessTrialResources.resources, Resources.FINANCE)


class DesktopTrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_DESKTOP_TRIAL
    service = Service.DESKTOP
    resources = (
        *Resources.get_base_offer_partner_resources(),
        Resources.DESKTOP_INT_GUIDE,
        Resources.DESKTOP_BUILD_GUIDE,
    )


class DesktopResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_DESKTOP
    service = Service.DESKTOP
    resources = (*DesktopTrialResources.resources, Resources.FINANCE)


class CPATrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_CPA_TRIAL
    service = Service.CPA
    resources = (
        *Resources.get_base_offer_partner_resources(),
        Resources.CPA_INSTRUMENTS,
    )


class CPAResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_CPA
    service = Service.CPA
    resources = CPATrialResources.resources


class MarketForBusinessTrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_MARKET_FOR_BUSINESS_TRIAL
    service = Service.MARKET_FOR_BUSINESS
    resources = (
        *Resources.get_base_offer_partner_resources(),
        Resources.MARKET_FOR_BUSINESS_LINKS,
    )


class MarketForBusinessResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_MARKET_FOR_BUSINESS
    service = Service.MARKET_FOR_BUSINESS
    resources = (*MarketForBusinessTrialResources.resources, Resources.FINANCE)


class Premium360Resources(ServiceAvailabilityStructure):
    role = Role.PARTNER_PREMIUM_360
    service = Service.PREMIUM_360
    resources = (
        *Resources.get_base_offer_partner_resources(),
        Resources.PREMIUM360_LINKS,
        Resources.FINANCE,
    )


class BrowserForOrganisationTrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_BROWSER_FOR_ORGANISATION_TRIAL
    service = Service.CORP_BROWSER

    resources = (
        *Resources.get_base_offer_partner_resources(),
        Resources.BROWSER_FOR_ORGANISATION_REF_LINKS,
    )


class BrowserForOrganisationResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_BROWSER_FOR_ORGANISATION
    service = Service.CORP_BROWSER
    resources = (*BrowserForOrganisationTrialResources.resources, Resources.FINANCE)


class EdaTrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_EDA_TRIAL
    service = Service.EDA
    resources = (*Resources.get_base_offer_partner_resources(), Resources.EDA_LINKS)


class EdaResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_EDA
    service = Service.EDA
    resources = (*EdaTrialResources.resources, Resources.FINANCE)


class DirectTrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_DIRECT_TRIAL
    service = Service.DIRECT
    resources = (*Resources.get_base_offer_partner_resources(), Resources.DIRECT_LINKS)


class DirectResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_DIRECT
    service = Service.DIRECT
    resources = (*DirectTrialResources.resources, Resources.FINANCE)


class BrowserCashbackTrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_YA_BROWSER_CASHBACK_TRIAL
    service = Service.YA_BROWSER_CASHBACK
    resources = Resources.get_base_offer_partner_resources()


class BrowserCashbackResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_YA_BROWSER_CASHBACK
    service = Service.YA_BROWSER_CASHBACK
    resources = (*BrowserCashbackTrialResources.resources, Resources.FINANCE)


class RSYATrialResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_RSYA_TRIAL
    service = Service.RSYA
    resources = Resources.get_base_offer_partner_resources()


class RSYAResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_RSYA
    service = Service.RSYA
    resources = (*RSYATrialResources.resources, Resources.FINANCE)


class MarketManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_MARKET
    service = Service.MARKET
    resources = (
        *Resources.get_base_manager_resources(),
        Resources.MARKET_LINKS,
        Resources.MARKET_WIDGETS,
        Resources.MARKET_MANAGER_PROMO_CODES,
        Resources.MARKET_PROMO_LINKS,
        Resources.MARKET_RULES,
        Resources.ARTICLES,
    )


class TravelManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_TRAVEL
    service = Service.TRAVEL
    resources = (
        *Resources.get_base_manager_resources(),
        Resources.TRAVEL_LINKS,
        Resources.TRAVEL_WIDGETS,
    )


class TaxiManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_TAXI
    service = Service.TAXI
    resources = (
        *Resources.get_base_manager_resources(),
        Resources.TAXI_APP_LINKS,
        Resources.TAXI_ORDER_LINKS,
        Resources.TAXI_RULES,
    )


class BusinessManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_BUSINESS
    service = Service.BUSINESS
    resources = Resources.get_base_manager_resources()


class GamesManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_GAMES
    service = Service.GAMES
    resources = Resources.get_base_manager_resources()


class Premium360ManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_PREMIUM_360
    service = Service.PREMIUM_360
    resources = (*Resources.get_base_manager_resources(), Resources.PREMIUM360_LINKS)


class CPAManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_CPA
    service = Service.CPA
    resources = Resources.get_base_manager_resources()


class BrowserForOrganisationManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_BROWSER_FOR_ORGANISATION
    service = Service.CORP_BROWSER
    resources = (
        *Resources.get_base_manager_resources(),
        Resources.BROWSER_FOR_ORGANISATION_REF_LINKS,
    )


class DesktopManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_DESKTOP
    service = Service.DESKTOP
    resources = (
        *Resources.get_base_manager_resources(),
        Resources.DESKTOP_INT_GUIDE,
        Resources.DESKTOP_BUILD_GUIDE,
        Resources.DESKTOP_MOBILE_GUIDE,
    )


class EdaManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_EDA
    service = Service.EDA
    resources = (*Resources.get_base_manager_resources(), Resources.EDA_LINKS)


class DirectManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_DIRECT
    service = Service.DIRECT
    resources = (*Resources.get_base_manager_resources(), Resources.DIRECT_LINKS)


class BrowserCashbackManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_YA_BROWSER_CASHBACK
    service = Service.YA_BROWSER_CASHBACK
    resources = Resources.get_base_manager_resources()


class RSYAManagerResources(ServiceAvailabilityStructure):
    role = Role.MANAGER_RSYA
    service = Service.RSYA
    resources = Resources.get_base_manager_resources()


class MarketPartnerResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_MARKET
    service = Service.MARKET
    resources = (
        *Resources.get_base_partner_resources(),
        Resources.MARKET_LINKS,
        Resources.MARKET_WIDGETS,
        Resources.MARKET_PROMO_LINKS,
        Resources.MARKET_RULES,
        Resources.ARTICLES,
    )


class TravelPartnerResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_TRAVEL
    service = Service.TRAVEL
    resources = (
        *Resources.get_base_partner_resources(),
        Resources.TRAVEL_LINKS,
        Resources.TRAVEL_WIDGETS,
    )


class GamesPartnerResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_GAMES
    service = Service.GAMES
    resources = Resources.get_base_partner_resources()


class BusinessPartnerResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_BUSINESS
    service = Service.BUSINESS
    resources = (
        *Resources.get_base_partner_resources(),
        Resources.BUSINESS_PROMO_CODE,
        Resources.BUSINESS_WIDGETS,
        Resources.BUSINESS_REF_LINKS,
    )


class TaxiPartnerResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_TAXI
    service = Service.TAXI
    resources = (
        *Resources.get_base_partner_resources(),
        Resources.TAXI_APP_LINKS,
        Resources.TAXI_ORDER_LINKS,
        Resources.TAXI_RULES,
    )


class DesktopPartnerResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_DESKTOP
    service = Service.DESKTOP
    resources = (
        *Resources.get_base_partner_resources(),
        Resources.DESKTOP_INT_GUIDE,
        Resources.DESKTOP_BUILD_GUIDE,
        Resources.DESKTOP_MOBILE_GUIDE,
    )


class AdapterPartnerResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_ADAPTER
    service = Service.ADAPTER
    resources = Resources.get_base_partner_resources()


class RSYAPartnerResources(ServiceAvailabilityStructure):
    role = Role.PARTNER_RSYA
    service = Service.RSYA
    resources = Resources.get_base_partner_resources()


class AdminResources(ServiceAvailabilityStructure):
    role = Role.ADMIN
    service = Service.NEW
    resources = Resources.get_base_admin_resources()


class ResourcesTestData(Enum):
    ADMIN = [AdminResources]
    MANAGER = [
        MarketManagerResources,
        TravelManagerResources,
        TaxiManagerResources,
        BusinessManagerResources,
        GamesManagerResources,
        Premium360ManagerResources,
        CPAManagerResources,
        BrowserForOrganisationManagerResources,
        DesktopManagerResources,
        EdaManagerResources,
        DirectManagerResources,
        BrowserCashbackManagerResources,
        RSYAManagerResources,
    ]
    PARTNER = [
        MarketPartnerResources,
        TravelPartnerResources,
        GamesPartnerResources,
        BusinessPartnerResources,
        TaxiPartnerResources,
        DesktopPartnerResources,
        AdapterPartnerResources,
        RSYAPartnerResources,
    ]
    OFFER_PARTNER = [
        MarketResources,
        MarketTrialResources,
        TravelResources,
        TravelTrialResources,
        TaxiResources,
        TaxiTrialResources,
        GamesResources,
        AdapterResources,
        MarketB2BResources,
        MarketForRetailersResources,
        MarketForStoresResources,
        MarketForStoresTrialResources,
        Mail360Resources,
        BusinessResources,
        BusinessTrialResources,
        DesktopResources,
        DesktopTrialResources,
        CPAResources,
        CPATrialResources,
        MarketForBusinessResources,
        MarketForBusinessTrialResources,
        Premium360Resources,
        BrowserForOrganisationResources,
        BrowserForOrganisationTrialResources,
        EdaResources,
        EdaTrialResources,
        DirectResources,
        DirectTrialResources,
        BrowserCashbackResources,
        BrowserCashbackTrialResources,
        RSYATrialResources,
    ]
    OFFER_PARTNER_WO_TRIAL = [
        MarketResources,
        TravelResources,
        TaxiResources,
        GamesResources,
        AdapterResources,
        MarketB2BResources,
        MarketForRetailersResources,
        MarketForStoresResources,
        Mail360Resources,
        BusinessResources,
        DesktopResources,
        MarketForBusinessResources,
        Premium360Resources,
        BrowserForOrganisationResources,
        EdaResources,
        DirectResources,
        BrowserCashbackResources,
        RSYAResources,
    ]

    def get_resources(self):
        return flat_list([resource.get_resources() for resource in self.value])

    def get_full_resources(self):
        return flat_list([resource.get_full_resources() for resource in self.value])

    def get_data_with_resource(self, resource: Resources):
        for val in self.value:
            val.resources = (resource,)
        return flat_list([resource.get_full_resources() for resource in self.value])
