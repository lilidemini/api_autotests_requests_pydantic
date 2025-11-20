from selenium.webdriver.common.by import By


class PassportMenuLocators:
    """Плашка с небольшим меню по клику на аватарку пользователя в каталоге"""

    USER_CONTROL = (By.XPATH, '//div[@class="user-account"]')
    USER_ACCOUNT_CONTENT = (By.CLASS_NAME, 'user-account__content')
    USER_CONTROL_NAME = (By.CLASS_NAME, 'user-account__name')
    USER_PASSPORT_MENU = (By.CLASS_NAME, 'user-popup__content')
    USER_PASSPORT_MENU_BALANCE = (By.CLASS_NAME, 'balance-badge__balance')
    USER_PASSPORT_MENU_BALANCE_TITLE = (By.CLASS_NAME, 'balance-badge__balance-title')
    USER_PASSPORT_MENU_BALANCE_CURRENCY = (By.CLASS_NAME, 'balance-badge__portal-currency')
    USER_PASSPORT_MENU_BALANCE_CURRENCY_REFILL = (By.CLASS_NAME, 'balance-badge__refill-amount-text')
    USER_PASSPORT_MENU_USER = (By.CLASS_NAME, 'user-popup__user-block')
    USER_PASSPORT_MENU_USER_PIC = (By.CSS_SELECTOR, '.user-popup__user .user-account-pic')
    USER_PASSPORT_MENU_USER_NAME = (By.CLASS_NAME, 'user-popup__user-name')
    USER_PASSPORT_MENU_ID_LINK = (By.CLASS_NAME, 'user-popup__link_yandex-id')
    USER_PASSPORT_MENU_PLUS_LINK = (By.CLASS_NAME, 'user-popup__link_plus')
    USER_PASSPORT_MENU_EXIT_LINK = (By.CLASS_NAME, 'user-popup__link_logout')
    USER_PASSPORT_MENU_LOGIN_BTN = (By.XPATH, '//a[@class="user-popup__link" and contains(@href, "passport")]')
    USER_PASSPORT_MENU_ADD_ACCOUNT_LINK = (By.CLASS_NAME, 'user-popup__link_account')
    USER_PASSPORT_MENU_PROFILE_LINK = (By.CLASS_NAME, 'user-popup__link_profile')
    USER_PASSPORT_MENU_DISABLE_ADS = (By.CLASS_NAME, 'user-popup__disable-ad-block')
    USER_PASSPORT_MENU_MORE = (By.CLASS_NAME, 'user-popup__more')
    USER_PASSPORT_MENU_HELP = (By.CLASS_NAME, 'user-popup__link_info')
    USER_PASSPORT_MENU_CLOSE = (By.CLASS_NAME, 'close-button_type_popup-inner')


class PassportPagesLocators:
    """A class for all locators on Passport pages"""

    PASSPORT_LOGIN_INPUT = (By.ID, 'passp-field-login')
    PASSPORT_LOGIN_INPUT_DISTR = (By.CSS_SELECTOR, 'input[type="text"]')
    PASSPORT_LOGIN_BUTTON = (By.ID, 'passp:sign-in')
    PASSPORT_PASSWORD_INPUT = (By.ID, 'passp-field-passwd')
    PASSPORT_PASSWORD_BUTTON = (By.ID, 'passp:sign-in')
    PASSPORT_AUTH_DIALOGUE = (By.CLASS_NAME, 'passp-auth-content')
    PASSPORT_BUTTON = (By.CLASS_NAME, 'passp-button')
    PASSPORT_BUTTON_SKIP_PHONE = (By.XPATH, '//div[@data-t="phone_skip"]')
    PASSPORT_PHONE_REQUEST_TEXT = (By.CLASS_NAME, 'passp-phone-request-page')
    PASSPORT_AVATAR_REQUEST_TEXT = (By.CLASS_NAME, 'passp-auth-screen passp-avatar-request-page')
    PASSPORT_ADD_AVATAR_CONTROL = (By.CLASS_NAME, 'add-avatar-bg')
    PASSPORT_NOT_NOW_BUTTON = (By.CLASS_NAME, 'Button2_view_pseudo')
    PASSPORT_AVATAR_SKIP_BUTTON = (By.CLASS_NAME, 'registration__avatar-btn')
    PASSPORT_ACCOUNT_LIST = (By.CLASS_NAME, 'AuthAccountList-items')
    PASSPORT_ACCOUNT_LIST_DOTS = (By.CLASS_NAME, 'PasspIcon_dots')
    PASSPORT_ACCOUNT_EXIT = (
        By.CSS_SELECTOR,
        'body > div.Popup2.Popup2_visible.Popup2_direction_bottom-center.Popup2_target_anchor.Popup2_view_default > div > button:nth-child(1)',
    )
    PASSPORT_ACCOUNT_TOGGLES = (By.CLASS_NAME, 'AuthLoginInputToggle-wrapper')
    PASSPORT_ACCOUNT_TOGGLES_BUTTON = (By.CLASS_NAME, 'AuthLoginInputToggle-type')  # Button2-Text
    PASSPORT_ACCOUNT_ITEM = (By.CLASS_NAME, 'AuthAccountListItem_default')
    PASSPORT_OLD_LOGIN = (By.ID, 'login')
    PASSPORT_OLD_PASSWORD = (By.ID, 'passwd')
    PASSWORD_OLD_SUBMIT = (By.ID, 'js-submit-button domik-submit-button')
    PASSPORT_BACK_BUTTON = (By.CLASS_NAME, 'PreviousStepButton')
    PASSPORT_POPUP_QUICK_LOGIN_SKIP = (By.CSS_SELECTOR, '.AppLoginDrawer .AppLoginDrawer-button:nth-last-child(1)')
    PASSPORT_FINGERPRINT = (By.CSS_SELECTOR, '*[data-t="button:pseudo"]')

    PASSPORT_PHONE_AUTH_INPUT = (By.ID, 'passp-field-phone')
    PASSPORT_MORE_AUTH_OPTIONS_BTN = (By.ID, 'passp:exp-register')
    PASSPORT_LOGIN_AUTH_OPTION_ITEM = (
        By.XPATH,
        '//*[contains(@class, "RegistrationButtonPopup-itemButton") and contains(text(), "Войти")]',
    )


class StaffPassportLocators:
    STAFF_LOGIN_BUTTON = (By.CLASS_NAME, 'Button2_view_oauth-authorize')  # for crowdtest auth
    STAFF_WEBAUTH_BUTTON = (By.XPATH, '//*[contains(@class, "-verifiedScreen")]//*[@data-t="button:action"]')
    STAFF_UNVERIFIED_BUTTON = (By.XPATH, '//*[contains(@class, "unverifiedScreen")]//*[@data-t="button:action"]')
    LOGIN_FIELD = (By.XPATH, '//input[contains(@name, "login")]')
    PASSWORD_FIELD = (By.XPATH, '//input[contains(@name, "passwd")]')
    SUBMIT_BUTTON = (By.XPATH, '//button[contains(@type, "submit")]')


class PlayhopPassportMenuLocators(PassportMenuLocators):
    USER_PASSPORT_MENU_ID_LINK = (By.CLASS_NAME, 'user-popup__link_xsolla-id')
    USER_PASSPORT_MENU_EXIT_LINK = (By.XPATH, '//div[@class="user-popup__content"]/div[4]/div/div[2]')
    USER_PASSPORT_MENU_LOGIN_BTN_XSOLLA = (
        By.XPATH,
        '//a[@class="user-popup__link" and contains(@href, "auth/xsolla")]',
    )
