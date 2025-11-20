from enum import (
    Enum,
    unique,
)


@unique
class Resources(Enum):
    BASE_DASHBOARD = "dashboard"
    ONBOARDING_DASHBOARD = "onboarding"
    CONSTRUCTOR_STATISTICS = "newstat-constructor"
    READY_STATISTICS = "newstat"
    CPA_INSTRUMENTS = "tools/cpa"
    MARKET_INSTRUMENTS = "tools/market"
    MARKET_LINKS = "tools/market/links"
    MARKET_WIDGETS = "tools/market/widgets"
    MARKET_PROMO_LINKS = "tools/market/promolinks"
    MARKET_PROMO_CODE = "tools/market/promo"
    MARKET_MANAGER_PROMO_CODES = "tools/market/promocodes"
    TRAVEL_LINKS = "tools/travel/links"
    TRAVEL_WIDGETS = "tools/travel/widget"
    TAXI_APP_LINKS = "tools/taxi/app-link"
    TAXI_ORDER_LINKS = "tools/taxi/order-link"
    MARKET_B2B_INVITE = "tools/market/referral"
    MAIL360_LINKS = "tools/360-business"
    PREMIUM360_LINKS = "tools/360-premium"
    BUSINESS_PROMO_CODE = "tools/business/promo"
    BUSINESS_WIDGETS = "tools/business/widget"
    BUSINESS_REF_LINKS = "tools/business/referral"
    MARKET_FOR_BUSINESS_LINKS = "tools/market-for-business/links"
    BROWSER_FOR_ORGANISATION_REF_LINKS = "tools/browser/link"
    EDA_LINKS = "tools/eda/link"
    DIRECT_LINKS = "tools/direct/link"
    PROGRAMS = "cpa/offers"
    CREATIVES = "creatives"
    CREATIVES_SHOWS = "creatives/shows"
    CREATIVES_ACTS = "creatives/acts"
    CREATIVES_AUTO = "creatives/auto"
    PLACES = "places"
    CONTRACTS = "service-contracts"
    FINANCE = "finance"
    PRODUCTS = "products"
    PRODUCTS_JOURNAL = "products/journal"
    PRODUCTS_SETS = "sets"
    ACTS = "actsnewstat"
    MARKET_RULES = "market-rules"
    TAXI_RULES = "taxi-rules"
    DESKTOP_INT_GUIDE = "guides/desktop_integration"
    DESKTOP_BUILD_GUIDE = "guides/get_desktop_build"
    DESKTOP_MOBILE_GUIDE = "guides/get_mobile_build"
    ARTICLES = "articles"
    MANAGER_PLACES = "manager-places"
    USERS = "users"
    USER_INVITATION_JOURNAL = "users/invitation-journal"
    SOFT = "software"
    CLIDS = "clids"
    PAY_TYPE = "paytype"
    TABS = "tabs"
    ADMIN_USERS = "admin/users"
    TOOLS = "admin/tools"
    ADMIN_LINKS = "links"
    ADMIN_NOTIFICATIONS = "admin/notifications"
    ADMIN_PROMOCODES = "admin/promocodes"
    APK = "apk"
    INTAKES = "intake"
    AUDIT = "audit"
    ASSESSOR = "assessors"
    ASSESSOR_MAILS = "emails"
    MANAGER_CONTRACTS = "contracts"
    RECEIPTS = "receipts"

    # only partner bloggers resources
    CPA_POSTS = "cpa/posts"

    @classmethod
    def get_base_offer_partner_resources(cls):
        return [
            cls.ONBOARDING_DASHBOARD,
            cls.READY_STATISTICS,
            cls.CONSTRUCTOR_STATISTICS,
            cls.PROGRAMS,
            cls.CREATIVES,
            cls.CREATIVES_SHOWS,
            cls.CREATIVES_ACTS,
            cls.CREATIVES_AUTO,
            cls.PLACES,
            cls.PRODUCTS,
            cls.ACTS,
        ]

    @classmethod
    def get_base_partner_resources(cls):
        return [
            cls.BASE_DASHBOARD,
            cls.READY_STATISTICS,
            cls.CONSTRUCTOR_STATISTICS,
            cls.CREATIVES,
            cls.CREATIVES_SHOWS,
            cls.CREATIVES_ACTS,
            cls.CREATIVES_AUTO,
            cls.CONTRACTS,
            cls.PRODUCTS,
            cls.PRODUCTS_SETS,
            cls.ACTS,
        ]

    @classmethod
    def get_base_manager_resources(cls):
        return [
            cls.BASE_DASHBOARD,
            cls.CONSTRUCTOR_STATISTICS,
            cls.MANAGER_PLACES,
            cls.USERS,
            cls.USER_INVITATION_JOURNAL,
            cls.SOFT,
            cls.CLIDS,
            cls.PAY_TYPE,
            cls.TABS,
            cls.MANAGER_CONTRACTS,
            cls.PRODUCTS,
            cls.ACTS,
            cls.PRODUCTS_SETS,
        ]

    @classmethod
    def get_base_admin_resources(cls):
        return [
            cls.BASE_DASHBOARD,
            cls.CONSTRUCTOR_STATISTICS,
            cls.MARKET_LINKS,
            cls.MARKET_WIDGETS,
            cls.MARKET_MANAGER_PROMO_CODES,
            cls.MARKET_PROMO_LINKS,
            cls.MARKET_B2B_INVITE,
            cls.PROGRAMS,
            cls.MANAGER_PLACES,
            cls.USERS,
            cls.USER_INVITATION_JOURNAL,
            cls.SOFT,
            cls.CLIDS,
            cls.PAY_TYPE,
            cls.TABS,
            cls.ADMIN_USERS,
            cls.TOOLS,
            cls.ADMIN_LINKS,
            cls.ADMIN_NOTIFICATIONS,
            cls.ADMIN_PROMOCODES,
            cls.APK,
            cls.INTAKES,
            cls.AUDIT,
            cls.ASSESSOR,
            cls.ASSESSOR_MAILS,
            cls.MANAGER_CONTRACTS,
            cls.PRODUCTS,
            cls.PRODUCTS_JOURNAL,
            cls.PRODUCTS_SETS,
            cls.ACTS,
            cls.MARKET_RULES,
            cls.TAXI_RULES,
            cls.ARTICLES,
        ]

    @classmethod
    def get_pb_base_offer_partner_resources(cls):
        return [
            cls.ONBOARDING_DASHBOARD,
            cls.READY_STATISTICS,
            cls.CPA_POSTS,
            cls.PLACES,
            cls.ACTS,
        ]

    @classmethod
    def get_pb_base_manager_resources(cls):
        return [
            cls.MANAGER_PLACES,
            cls.USERS,
            cls.USER_INVITATION_JOURNAL,
            cls.SOFT,
            cls.CLIDS,
            cls.PAY_TYPE,
            cls.TABS,
            cls.MANAGER_CONTRACTS,
            cls.ACTS,
        ]

    @classmethod
    def get_pb_base_admin_resources(cls):
        return (
            cls.CPA_POSTS,
            cls.MANAGER_PLACES,
            cls.USERS,
            cls.USER_INVITATION_JOURNAL,
            cls.SOFT,
            cls.CLIDS,
            cls.PAY_TYPE,
            cls.TABS,
            cls.ADMIN_USERS,
            cls.TOOLS,
            cls.ADMIN_LINKS,
            cls.ADMIN_NOTIFICATIONS,
            cls.ADMIN_PROMOCODES,
            cls.APK,
            cls.INTAKES,
            cls.ASSESSOR,
            cls.ASSESSOR_MAILS,
            cls.MANAGER_CONTRACTS,
            cls.ACTS,
        )
