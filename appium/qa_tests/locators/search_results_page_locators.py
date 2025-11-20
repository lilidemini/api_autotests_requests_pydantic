from selenium.webdriver.common.by import By


class SearchResultsPageLocators(object):
    """A class for all locators on search results page"""

    SEARCH_RESULTS = (By.CLASS_NAME, 'feed_block_found')
