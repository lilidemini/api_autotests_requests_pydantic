from selenium.webdriver.common.by import By


class DistAppPageLocators(object):

    GAME_FRAME = (By.ID, 'game-frame')
    HEADER = (By.CLASS_NAME, 'play-game-minified-header__middle')
    HEADER_GAME_TITLE = (By.CLASS_NAME, 'play-game-minified-header__title')
    HEADER_FULLSCREEN = (By.CLASS_NAME, 'play-game-minified-header__fullscreen')
    HEADER_BALANCE = (By.CLASS_NAME, 'play-game-minified-header__action_balance')
