from selenium.webdriver.common.by import By


class UtilityLocators:
    ALL_INNER_ELEMENTS = (By.XPATH, './/*')
    PAGE_BODY = (By.TAG_NAME, 'body')
    PREFORMATTED_TEXT_ELEMENT = (By.TAG_NAME, 'pre')
    LAUNCH_ERRORS = (By.CSS_SELECTOR, 'body > pre')
    INPUT_BUTTON = (By.ID, 'inputbox')
    PASTE_ELEMENT = (By.ID, 'paste')
    YNDX_BUG_ICON = (By.CLASS_NAME, 'YndxBug-Icon')
    YNDX_ULITOCHKA_ICON = (By.ID, 'ulitochka-container')
    GAME_RATING_ICON = (By.XPATH, '//span[contains(@class, "game-badges__game-quality-badge")]')
    VERSION_INDEX = (By.XPATH, "//link[@data-chunk='index']")


class ExternalElementsLocators:
    """A class for external elements locators (popups, etc)"""

    SHORTCUT_DESKTOP_POPUP = (By.CSS_SELECTOR, '.shortcut-popup-desktop')
    SHORTCUT_MOBILE_ANDROID_POPUP = (By.CSS_SELECTOR, '.shortcut-popup-android')
    INSTALL_BUTTON = (By.CLASS_NAME, 'shortcut-popup-desktop__install-button')
    LATER_BUTTON = (By.CLASS_NAME, 'shortcut-popup-desktop__close-button')
    CLOSE_BUTTON_ANDROID = (By.XPATH, '//span[contains(@class, "shortcut-popup-android__close-button")]')
    SHORTCUT_CLICK_BUTTON = (By.CLASS_NAME, 'shortcut-popup-desktop__{}-button')
    TEXT = (By.CLASS_NAME, 'shortcut-popup-desktop__description')
    ANIMATED_LOGO = (By.CLASS_NAME, 'shortcut-icon__games_logo')

    PORTAL_CURRENCY = (By.CLASS_NAME, 'portal-currency')

    BALANCE_REFILL = (By.CLASS_NAME, 'balance-refill__container')
    BALANCE_REFILL_TOP_UP_BUTTON = (By.XPATH, '//button[@data-testid="BalanceRefill-Button"]')
    BALANCE_REFILL_MOBILE = (By.CLASS_NAME, 'balance-refill__drawer-content')
    BALANCE_REFILL_CLOSE_BUTTON = (By.CSS_SELECTOR, '[data-testid="BalanceRefill"] .close-button')
    BALANCE_REFILL_CLOSE_BUTTON_MOBILE = (By.CLASS_NAME, 'close-button_type_popup-inner')
    BALANCE_REFILL_CURRENT = (By.CLASS_NAME, 'balance-refill__current')
    BALANCE_REFILL_TITLE = (By.CLASS_NAME, 'balance-refill__title')
    BALANCE_REFILL_MOBILE_HEADER = (By.CLASS_NAME, 'balance-refill__header-wrapper')
    BALANCE_REFILL_HEADER_CURRENCY_AMOUNT = (By.CLASS_NAME, 'portal-currency__value')
    BALANCE_REFILL_HEADER_CURRENCY_SPINNER = (By.CLASS_NAME, 'balance__spinner')
    BALANCE_REFILL_DESCRIPTION = (By.CSS_SELECTOR, '.balance-refill__description')
    BALANCE_REFILL_PACK = (By.CLASS_NAME, 'balance-refill__pack')
    BALANCE_REFILL_PACK_CUSTOM_AMOUNT = (By.CLASS_NAME, 'balance-refill__pack__trade-provide_custom-text')
    BALANCE_REFILL_PACK_RECEIVE = (By.CLASS_NAME, 'balance-refill__pack__trade-receive')
    BALANCE_REFILL_PACK_PROVIDE = (By.CLASS_NAME, 'balance-refill__pack__trade-provide')
    BALANCE_REFILL_PACK_BADGE = (By.CLASS_NAME, 'balance-refill__pack__trade-badge')
    BALANCE_REFILL_CUSTOM_INPUT_BLOCK = (By.CSS_SELECTOR, '.balance-refill__input')
    BALANCE_REFILL_CUSTOM_INPUT = (By.XPATH, '//input[@max="100000"]')
    BALANCE_REFILL_ACTIVE_ARROW = (By.CLASS_NAME, 'Icon_mod_arrow-input-active')
    BALANCE_REFILL_AUTH_LINK = (By.CLASS_NAME, 'balance-refill__auth-button')
    BALANCE_REFILL_AUTH_ICON = (By.CLASS_NAME, 'balance-refill__auth-icon')
    BALANCE_REFILL_AUTH_TEXT = (By.CLASS_NAME, 'balance-refill__auth-text')
    BALANCE_REFILL_EMAIL_HEADER = (By.CLASS_NAME, 'balance-refill-email__header')
    BALANCE_REFILL_EMAIL_INPUT = (By.CSS_SELECTOR, '*[data-testid="BalanceRefillEmail-Input"]')
    BALANCE_REFILL_FRAME = (By.CLASS_NAME, 'balance-refill__payment')
    BALANCE_REFILL_LOADER = (By.CLASS_NAME, 'payment-baskets__spin')

    BALANCE_REFILL_IFRAME = (By.XPATH, '//iframe[@data-active-iframe]')
    BALANCE_REFILL_XSOLLA = (By.XPATH, '//div[@class="container"]/div[@class="columns"]')
    BALANCE_REFILL_XSOLLA_WIDGET = (By.XPATH, '//a[contains(@href, "payment/credit-card")]')
    BALANCE_REFILL_XSOLLA_CARD_NUMBER = (By.ID, 'x-card-number-control-input-card_number')
    BALANCE_REFILL_XSOLLA_CVV_CODE = (By.ID, 'x-text-control-input-cvv')
    BALANCE_REFILL_XSOLLA_EXPIRED_DATE = (By.ID, 'x-text-control-input-card_month')
    BALANCE_REFILL_XSOLLA_EMAIL_INPUT = (By.ID, 'x-text-control-input-email')
    BALANCE_REFILL_XSOLLA_NEXT = (By.XPATH, '//x-pay-button[@class="pay-button"]//button')
    BALANCE_REFILL_ACCEPT_COOKIE = (By.XPATH, '//button[@id="accept-button"]')
    BALANCE_REFILL_XSOLLA_TOTAL = (By.XPATH, '//x-pay-button[@class="pay-button"]//span')
    BALANCE_REFILL_XSOLLA_MOBILE_TOTAL = (By.XPATH, '//x-pay-button[@class="pay-button"]//span')
    BALANCE_REFILL_XSOLLA_PAYMENT_SUMMARY = (By.CSS_SELECTOR, '.total-text.text-word-break')
    BALANCE_REFILL_XSOLLA_PAYMENTS_METHODS = (By.XPATH, '//x-tabs-component/div[@class="tabs-container"]')
    BALANCE_REFILL_XSOLLA_PAYMENT_METHODS_ITEM = (By.CSS_SELECTOR, '.tabs-container x-payment-method-cell')
    BALANCE_REFILL_XSOLLA_PAYMENT_METHODS_MORE_BUTTON = (By.CSS_SELECTOR, '.tabs-container x-more-button-cell a')
    BALANCE_REFILL_XSOLLA_PAYMENT_METHODS_MORE_ITEM = (By.CSS_SELECTOR, '.methods-list-wrapper x-payment-method')
    BALANCE_REFILL_XSOLLA_PAYMENTS_METHOD_CARD = (By.ID, 'x-card-number-control-input-card_number')
    BALANCE_REFILL_XSOLLA_VERIFICATION_3D_FORM = (By.CLASS_NAME, 'xsolla-verify3d')
    BALANCE_REFILL_XSOLLA_VERIFICATION_3D_SUBMIT = (By.ID, 'xps-submit-button')
    BALANCE_REFILL_XSOLLA_PURCHASE_LOADER = (By.CLASS_NAME, 'loader')
    BALANCE_REFILL_TRUST_TOTAL = (By.CLASS_NAME, 'YpcHeader-TotalPrice')
    BALANCE_REFILL_TRUST_NEW_CARD = (By.XPATH, '//*[ancestor::article[contains(@class, "YpcNewBankCard")]]')
    BALANCE_REFILL_TRUST_NEW_CARD_MOBILE = (By.XPATH, '//input[@value="new_card"]')
    BALANCE_REFILL_TRUST_NEW_PAYMENT_METHOD_BUTTON = (By.CLASS_NAME, 'YpcSelect-Button')
    BALANCE_REFILL_TRUST_NEW_PAYMENT_METHOD_ON_PHONE_PURCHASE_BUTTON = (
        By.CSS_SELECTOR,
        'button[class*=YpcPaymentForm-BackButton]',
    )
    BALANCE_REFILL_TRUST_SBP = (By.XPATH, '//*[ancestor::article[contains(@class, "YpcFasterPaymentsSystem")]]')
    BALANCE_REFILL_TRUST_SBP_BUTTON = (
        By.XPATH,
        '//button[contains(@class, "YpcPaymentForm-PaymentButton") and .//i[contains(@class, "YpcIcon_name_faster")]]',
    )
    BALANCE_REFILL_TRUST_SBP_QR = (By.CLASS_NAME, 'YpcFpsFrame-QrCode')
    BALANCE_REFILL_TRUST_CARD_FRAME = (By.CLASS_NAME, 'YpcDieHardFrame')
    BALANCE_REFILL_TRUST_CARD_BACK = (By.CLASS_NAME, 'YpcPaymentForm-BackButton')
    BALANCE_REFILL_TRUST_CARD_INPUT = (By.ID, 'regular-card-number-input')
    BALANCE_REFILL_TRUST_MMYY_INPUT = (By.ID, 'regular-card-month-input')
    BALANCE_REFILL_TRUST_EMAIL_INPUT = (By.CLASS_NAME, 'YpcEmailInput-Field')
    BALANCE_REFILL_TRUST_CVV_INPUT = (By.ID, 'regular-card-cvv-input')
    BALANCE_REFILL_TRUST_CONTAINER_CVV = (By.CLASS_NAME, 'field-container__cvv')
    BALANCE_REFILL_TRUST_PAY_BUTTON = (By.CLASS_NAME, 'YpcPaymentButton')
    BALANCE_REFILL_TRUST_OK_BUTTON = (By.XPATH, '//div[@data-label="payment-status--ok"]/button')
    BALANCE_REFILL_TRUST_OK_CONTAINER = (By.CLASS_NAME, 'YpcPaymentForm-PaymentButtonContainer')
    BALANCE_REFILL_TRUST_UNAUTH_SIGN = (By.CLASS_NAME, 'balance-refill__wrapper-right_is-unauth')
    BALANCE_REFILL_TRUST_UNAUTH_SIGN_MOBILE = (By.CLASS_NAME, 'balance-refill__wrapper-right')
    BALANCE_REFILL_EMAIL_BUTTON_NEXT = (By.CLASS_NAME, 'balance-refill-email__button')
    BALANCE_REFILL_EMAIL_BUTTON_NEXT_XSOLLA_MOBILE = (By.CLASS_NAME, 'balance-refill__next-step')
    BALANCE_REFILL_MODAL_EMAIL_EDIT = (By.XPATH, '//*[contains(@data-testid, "BalanceRefill-EditEmail-Button")]')
    BALANCE_REFILL_ONBOARDING_TOOLTIP = (By.CLASS_NAME, 'onboarding-tooltip')
    BUY_BUTTON_1212 = (By.CLASS_NAME, 'buy3x3antiblock')
    BALANCE_PLAY_PURCHASE_HEADER = (By.CLASS_NAME, 'play-purchase-dialog__header')
    LEGAL_DOCUMENTS_HEADER = (By.XPATH, '//h1')
    DISTRIBUTION_FRAME = (By.CSS_SELECTOR, 'iframe[width="100%"][height="100%"]')
    BALANCE_REFILL_ARROW = (By.CLASS_NAME, 'Icon_type_arrow-input')
    LD_JSON = (By.XPATH, '//script[@type="application/ld+json"]')  # Общий локатор микроразметки на всех страницах


class PlayhopExternalElementsLocators(ExternalElementsLocators):
    """A class for external elements locators (popups, etc)"""

    SHORTCUT_ANDROID_POPUP = (By.CLASS_NAME, 'shortcut-popup-android')
    ANIMATED_LOGO = (By.XPATH, '//*[contains(@class, "shortcut-icon__")]')

    BALANCE_REFILL_TRUST_CARD_INPUT = (By.ID, 'card_number-input')
    BALANCE_REFILL_TRUST_MMYY_INPUT = (By.ID, 'card_month-input')
    BALANCE_REFILL_TRUST_CVV_INPUT = (By.ID, 'card_cvv-input')

    LOGIN_POPUP_LINK = (By.CLASS_NAME, 'play-purchase-auth-dialog__button_enter')


class BreadcrumbsElementLocators:
    PAGE_DESCRIPTION_BREADCRUMBS = (By.CSS_SELECTOR, '[data-testid="Breadcrumbs"]')
    GAME_PAGE_DESCRIPTION_BREADCRUMBS = (By.CSS_SELECTOR, '.game-features__items [data-testid="Breadcrumbs"]')
    PAGE_DESCRIPTION_BREADCRUMBS_ROOT = (
        By.XPATH,
        '//*[contains(@class, "Breadcrumbs-critical-catalog-module__link")]',
    )
    GAME_PAGE_PAGE_DESCRIPTION_BREADCRUMBS_ROOT = (
        By.XPATH,
        '//div[contains(@class, "game-features__items")]//a[contains(@class, "Breadcrumbs-critical-catalog")]',
    )
    SEO_SCRIPT_ELEMENT = (By.XPATH, '//script[@type="application/ld+json" and @data-rh="true"]')


class FailedInappWindowLocators:
    FAILED_INAPP_WINDOW = (By.XPATH, '//div[@data-testid="PaymentFailedState"]')
    TRY_AGAIN_BUTTON = (By.XPATH, '//div[@data-testid="PaymentFailedState"]//button')
