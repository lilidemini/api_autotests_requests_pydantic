from selenium.webdriver.common.by import By


class SDKLocators(object):
    STICKY_ADV = (By.XPATH, '//a[contains(text(), "Sticky Adv")]')
    METHODS = (By.ID, 'adv-methods')
    STICKY_SHOW = (By.XPATH, '/html/body/div/p[1]/button')
    STICKY_HIDE = (By.XPATH, '/html/body/div/p[2]/button')
    STICKY_RESULT = (By.ID, 'result')
