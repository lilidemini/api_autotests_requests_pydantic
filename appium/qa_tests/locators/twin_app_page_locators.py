from selenium.webdriver.common.by import By


class TwinAppPageLocators(object):
    FLEX_FRAME = (By.CLASS_NAME, 'game-player')
    MORE_ABOUT_GAME = (By.CLASS_NAME, 'play-guard-dialog__open-info')
    MORE_ABOUT_GAME_HIDDEN = (By.CLASS_NAME, 'game-loader_hidden')
