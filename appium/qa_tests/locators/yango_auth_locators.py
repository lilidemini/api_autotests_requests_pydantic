from selenium.webdriver.common.by import By


class YangoAuthLocators:
    PHONE_INPUT = (By.CSS_SELECTOR, '*[data-testid=text-field-input]')
    CLEAR_PHONE_BTN = (By.CSS_SELECTOR, '*[data-testid=int-phone-clear-input-btn]')
    NEXT_BUTTON = (By.CSS_SELECTOR, '*[data-testid=phone-next]')
    TRACK_ID = (By.CLASS_NAME, 'track-updater')
    SMS_CODE_INPUT = (By.CSS_SELECTOR, '*[data-testid="code-input"]')

    ACCOUNT_SUGGEST_LIST = (By.CSS_SELECTOR, '*[class*=AccountSuggestList]')
    ACCOUNT_SUGGEST_ITEM = (By.XPATH, '//*[@class="UserLogin"]//*[text()="{}"]')
