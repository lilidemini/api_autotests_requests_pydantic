from selenium.webdriver.common.by import By


class DeveloperPageLocators(object):
    DEVELOPER_CARD = (By.CLASS_NAME, 'developer-card')
    DEVELOPER_ICON = (By.CLASS_NAME, 'developer-icon-games')
    DEVELOPER_NAME = (By.CLASS_NAME, 'developer-card__name')
    DEVELOPER_TOTAL_GAMES = (By.CLASS_NAME, 'developer-card__games-total')

    LOGO_GAME_ICON = (By.CLASS_NAME, 'developer-icon-games__icon')
