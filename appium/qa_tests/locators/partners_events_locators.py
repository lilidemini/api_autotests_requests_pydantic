from selenium.webdriver.common.by import By


class PartnerFeedBlockLocators:
    """A class for all locators on partner events Feed block"""

    BLOCK = (By.CSS_SELECTOR, 'section[class^="FeaturedGamesFeed-critical-catalog-module__feed"]')
    BLOCK_HEADER = (By.CSS_SELECTOR, 'h2[class^="FeaturedGamesFeed-critical-catalog-module__title"]')
    BLOCK_HEADER_LOGO = (By.CSS_SELECTOR, 'img[class^="FeaturedGamesFeed-critical-catalog-module__icon"]')
    BLOCK_HEADER_ARROW = (By.XPATH, '//span[contains(@class,"Icon_type_arrow-pointer")]')
    BLOCK_DESCRIPTION = (
        By.CSS_SELECTOR,
        'div[class^="PartnerPromoSubtitle-critical-catalog-module__subtitle"]',
    )
    BLOCK_DESCRIPTION_LINK = (
        By.CSS_SELECTOR,
        'a[class^="PartnerPromoSubtitle-critical-catalog-module__legalConditions"]',
    )
    BLOCK_MAIN_IMAGE = (
        By.CSS_SELECTOR,
        'img[class^="FeaturedGamesFeed-critical-catalog-module__mainImage"]',
    )
    BLOCK_CAROUSEL = (By.CLASS_NAME, 'FeaturedGamesFeedCarouselGlobal')
    BLOCK_CAROUSEL_ARROW = (By.CSS_SELECTOR, 'button[class*="arrowNext"]')
    BLOCK_CAROUSEL_GAME = (By.CSS_SELECTOR, 'div[class*="game-card_size_hit"]')
    BLOCK_CAROUSEL_MORE_GAMES = (By.CSS_SELECTOR, 'div[class*="ShowMore-critical-catalog-module__blurredWrapper"]')
    OFFER_DISCLAIMER = (By.CSS_SELECTOR, '*[data-testid="FeaturedGamesFeed-disclaimer"]')


class PartnerEventsCurrencyPageLocators:
    """A class for all locators partners events on currency"""

    TBANK_BANNER = (By.XPATH, '//div[contains(@class, "partner-offer-promo")]')
    TBANK_BANNER_INAPP = (By.XPATH, '//div[contains(@class, "PartnerPromo-module")]')
    PACKS_CAROUSEL_INAPP = (
        By.XPATH,
        '//div[contains(@class, "CurrencyPacks")]/div[contains(@class, "Carousel-critical-module")]',
    )
    PARTNER_CATALOGUE_CURRENCY_BUTTON = (By.XPATH, '//div[contains(@class, "partner-offer-promo")]//button')
    PARTNER_INAPP_CURRENCY_BUTTON = (By.XPATH, '//div[contains(@class, "PartnerPromo-module__container")]//button')
    OFFER_DISCLAIMER = (By.CSS_SELECTOR, 'div[class^="PartnerPromo-module__offerDisclaimer"]')


class SidebarLocators:

    SIDEBAR_CATEGORY = (By.CSS_SELECTOR, '*[data-testid="PartnerEvents-listItem-tbank"]')


class PartnerEventsPageLocators:

    GENERAL_BLOCK = (
        By.XPATH,
        '//div[contains(@class, "page__page")]//div[contains(@style, "--partner-events-background-image")]',
    )
    PARTNER_IMAGE = (By.XPATH, '//div[contains(@class, "PartnerEventInfo-critical-catalog-module__icon")]')
    PARTNER_CARD_IMAGE = (By.XPATH, '//div[contains(@class, "artnerEventInfo-critical-catalog-module__background")]')
    PARTNER_TITLE = (By.XPATH, '//div//h1[contains(@class, "PartnerEventInfo-critical-catalog-module__title")]')
    PARTNER_CONTENT = (By.CSS_SELECTOR, '*[data-testid="PartnerEventInfo-subtitle"]')
    PARTNER_CONTENT_LINK = (
        By.XPATH,
        '//div/a[contains(@class, "PartnerEventInfo-critical-catalog-module__flowItemLink")]',
    )
    PARTNER_BUTTON = (
        By.XPATH,
        '//a[contains(@class, "PartnerEventInfo-critical-catalog-module__noLinkDecoration")]/button',
    )
    OFFER_DISCLAIMER = (By.CSS_SELECTOR, '*[data-testid="PartnerEventInfo-disclaimer"]')


class PartnerEventsInfoPageLocators:
    """A class for all locators on partner info popup"""

    MODULE_POPUP = (By.XPATH, '//div[@data-testid="PartnerOfferDetails"]')
    PARTNER_LOGO = (By.XPATH, '//div[contains(@class, "partnerIcon")]')
    TITLE = (By.XPATH, '//span[contains(@class, "partnerOfferTitle")]')
    DETAILS = (By.XPATH, '//ul[contains(@class, "partnerOfferDetailsList")]')
    DETAILS_LINKS = (By.XPATH, '//a[contains(@class, "partnerOfferDetailsLink")]')
    PROMO_RULES_LINK = (By.XPATH, '//span[text()="Подробнее об условиях"]')
    LOYALTY_PROGRAM = (By.XPATH, '//span[text()="Программа лояльности Black"]')
    CARD_INFO = (By.XPATH, '//span[text()="Тарифы дебетовой карты Black"]')
    BUTTON = (By.XPATH, '//button[contains(@class, "partnerOfferCtaButton")]')
    CLOSE_BUTTON = (By.CLASS_NAME, 'close-button_type_popup')
    CLOSE_DRAWER = (By.CSS_SELECTOR, 'div[class^="drawer-critical-module__handle"]')


class PartnerEventsIFrameLocators:
    """A class for locators on partner iframe popup"""

    PARTNER_MODULE = (By.XPATH, '//div[@data-testid="TBankModal"]')
    PARTNER_IFRAME = (By.XPATH, '//iframe[@data-testid="tbank-iframe"]')
    PARTNER_MODULE_CLOSE_BUTTON = (By.CLASS_NAME, 'close-button_type_popup')


class PartnerTooltipLocators:
    """A class for locators on partner tooltip"""

    PARTNER_TOOLTIP = (By.CSS_SELECTOR, '*[data-testid="partner-balance-tooltip"]')
    CLOSE_BUTTON = (By.CSS_SELECTOR, '*[data-testid="partner-balance-tooltip"] .close-button_type_popup-inner')
