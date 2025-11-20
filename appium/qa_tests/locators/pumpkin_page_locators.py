from selenium.webdriver.common.by import By


class PumpkinPageLocators:
    PUMPKIN_LOGO = (By.CLASS_NAME, 'error-screen__logo')
    PUMPKIN_ERROR_INFO = (By.CLASS_NAME, 'error-screen__info')
    PUMPKIN_RELOAD_LINK = (By.CLASS_NAME, 'error-screen__reload')
