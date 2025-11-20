from data.adv_data import InterstitialAdvType
from locators.promo_locators import PromoOnboardingLocators
from locators.adv_locators import GoogleInstreamLocators, InterstitialLocators

# международные типы рекламы
INT_ADV_TYPES_BY_LOCATOR = {
    GoogleInstreamLocators.INSTREAM_IFRAME: InterstitialAdvType.INSTREAM,
    InterstitialLocators.ADSENSE_FULLSCREEN_ADV: InterstitialAdvType.ADSENSE,
    InterstitialLocators.FULLSCREEN_ADV_PLACEHOLDER: InterstitialAdvType.GOOGLE,
}

# все доступные в РФ типы рекламы/промо
RU_ADV_TYPES_BY_LOCATOR = {
    InterstitialLocators.MODAL_AD_PCODE: InterstitialAdvType.PCODE,
    PromoOnboardingLocators.PROMO_ONBOARDING: InterstitialAdvType.PROMO,
    InterstitialLocators.MODAL_AD_CROSS_UNITED: InterstitialAdvType.RSYA,
}
