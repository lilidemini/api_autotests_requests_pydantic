from selenium.webdriver.common.by import By


class LeftMenuPageLocators:
    """A class for all locators on search results page"""

    BURGER_MOBILE = (By.CLASS_NAME, 'burger__wrapper')
    BURGER_MOBILE_FOR_NEW = (By.CSS_SELECTOR, '.burger.burger_badge')
    CLOSE_SIDEBAR_BUTTON_MOBILE = (
        By.XPATH,
        '//div[contains(@class, "LogoWrapper")]//div[contains(@class, "burger burger_open")]',
    )
    LEFT_MENU = (By.CLASS_NAME, 'left-panel__wrapper')
    MOBILE_LEFT_MENU_OPENED = (By.XPATH, '//div[contains(@class, "left-panel__wrapper_open")]')
    CATEGORIES_HEADER = (By.XPATH, '//a[contains(@class, "block-header")][contains(@href, "/{}")]')
    CATEGORIES_LIST = (By.CSS_SELECTOR, '[data-testid="categories-list"]')
    CATEGORIES_EXTEND_BUTTON_ARROW = (
        By.XPATH,
        '//button[@class="categories-block__button"]/span[contains(@class, "arrow-down")]',
    )
    CATEGORY = (By.CLASS_NAME, 'category')
    CATEGORY_ACTIVE = (By.CLASS_NAME, 'category_active')
    CATEGORY_ACTIVE_ICON = (By.CSS_SELECTOR, '.category_active .Icon')
    CATEGORY_ICON = (By.CLASS_NAME, 'category__icon')
    CATEGORY_COUNTER = (By.CLASS_NAME, 'category__counter')
    LAST_TAG = (By.CSS_SELECTOR, '.tags__list li:last-child')
    TAGS_HEADER = (By.XPATH, '//a[contains(@class, "block-header")][contains(@href, "/{}")]')
    TAGS_MAIN = (By.CLASS_NAME, '//div[@class="left-panel__content"]/div[3]')
    TAGS_LIST = (By.CLASS_NAME, 'tags-block__list')
    TAG = (By.CLASS_NAME, 'tags-block__link')
    TAG_ACTIVE = (
        By.XPATH,
        '//span[contains(@class, "tag-critical-catalog-module__active")]/*[@data-testid="Tag-Title"]',
    )
    TAG_TITLE = (By.CSS_SELECTOR, '[data-testid="Tag-Title"]')
    TAG_CLICKABLE = (By.CSS_SELECTOR, '[data-testid="TagClickable"]')
    TAG_COUNTER = (By.CSS_SELECTOR, '[data-testid="Tag-Counter"]')
    TAG_SHOW_ALL = (By.CLASS_NAME, 'tags-block__all-link')
    TAGS_PAGE_ONE_TAG = (By.CSS_SELECTOR, '[data-testid*="tag-"]')
    TAGS_PAGE_HEADER = (By.CLASS_NAME, 'section-header')
    CATEGORY_ITEM = (By.CLASS_NAME, 'categories-block__list-item')
    CATEGORY_ITEM_MOBILE = (By.CLASS_NAME, 'category-link')
    CATEGORY_ITEM_TITLE = (By.CLASS_NAME, 'category__title')
    NEW_CATEGORY = (By.CSS_SELECTOR, '[data-name="new"]')
    NEW_CATEGORY_COUNTER = (By.XPATH, '//span[@data-name="new"]/span[contains(@class, "category__counter")]')
    PROMOS_CATEGORY = (By.CSS_SELECTOR, '[data-name="promos"]')
    EDITORS_CHOICE = (By.CSS_SELECTOR, '[data-name="editors_choice"]')
    CASINO_CATEGORY = (By.CSS_SELECTOR, '[data-name="casino"]')
    ARCADE = (By.CSS_SELECTOR, '[data-name="arcade"]')
    GAMES_CATALOGUE = (By.XPATH, '//a[contains(@class, "link")][@href="/{}"]')
    DEVELOPERS = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "/games/for-developers")]')
    PUBLISHER_LINK = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "utm_content=publishers")]')
    HELP_LINK = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "troubleshooting")]')
    TERMS_OF_USE = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "games_termsofuse")]')
    CONFIDENTIAL = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "confidential")]')
    RECOMENDATION_RULES = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "recommendations")]')
    COPYRIGHT = (By.XPATH, '//div[contains(@class, "copyright left-panel")]')
    LANG_SELECTOR = (By.CSS_SELECTOR, '.left-panel__block *[class*=Select-critical-module__select]')
    LANG_SELECTOR_ITEM = (
        By.XPATH,
        '//*[contains(@class, "langSelector-module__menu-item") and contains(text(), "{}")]',
    )
    LEFT_PANEL_LINKS = (By.CLASS_NAME, 'left-panel__links')
    SIDEBAR_EXPANDABLE = (By.CLASS_NAME, 'left-panel__wrapper')


class PlayhopLeftMenuPageLocators(LeftMenuPageLocators):
    DEVELOPERS = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "/developers")]')
    HELP_LINK = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "support")]')
    TERMS_OF_USE = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "termsofuse")]')

    ABOUT_LINK = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "/about")]')
    FAQ_LINK = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "/faq")]')
    JOBS_LINK = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "/jobs")]')
    DSA_LINK = (By.XPATH, '//a[contains(@class, "link")][contains(@href, "/dsa")]')
