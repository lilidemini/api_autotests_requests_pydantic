from selenium.webdriver.common.by import By


class InternationalCommonPageLocators(object):
    """A class for common locators on international tests"""

    GOOGLE_GDPR_CONSENT_BUTTON = (By.XPATH, '//button[contains(@class, "fc-cta-consent")]')
    GOOGLE_GDPR_MANAGE_OPTIONS_BUTTONS = (By.XPATH, '//button[contains(@class, "fc-cta-manage-options")]')
    GOOGLE_GDPR_OVERLAY = (By.XPATH, '//div[contains(@class, "fc-dialog-overlay")]')
    GOOGLE_GDPR_DIALOG = (By.XPATH, '//div[contains(@class, "fc-dialog fc-choice-dialog")]')
