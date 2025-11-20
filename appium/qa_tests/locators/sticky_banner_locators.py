from selenium.webdriver.common.by import By


class StickyBannerLocators(object):
    STICKY_BANNER_YANDEX = (By.CLASS_NAME, 'yandex-sticky-adv-banner')
    STICKY_BANNER = (By.XPATH, '//div[contains(@id, "sticky")]')
    STICKY_BANNER_LANDSCAPE = (By.ID, 'yandex-adv-sticky-banner-landscape')
    STICKY_BANNER_PORTRAIT = (By.ID, 'yandex-adv-sticky-banner-portrait')
    STICKY_BANNER_GOOGLE = (By.CSS_SELECTOR, '*[data-testid="sticky-banner_desktop_right_google"]')
    STICKY_BANNER_GOOGLE_SPINNER = (By.CLASS_NAME, 'google-sticky-adv-banner__spinner')
    STICKY_BANNER_INNER_AD = (By.XPATH, '//div[@data-name="adWrapper"]')
    STICKY_BANNER_GOOGLE_MOBILE_PORTRAIT = (By.CSS_SELECTOR, '*[data-testid="sticky-banner_portrait_bottom_google"]')
    STICKY_BANNER_GOOGLE_MOBILE_LANDSCAPE = (By.CSS_SELECTOR, '*[data-testid="sticky-banner_landscape_bottom_google"]')
    STICKY_BANNER_GOOGLE_MOBILE_LANDSCAPE_UPPER = (
        By.CSS_SELECTOR,
        '*[data-testid="sticky-banner_landscape_upper_google"]',
    )
    STICKY_BANNER_ADSENSE_BLOCK = (By.XPATH, '//ins[contains(@data-ad-slot, "{}")]')
    STICKY_BANNER_GOOGLE_MOCKED = (
        By.ID,
        'google-adv-sticky-banner-desktop',
    )  # на моки специально не вешаем data-testid, чтобы не допустить их пропуска на прод
    STICKY_BANNER_GOOGLE_MOCKED_MOBILE_PORTRAIT = (By.ID, "google-adv-sticky-banner-portrait")
    STICKY_BANNER_GOOGLE_MOCKED_MOBILE_LANDSCAPE = (
        By.XPATH,
        '//div[contains(@id, "google-adv-sticky-banner-landscape")]',
    )
    STICKY_BANNER_PROMO_VERTICAL = (By.XPATH, '//div[contains(@class, "PromoVerticalBanner")]')
    STICKY_BANNER_PROMO_HORIZONTAL_LANDSCAPE = (
        By.XPATH,
        '//div[@id="yandex-adv-sticky-banner-landscape"]//div[contains(@class, "PromoHorizontalBanner")]',
    )
    STICKY_BANNER_PROMO_HORIZONTAL_PORTRAIT = (
        By.XPATH,
        '//div[@id="yandex-adv-sticky-banner-portrait"]//div[contains(@class, "PromoHorizontalBanner")]',
    )
