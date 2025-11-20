from selenium.webdriver.common.by import By


class ErrorPageLocators(object):
    ERROR_PAGE = (By.XPATH, '//div[contains(@class, "page__page error-page")]')
    TITLE = (By.CLASS_NAME, 'error-page__title')
    DESCRIPTION = (By.CLASS_NAME, 'error-page__description-container')
    FEED_HEADER = (By.XPATH, '//a[contains(@class, "section-header__category-link")]/span')
    FEED_HEADER_LINK = (By.XPATH, '//a[contains(@class, "section-header__category-link")]')
    FEED_TOP_GAMES_BLOCK = (By.CSS_SELECTOR, 'div[data-testid=feed_block_suggested]')

    CATEGORIZED_FEED = (By.CLASS_NAME, 'categorized-feed')
    BUTTON = (By.CLASS_NAME, 'Button2')
    SIMILAR_GAMES = (By.CLASS_NAME, 'game-card')
