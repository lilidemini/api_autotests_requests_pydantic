from selenium.webdriver.common.by import By


class MainPageLocators:
    """A class for all locators on every page"""

    HEADER_LOGO = (By.CSS_SELECTOR, '*[data-testid="Header"] .logo-link')
    HEADER_CENTER = (By.CSS_SELECTOR, '*[data-testid="Header"] [class*=content]')
    HEADER_ACTIONS = (By.CSS_SELECTOR, '*[data-testid="Header"] [class*=right]')
    HEADER_GENERAL_LOGO = (By.CLASS_NAME, 'logo-link')
    HEADER_SINGLE_LOGO = (By.CSS_SELECTOR, 'img.logotype__part')
    HEADER_DISTRIB_SINGLE_LOGO = (By.XPATH, '//img[contains(@class, "logotype") and contains(@src, "empty")]')

    PLUS_LINK = (By.CLASS_NAME, 'YaPlus__text')
    PLUS_ICON = (By.CLASS_NAME, 'YaPlus__sign')
    LOGIN_BUTTON = (By.CSS_SELECTOR, '*[data-testid="LoginButton-Button"]')
    USER_PASSPORT_CONTROL = (By.CSS_SELECTOR, '*[data-testid="UserAccount"]')
    USER_PASSPORT_CONTROL_NO_LOGIN = (By.CSS_SELECTOR, '*[data-testid="UserAccountUnauthorized"]')
    CANONICAL = (By.XPATH, '//link[@rel="canonical"]')
    ALTERNATE = (By.XPATH, '//link[@rel="alternate"]')
    PRELOAD = (By.XPATH, '//link[@rel="preload"]')

    TO_ALL_GAMES = (By.CSS_SELECTOR, '*[data-name="common"]')

    HTML_ELEMENT = (By.CSS_SELECTOR, 'html')
    HTML_LANG_EN = (By.XPATH, 'html[@lang="en"]')
    HTML_LANG_RU = (By.XPATH, 'html[@lang="ru"]')
    HTML_LANG_PER_LANG = (By.XPATH, 'html[@lang="{}"]')

    MANIFEST_LINK = (By.XPATH, '//link[@rel="manifest"]')

    REVIEWS_SUMMARY_BLOCK = (By.XPATH, '//section[contains(@class, "ReviewsSummaryBlock-module__reviewsSection")]')

    SEO_META_OG_IMAGE_ELEMENT = (By.CSS_SELECTOR, 'meta[property="og:image"]')
    SEO_META_OG_IMAGE_CONTENT = (By.XPATH, '//img[contains(@style, "display: block;")]')


class PlayhopMainPageLocators(MainPageLocators):
    """A class for all locators on every page"""

    HEADER_LOGO_PART_YANDEX = (By.CLASS_NAME, 'domain-logo__image')  # на плейхопе 2 картинки не 3
    HEADER_LOGO_TEXT_GAMES = (By.CLASS_NAME, 'domain-logo__text')

    LOGIN_BUTTON = (By.CLASS_NAME, 'login-button')

    USER_PASSPORT_CLOSE_POPUP = (By.CLASS_NAME, 'close-button_type_popup-inner')
    USER_ACCOUNT = (By.CLASS_NAME, 'user-account')
    USER_NAME = (By.CLASS_NAME, 'user-popup__user-name')

    TO_PROFILE = (By.XPATH, '//a[contains(@href, "/user")]')


class TvMainPageLocators:
    """A class for all locators on every page"""

    HEADER_TV_SUP_BTN = (By.ID, 'tv-support')
