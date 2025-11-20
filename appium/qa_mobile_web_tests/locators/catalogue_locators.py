from appium.webdriver.common.appiumby import AppiumBy

class CataloguePageLocators:
    PORTAL_CURRENCY = (AppiumBy.XPATH, '//span[@class = "balance__portal-currency-wrapper"]')
    HEADER_LOGO = (AppiumBy.XPATH, '//span[@class = "single_logo"]')
    LOGIN_BUTTON = (AppiumBy.XPATH, '//div[@class = "user-account"]')
    FEED = (AppiumBy.XPATH, '//div[@class = "app__container"]')
    GAME_CARD = (AppiumBy.CSS_SELECTOR, '.game-card')
    GAME_CARD_RECOMMENDED_LIST = (AppiumBy.XPATH, '//div[@class = "app__container"]')
