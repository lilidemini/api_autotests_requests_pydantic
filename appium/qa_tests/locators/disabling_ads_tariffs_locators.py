from selenium.webdriver.common.by import By


class AdvDisablingTariffsLocators:
    POPUP = (By.XPATH, '//div[@data-testid="DisableAdvModal"]/div')
    POPUP_ALREADY_OPEN = (By.XPATH, '//div[@data-testid="DisableAdvModal"]//div[contains(@style, "opacity: 1")]')
    CONTINUE_BUTTON = (By.XPATH, '//div[@data-testid="DisableAdvModal"]//button')
    CLOSE_BUTTON = (By.XPATH, '//div[@data-testid="DisableAdvModal"]//span[contains(@class, "close-button")]')
    LOGO = (By.XPATH, '//div[contains(@class, "DisableAdvModalContent-module__title")]')
    TITLE = (By.XPATH, '//div[@data-testid="DisableAdvModal"]//img[contains(@class, "logo")]')
    ONE_DAY_TARIFF = (By.XPATH, '//div[@data-testid="no_ads.1"]')
    ONE_MONTH_TARIFF = (By.XPATH, '//div[@data-testid="no_ads.30"]')
    TARIFFS_PRICE = (By.XPATH, '//div[@data-testid="{}"]/div[contains(@class, "price")]')
