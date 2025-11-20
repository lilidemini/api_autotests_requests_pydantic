from selenium.webdriver.common.by import By


class FooterLocators(object):
    """A class for all locators on catalogue page"""

    FOOTER = (By.CLASS_NAME, 'footer')
    FOOTER_BLOCK = (By.XPATH, '//footer[contains(@class, "footer")]')
    FOOTER_PARTNERS_BLOCK = (By.CLASS_NAME, 'footer__partners')
    FOOTER_PARTNERS_BLOCK_HEADER = (
        By.XPATH,
        '//article[@class="footer__partners"]//span[@class="section-header__text"]',
    )
    FOOTER_PARTNERS_BLOCK_TEXT = (
        By.XPATH,
        '//article[@class="footer__partners"]//p[@class="footer__text"]',
    )
    FOOTER_BLOCK_HEADER = (By.CLASS_NAME, 'section-header__text')
    FOOTER_BLOCK_TEXT = (By.CLASS_NAME, 'footer__text')
    FOOTER_SHORTCUT_BLOCK = (By.CSS_SELECTOR, '.footer__shortcut')
    FOOTER_SHORTCUT_BLOCK_HEADER = (
        By.XPATH,
        '//article[contains(@class, "footer__shortcut")]//span[@class="section-header__text"]',
    )
    FOOTER_SHORTCUT_BLOCK_TEXT = (
        By.XPATH,
        '//article[contains(@class, "footer__shortcut")]//p[@class="footer__text"]',
    )
    FOOTER_IMAGE = (By.CLASS_NAME, 'footer__image')
    FOOTER_PARTNERS_BUTTON = (By.CSS_SELECTOR, '*[data-testid="FooterButton-Partner"]')
    FOOTER_SHORTCUT_BUTTON = (By.CSS_SELECTOR, '*[data-testid="FooterButton-Shortcut"]')
    FOOTER_LINKS = (By.CLASS_NAME, 'footer__links')
    FOOTER_LINKS_EXACT_LINK = (By.CLASS_NAME, 'footer-links__link')
    FOOTER_BLOCKS = (By.CLASS_NAME, 'footer__blocks')
    FOOTER_COPYRIGHT = (By.CLASS_NAME, 'footer-links__copyright')
    FOOTER_COPYRIGHT_DATES = (
        By.XPATH,
        '//div[contains(@class, "footer-links__copyright")]/span[@class="copyright__dates"]',
    )
    FOOTER_COPYRIGHT_DATA_LINK = (
        By.XPATH,
        '//div[contains(@class, "footer-links__copyright")]/a[contains(@class, "copyright__company-info")]',
    )
    FOOTER_LINK = (By.XPATH, '//a[@class="footer-links__link"][contains(text(),"{}")]')
