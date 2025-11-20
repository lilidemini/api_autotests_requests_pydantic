from selenium.webdriver.common.by import By


class ChildAccountLocators(object):
    """A class for all locators on every page"""

    CHILD_ACCOUNT_LOGO = (By.CLASS_NAME, 'user-account-pic_child')
    CHILD_ACCOUNT_LOGO_PLUS = (By.CLASS_NAME, 'user-account-pic_plus')
