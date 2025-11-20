from selenium.webdriver.common.by import By


class BalancePopupPageLocators:

    BALANCE_POPUP = (By.CLASS_NAME, 'balance-popup__wrapper')
    BALANCE_POPUP_AMOUNT = (By.CLASS_NAME, 'balance-badge__portal-currency')
    BALANCE_POPUP_CLOSE_BUTTON = (By.CSS_SELECTOR, '.balance-popup_new_design .close-button')
    BALANCE_POPUP_GAMES_ACCEPT_PORTAL_CURRENCY = (By.CLASS_NAME, 'balance-popup-info-box__games-link-text')
    BALANCE_POPUP_PROMO_BLOCK = (By.CSS_SELECTOR, '.balance-popup__promos')
    BALANCE_POPUP_BUTTON = (By.CSS_SELECTOR, '*[data-testid="BalancePopup-refillButton"]')
