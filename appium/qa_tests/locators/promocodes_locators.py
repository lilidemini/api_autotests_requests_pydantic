from selenium.webdriver.common.by import By


class PromocodesLocators(object):
    """A class for all promocodes locators"""

    # Экспериментальная фича
    PROMOCODES_MODAL = (By.XPATH, '//div[@data-testid="PromocodesModal"]')
    PROMOCODES_MODAL_ACTIVATE_BUTTON = (By.XPATH, '//span[@data-testid="PromocodesRepaymentStateButton-ButtonContent"]')
    PROMOCODES_MODAL_REPAYMENT_STEP = (By.XPATH, '//*[@data-testid="PromocodesRepaymentState"]')
    PROMOCODES_MODAL_CLOSE_BUTTON = (
        By.XPATH,
        '//span[@class="Icon Icon_size_m close-button close-button_color_black close-button_type_popup "]',
    )
    PROMOCODES_MODAL_CANCEL_BUTTON = (By.XPATH, '//span[contains(text(),"{}")]')
    PROMOCODES_VALIDATION_FORM = (By.XPATH, '//form[@data-testid="PromocodesValidateForm"]')
    PROMOCODES_INPUT = (By.XPATH, '//input[@data-testid="PromocodeInput"]')
    PROMOCODES_ENTRY_POINT_CATALOGUE_SIDEBAR = (By.XPATH, '//span[contains(@class, "inks__link_redeem-code")]')
    PROMOCODES_ENTRY_POINT_CATALOGUE_BALANCE_BADGE = (By.CLASS_NAME, 'balance-badge__promocodes-reedem-code')
    PROMOCODES_ENTRY_POINT_GAME_PAGE = (By.CLASS_NAME, 'play-game-header-menu__promocodes-block')
    PROMOCODES_POPUP_BUTTON = (By.XPATH, '//button[@data-testid="PromocodePopupButton"]')
    PROMOCODES_OPEN_GAME_BUTTON = (By.XPATH, '//span[contains(text(),"{}")]')
