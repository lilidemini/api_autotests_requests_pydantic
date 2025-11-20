from selenium.webdriver.common.by import By


class ProfilePageLocators:
    """
    Common locators for profile page
    """

    PROFILE_PAGE_MAIN_BLOCK = (By.XPATH, '//div[@class="page__page profile-page"]')

    GAME_CARD = (By.CSS_SELECTOR, '.profile-recent-game')
    MY_GAME_CARD_HREF = (By.CSS_SELECTOR, 'a[class*=game-card__game-url_contains]')
    NEEDED_GAME_CARD = (By.XPATH, '//div[@data-testid="GameCard-{}"]')
    NEEDED_GAME_CARD_PARENT = (By.XPATH, '//div[@data-testid="GameCard-{}"]/..')
    CLOSE_BUTTON_ON_NEEDED_GAME_CARD = (By.XPATH, '//div[@data-testid="GameCard-{}"]/../span')
    GAME_CARD_INFO = (By.CSS_SELECTOR, '.profile-recent-games_filled .game-card__game-info')
    GAME_URL = (By.CLASS_NAME, 'game-card__game-url')

    PROFILE_RECENT_GAMES_WIDGET_TITLE = (By.CSS_SELECTOR, '.profile-widget_type_recent-games .profile-widget__title')
    PROFILE_RECENT_GAME_TITLE = (By.CSS_SELECTOR, '.profile-widget_type_recent-games .game-card__title')
    PROFILE_RECENT_GAME_HREF = (By.CLASS_NAME, 'profile-recent-game [href]')
    PROFILE_RECENT_GAMES_LIST = (By.CLASS_NAME, 'profile-recent-games__list')
    PROFILE_RECENT_GAMES_EMPTY_SECTION = (By.CSS_SELECTOR, '.profile-recent-games_empty')
    PROFILE_RECENT_GAMES_DELETE_BUTTON = (
        By.CSS_SELECTOR,
        '.profile-widget_type_recent-games .profile-recent-game__delete',
    )
    PROFILE_RECENT_GAMES_STATE_BUTTON = (
        By.CSS_SELECTOR,
        '.profile-widget_type_recent-games .profile-widget__header-additional',
    )

    PROFILE_WIDGET_ARROW_DOWN = (By.CSS_SELECTOR, '.profile-widget_type_recovery-code .profile-widget__arrow')

    GO_TO_GAMES_LINK = (By.CSS_SELECTOR, '.profile-recent-games_empty .games-link')
    MY_GAMES_EDIT_BTN = (By.CSS_SELECTOR, '.profile-widget_type_recent-games .games-link')

    SHORTCUT_BLOCK = (By.XPATH, '//div[@data-widget="shortcut"]')
    SHORTCUT_BLOCK_DESCRIPTION = (By.XPATH, '//div[@data-widget="shortcut"]/div[contains(@class, "widget__header")]')
    SHORTCUT_BLOCK_TITLE = (By.XPATH, '//div[@data-widget="shortcut"]/div[contains(@class, "widget__content")]')

    USER_CAMERA_ON_PICTURES = (By.CLASS_NAME, 'user-pic-profile__camera')
    USER_POPUP_PROFILE = (By.CLASS_NAME, 'profile-header__iframe')
    USER_DISPLAYED_NAME = (By.CLASS_NAME, 'profile-header__name')
    USER_DISPLAYED_EMAIL = (By.CLASS_NAME, 'profile-header__email')

    USER_LOGIN = (By.CLASS_NAME, 'profile-header__login')
    USER_LOGIN_LINK = (By.CSS_SELECTOR, '.profile-header__login .games-link')
    USER_LOGIN_BUTTON = (By.CSS_SELECTOR, '.user-account .login-button')

    USER_INFO = (By.CLASS_NAME, 'profile-header__container')
    USER_INFO_LINK = (By.CLASS_NAME, 'profile-header__change')

    USER_PICTURE_WITHOUT_LOGIN = (By.CLASS_NAME, 'user-pic-profile__image_default-avatar')
    USER_PICTURE = (By.CLASS_NAME, 'user-pic_type_profile')

    USER_SUBSCRIPTIONS_NOTIFICATIONS_WIDGET = (By.CSS_SELECTOR, '.profile-widget_type_subscriptions')

    USER_SUBSCRIPTIONS_NOTIFICATIONS_TITLE = (
        By.CSS_SELECTOR,
        '.profile-widget_type_subscriptions .profile-widget__title',
    )
    USER_SUBSCRIPTIONS_NOTIFICATIONS_SETTINGS = (
        By.CSS_SELECTOR,
        '.profile-widget_type_subscriptions .profile-widget__header',
    )
    USER_SUBSCRIPTIONS_NOTIFICATIONS_SETTINGS_OPENED = (
        By.CSS_SELECTOR,
        '.profile-widget_type_subscriptions .profile-widget__arrow_up',
    )
    USER_SUBSCRIPTIONS_TUMBLERS = (By.CLASS_NAME, 'subscriptions')
    USER_SUBSCRIPTIONS_TUMBLER = (By.CSS_SELECTOR, '.subscriptions .subscription button')
    USER_SUBSCRIPTIONS_ON_TUMBLERS = (By.XPATH, '//button[contains(@class, "tumbler-module__checked")]')
    USER_SUBSCRIPTIONS_TUMBLERS_BLOCK = (
        By.XPATH,
        '//div[contains(@class, "profile-widget")]/div[@class="subscriptions"]',
    )

    LEGAL_INFO_WIDGET = (By.CSS_SELECTOR, '.profile-widget_type_legal-preferences')
    LEGAL_INFO_ON_TUMBLERS = (
        By.XPATH,
        '//div[@data-widget="legal-preferences"]//button[contains(@class, "tumbler-module__checked")]',
    )
    LEGAL_INFO_TITLE = (By.CSS_SELECTOR, '.profile-widget_type_legal-preferences .profile-widget__title')
    LEGAL_INFO_PERSONAL_DATA = (By.XPATH, '//div[@data-testid="permission-item-profile-data-container"]')
    LEGAL_INFO_PURCHASES = (By.XPATH, '//div[@data-testid="permission-item-payments-data-container"]')
    LEGAL_INFO_LINK = (By.CSS_SELECTOR, '*[data-testid=LegalLink]')
    LICENSE_AGREEMENT_LINK = (By.CSS_SELECTOR, '*[data-testid=LegalLink-LicenseLink]')

    MESSAGE_BOX = (By.CLASS_NAME, 'message-box_visible')
    MESSAGE_BOX_CONTENT = (By.CLASS_NAME, 'message-box__content')

    RECOVERY_CODE = (By.CLASS_NAME, 'profile-widget_type_recovery-code')
    RECOVERY_CODE_TITLE = (By.CSS_SELECTOR, '.profile-widget_type_recovery-code .profile-widget__title')
    RECOVERY_CODE_CODE = (By.CLASS_NAME, 'recovery-code__code')
    RECOVERY_CODE_FORM = (By.CLASS_NAME, 'recovery-code__form')
    RECOVERY_CODE_INPUT = (By.CSS_SELECTOR, '*[data-testid="RecoveryCode-Input"]')
    RECOVERY_CODE_INPUT_BUTTON = (By.CLASS_NAME, 'recovery-code__button')
    RECOVERY_CODE_HINT = (By.CLASS_NAME, 'recovery-code__hint')
    RECOVERY_CODE_HINT_LINK_LOGIN = (By.CSS_SELECTOR, '.recovery-code__hint .games-link')

    ADV_DISABLE = (By.CLASS_NAME, 'profile-widget_type_ads-disabler')
    ADV_DISABLE_BLOCK_MOBILE = (By.XPATH, '//div[@data-widget="ads-disabler"]')
    ADV_DISABLE_BUTTON = (By.CLASS_NAME, 'ads-disabler__button')
    ADV_DISABLE_DESCRIPTION = (By.XPATH, '//p[contains(@class, "ads-disabler__description")]')
    ADV_DISABLE_BANNER = (By.CLASS_NAME, 'ads-disabler-banner')


class GamesProfilePageLocators(ProfilePageLocators):
    """
    A class for locators in Games-profile
    """

    PROFILE_EDIT_REQUISITES_CLOSE = (By.CLASS_NAME, 'close-button')

    ADV_DISABLE_BUY_BUTTON = (By.CLASS_NAME, 'purchase-dialog__product-button')


class PlayhopProfilePageLocators(ProfilePageLocators):
    """
    A class for locators in Playhop-profile
    """

    PROFILE_EDIT_REQUISITES_CLOSE = (By.XPATH, '//*[@id="react-root"]/div/div[2]/div/div[3]/div/div/div[1]/div/div/div')

    PROFILE_WIDGET_EU_USER_COUNTER_BLOCK = (By.CLASS_NAME, 'profile-widget_type_europe-monthly-counter')
    PROFILE_WIDGET_EU_USER_COUNTER_TEXT = (
        By.CLASS_NAME,
        'profile-widget_type_europe-monthly-counter .profile-widget__title',
    )
    PROFILE_WIDGET_EU_USER_COUNTER = (By.CLASS_NAME, 'profile__counter')

    USER_XSOLLA_PROFILE = (By.XPATH, '//*[@id="react-root"]/div/div[2]/div')
