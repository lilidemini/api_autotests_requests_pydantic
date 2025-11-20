from selenium.webdriver.common.by import By


class PlayhopXsollaAuthLocators(object):
    XSOLLA_AUTH_FRAME = (By.XPATH, '//*[@id="xl_auth"]/iframe')

    XSOLLA_LOGIN_EMAIL = (By.XPATH, '//*[@data-testid="log-in-form__fields-universal"]')
    XSOLLA_LOGIN_PASSWORD = (By.XPATH, '//*[@data-testid="log-in-form__fields-password"]')
    XSOLLA_LOGIN_BUTTON = (By.XPATH, '//*[@data-testid="login-form__button-submit"]')

    XSOLLA_REGISTER_BUTTON = (By.XPATH, '//*[@data-testid="signUp_tab-link"]')
    XSOLLA_REGISTER_EMAIL_INPUT = (By.XPATH, '//*[@data-testid="sign-up-form__fields-email"]')
    XSOLLA_REGISTER_PASSWORD_INPUT = (By.XPATH, '//*[@data-testid="sign-up-form__fields-password"]')
    XSOLLA_CREATE_ACCOUNT_BUTTON = (By.XPATH, '//*[@data-testid="sign-up-form__button-submit"]')
