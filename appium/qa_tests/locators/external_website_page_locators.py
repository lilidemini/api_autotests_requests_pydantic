from selenium.webdriver.common.by import By


class ExternalWebsitePageLocators:
    LINK_FROM_SEARCH = (By.XPATH, '//a[contains(@href, "https://{}")][@target="_blank"]')
    YANDEX_FRAME = (By.XPATH, '//iframe[contains(@src, "yandex.ru/games/")]')
    PASSPORT_POPUP_FRAME = (By.CSS_SELECTOR, '[id="iframe"]')
    PASSPORT_AUTH_POPUP_CLOSE_BUTTON = (By.XPATH, '//button[@data-testid="suggest:header:closer"]')
