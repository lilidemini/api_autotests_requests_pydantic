from selenium.webdriver.common.by import By


class GamePageLocators:
    """A class for all locators on game page"""

    AUTHORIZATION_BUTTON_GENERAL = (By.CSS_SELECTOR, '*[data-testid="GameOpenPermissions-Button"]')
    AUTHORIZATION_BUTTON_GENERAL_ = (By.CSS_SELECTOR, '*[data-testid="PlayGuardAuthorize-Button"]')
    AUTHORIZATION_BUTTON = (By.CLASS_NAME, 'button2_type_submit')
    DISCLAIMER_TEXT_MOBILE = (By.CLASS_NAME, 'game-open-permissions__disclaimer')
    ADD_RECENT_BUTTON = (By.CSS_SELECTOR, '*[data-testid="AddToRecent-Button"]')
    ADD_RECENT_BUTTON_DISABLED = (
        By.XPATH,
        '//button[contains(@data-testid, "AddToRecent-Button") and contains(@class, "disabled")]',
    )
    LOGO = (By.CLASS_NAME, 'play-game-header-menu__logo-button')
    MERGE_DIALOG = (By.CLASS_NAME, 'merge-conflicts__dialog')
    MERGE_DIALOG_OPTION_BUTTON = (By.CLASS_NAME, 'merge-conflicts-option__button')
    MERGE_DIALOG_OPTION_BUTTON_UNITED = (By.CLASS_NAME, 'merge-conflicts-dialog-option__right')
    GAME_MENU = (By.CLASS_NAME, 'play-game-header-menu')
    GUARD_DIALOGUE = (By.CLASS_NAME, 'play-guard-dialog__content')
    GUARD_GAME_ICON = (By.CLASS_NAME, 'play-guard-dialog__description-icon')
    GUARD_GAME_ICON_MOBILE = (By.CSS_SELECTOR, 'img[class*=game-page__image]')
    MOBILE_GUARD_DIALOGUE = (By.CSS_SELECTOR, '.app-drawer_mode_guard')
    GUARD_LOGO_LINK = (By.CSS_SELECTOR, '.play-guard-dialog__header-logo > a')
    HEADER_LOGO_LINK = (By.CSS_SELECTOR, '.play-game-header__logo > a')
    GAME_LOADER = (By.CLASS_NAME, 'game-loader')
    DISCLAIMER_TEXT = (By.CLASS_NAME, 'play-guard-dialog__disclaimer')
    GAME_SCORE_ROW = (By.XPATH, '//span[contains(@class, "quality-score")]')  # temp для определения нового рейтинга
    HEADER = (By.CSS_SELECTOR, '.play-game-header')
    HEADER_SERVICE_LOGO = (By.CLASS_NAME, 'play-game-header__logo')
    HEADER_GAME_TITLE = (By.CLASS_NAME, 'play-game-header__title')
    HEADER_SCORE = (By.XPATH, '//div[contains(@class, "play-game-header")]//*[contains(@class, "quality-score")]')
    HEADER_PLAYERS = (By.CLASS_NAME, 'play-game-header__players')
    HEADER_BALANCE = (By.CLASS_NAME, 'balance_type_game')
    HEADER_MENU = (By.XPATH, '//div[contains(@class, "header__menu-icon")]')
    HEADER_FULLSCREEN = (By.CLASS_NAME, 'play-game-header__fullscreen')
    HEADER_DISABLE_ADV_BUTTON = (By.CSS_SELECTOR, '*[data-testid="DisableAd-Button"]')
    PLAY_BUTTON = (By.CLASS_NAME, 'play-guard-dialog__apply-button')

    MENU_POP_UP_OVERLAY_MOBILE = (By.CLASS_NAME, 'Drawer-Overlay')
    SERVICE_LOGO = (By.CLASS_NAME, 'play-guard-dialog__header-logo')
    SERVICE_LOGO_GAMES_SINGLE = (
        By.XPATH,
        '//img[contains(@class, "play-game-logo__service") and contains(@src, "yandex_life")]',
    )
    SERVICE_LOGO_GAMES_MOBILE_SINGLE = (
        By.XPATH,
        '//img[contains(@class, "logotype") and contains(@src, "yandex_life")]',
    )
    AUTHORIZATION_PERMISSION_GROUP = (By.CLASS_NAME, 'game-open-permissions__authorize')
    AUTHORIZATION_CONTROL = (By.CLASS_NAME, 'play-guard-dialog__authorize')
    AUTHORIZATION_DESCRIPTION = (By.CLASS_NAME, 'play-guard-dialog__authorize-description')
    CANCEL_BUTTON = (By.CLASS_NAME, 'play-guard-dialog__header-cancel-link')
    GAME_TITLE = (By.CLASS_NAME, 'play-guard-dialog__description-title')
    AGE_TAG_GUARD = (By.CSS_SELECTOR, '*[data-testid=PlayGuard-AgeTag]')
    AGE_TAG_INFO = (By.CSS_SELECTOR, '*[data-testid=GamePage-AgeTag]')
    AGE_TAG_MOBILE = (By.CSS_SELECTOR, '*[data-testid=GameDescriptionMobile-AgeTag]')
    PUBLISHER = (By.CLASS_NAME, 'play-guard-dialog__description-publisher')
    PLAYERS_COUNTER = (By.CLASS_NAME, 'play-guard-dialog__description-playersCount')
    LEGAL_TEXT = (By.CLASS_NAME, 'play-guard-dialog__legal')
    PLAYERS_RATING = (By.XPATH, '//div[contains(@class, "game-rating-description")]')
    NEW_RATING_MOBILE = (By.XPATH, '//div[contains(@class, "game-page__description-rating")]')
    SERVICE_LOGO_MOBILE = (By.CLASS_NAME, 'game-info__logo')
    CANCEL_BUTTON_MOBILE = (By.CLASS_NAME, 'game-info__back')
    GAME_TITLE_MOBILE = (By.CSS_SELECTOR, '.game-page__title')
    AGE_RATING_MOBILE = (By.CLASS_NAME, 'game-page__age-rating')
    PUBLISHER_MOBILE = (By.CLASS_NAME, 'game-page__developer-link')
    GUARD_GAME_SCORE = (By.CLASS_NAME, 'play-guard-dialog__description-players')
    GUARD_GAME_SCORE_VALUE = (
        By.XPATH,
        '//div[contains(@class, "play-guard-dialog__description-players")]/span/span',
    )

    GUARD_RATING_COLOR = (By.XPATH, '//span[contains(@class, "game-quality-score__value")]')
    GUARD_RATING_SERVICE_NAME = (By.XPATH, '//span[@class="game-quality-score__text"]')

    GUARD_GAME_SCORE_MOBILE = (By.CLASS_NAME, 'game-page__game-quality-score')
    GUARD_GAME_SCORE_VALUE_MOBILE = (By.CSS_SELECTOR, '.game-page__ratings .game-quality-score__value')
    GUARD_GAME_SCORE_TEXT_MOBILE = (By.CSS_SELECTOR, '.game-page__ratings .game-quality-score__text')
    INFO_GAME_RATING_TEXT_MOBILE = (By.CSS_SELECTOR, '.game-page__ratings .game-rating-description__text')
    GAME_RATING_VALUE = (By.CSS_SELECTOR, '.game-rating-description__rating')
    GAME_SCORE_VALUE = (By.CLASS_NAME, 'game-quality-score__value')
    PLAYERS_COUNTER_MOBILE = (By.CLASS_NAME, 'game-number__number')
    PLAY_BUTTON_MOBILE = (By.CSS_SELECTOR, '*[data-guard-accept="play_button"]')
    LEGAL_TEXT_MOBILE = (By.CLASS_NAME, 'game-open-permissions__text')
    LEGAL_LINK = (By.CSS_SELECTOR, '.play-guard-dialog__legal .games-link')

    GAME_MENU_REACT = (By.CSS_SELECTOR, '*[data-testid=PlayGameHeaderMenu-Popup]')
    MOBILE_GAME_MENU_POPUP = (By.XPATH, '//div[contains(@class, "play-game-header-menu__popup")]')
    MENU_SINGLE_LOGO = (By.CSS_SELECTOR, 'img.play-game-logo__service_type_menu')
    MENU_SINGLE_LOGO_HEADER = (By.CSS_SELECTOR, 'img.play-game-logo__service_type_header')
    MENU_OPEN_CATALOGUE = (By.CLASS_NAME, 'play-game-header-menu__catalog-button')
    MENU_MOBILE_ALREADY_OPENED = (By.XPATH, '//div[contains(@style, "opacity: 1")]')
    MENU_GAME_DESCRIPTION = (By.CLASS_NAME, 'play-game-header-menu__description-wrapper')
    MENU_GAME_ICON = (By.CLASS_NAME, 'play-game-header-menu__game-icon')
    MENU_GAME_SCORE_VALUE = (
        By.CSS_SELECTOR,
        '.play-game-header-menu__description-wrapper .game-quality-score__value',
    )
    MENU_GAME_SCORE_TEXT = (By.CSS_SELECTOR, '.play-game-header-menu__description-wrapper .game-quality-score__text')
    MENU_GAME_RATING_VALUE = (
        By.CSS_SELECTOR,
        '.play-game-header-menu__description-wrapper .game-rating-description__rating',
    )
    MENU_GAME_RATING_TEXT = (
        By.CSS_SELECTOR,
        '.play-game-header-menu__description-wrapper .game-rating-description__text',
    )
    MENU_GAME_TITLE = (By.CLASS_NAME, 'play-game-header-menu__game-title')
    MENU_GAME_DATA = (By.CLASS_NAME, 'play-game-header-menu__game-info')
    MENU_NEW_USERS_GAME_RATING = (By.CLASS_NAME, 'game-rating-description')
    MENU_NEW_GAME_HIGH_SCORE = (By.CSS_SELECTOR, '.play-game-header-menu__game-info .game-quality-score__value_high')
    MENU_NEW_GAME_STANDARD_SCORE = (By.CSS_SELECTOR, '.play-game-header-menu__game-info .game-quality-score__value')
    MENU_NEW_GAME_DATA = (By.XPATH, '//span[contains(@class, "play-game-header-menu__game-info")]/span')
    MENU_ROW = (By.CLASS_NAME, 'play-game-header-menu__row')
    MENU_ROW_TEXT = (By.CLASS_NAME, 'play-game-header-menu__row-text')
    MENU_RATE_GAME = (By.CLASS_NAME, 'play-game-header-menu__rating-button')
    MENU_BALANCE_BTN = (By.CLASS_NAME, 'play-game-header-menu__balance-button')
    MENU_SHARE_GAME = (By.CLASS_NAME, 'play-game-header-menu__share-button')
    MENU_ADD_SHORTCUT = (By.CLASS_NAME, 'play-game-header-menu__shortcut-button')
    MENU_CLAIM = (By.CLASS_NAME, 'play-game-header-menu__claim-button')
    MENU_SHARE_ITEMS = (By.CLASS_NAME, 'ya-share2__item')
    MENU_CHALLENGE_FRIENDS = (By.CLASS_NAME, 'play-game-header-menu__leaderboard-button')
    MENU_DISABLE_AD = (By.CLASS_NAME, 'play-game-header-menu__disable-ads-button')
    MENU_LEADERBOARD = (By.CLASS_NAME, 'play-game-header-menu__leaderboard-button')
    MENU_HOW_TO_PLAY = (By.CLASS_NAME, 'play-game-header-menu__instruction-button')
    MENU_POP_UP_OVERLAY = (By.CLASS_NAME, 'lego-popup-hide-fixer')

    APP_POPUP = (By.CLASS_NAME, 'app-popup')
    HIDDEN_APP_POPUP = (By.CLASS_NAME, 'app-popup_hidden')
    SPLASHSCREEN_GAME_ICON = (By.CLASS_NAME, 'preloading-content__game-icon')
    SPLASHSCREEN_GAME_LOADING_TEXT = (By.CLASS_NAME, 'preloading-content__text')
    SPLASHSCREEN_PLAY_BUTTON = (By.CSS_SELECTOR, '.play-button')
    SPLASHSCREEN_PLAY_BUTTON_LOADING = (By.CLASS_NAME, 'play-button_loading')
    SPLASHSCREEN_ADV_PLACEHOLDER = (By.CSS_SELECTOR, '.fake-splash-adv__block')

    MIDDLE_LAYER_DIALOGUE = (By.CSS_SELECTOR, '.MiddleLayerInGame')
    MIDDLE_LAYER_PLAY_BUTTON = (By.CSS_SELECTOR, '*[class*=playAndLegal] button')
    MIDDLE_LAYER_AUTH_BUTTON = (By.CSS_SELECTOR, 'button[data-guard-auth="true"]')
    MIDDLE_LAYER_PUBLISHER = (By.CSS_SELECTOR, '.MiddleLayerInGame *[class*=developer]')
    MIDDLE_LAYER_INFO_BTN = (By.CSS_SELECTOR, '.MiddleLayerInGame *[class*=titleAndAbout] button')
    MIDDLE_LAYER_AGE_RATING = (By.CSS_SELECTOR, '.MiddleLayerInGame *[class*=ratings] *[class*=ageTag]')
    MIDDLE_LAYER_RATINGS_CONTAINER = (By.CSS_SELECTOR, '.MiddleLayerInGame *[class*=ratings]')
    MIDDLE_LAYER_GALLERY_PREVIEW = (By.CSS_SELECTOR, '*[class*=Gallery-module__gallery]')
    MIDDLE_LAYER_GALLERY_ITEM = (By.CSS_SELECTOR, '*[class*=GalleryThumbnail-critical-module__block]')
    MIDDLE_LAYER_GALLERY_CATEGORY_BUTTON = (By.CLASS_NAME, 'category_with-link')
    MIDDLE_LAYER_HEADER_ACTIONS = (By.CLASS_NAME, 'play-game-header__actions')
    MIDDLE_LAYER_HEADER = (By.CLASS_NAME, 'play-game-header_middle-layer-enabled')
    MIDDLE_LAYER_BACK_BUTTON = (By.CSS_SELECTOR, 'button[data-testid="middle-layer-back"]')
    MIDDLE_LAYER_SIMILAR_GAMES_BLOCK = (By.CSS_SELECTOR, '*[class*=MiddleLayerSimilarGames] *[class*=Container]')
    MIDDLE_LAYER_SIMILAR_GAMES_HEADER = (By.CSS_SELECTOR, 'h3[class*=MiddleLayerSimilarGames]')
    MIDDLE_LAYER_GAME_TITLE = (By.CSS_SELECTOR, '*[data-testid="MiddleLayerTitle"]')
    MIDDLE_LAYER_SHORT_DESC = (By.CSS_SELECTOR, '*[class*=shortDescription]')
    MIDDLE_LAYER_FOOTER_COPYRIGHT = (By.CLASS_NAME, 'footer-links__copyright')
    MIDDLE_LAYER_FOOTER_LINKS_ITEM = (By.CSS_SELECTOR, '.footer-links__list li')
    MIDDLE_LAYER_DEVELOPER_NAME = (By.CSS_SELECTOR, '*[class*=DeveloperLink]')


class GamePagePurchaseModalLocators:
    GAME_PAGE_PURCHASE_MODAL_DIALOG = (By.CLASS_NAME, 'play-purchase-dialog__content')
    GAME_PAGE_PURCHASE_MODAL_TITLE = (By.CLASS_NAME, 'play-purchase-dialog__currency-balance-up')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK = (By.CLASS_NAME, 'play-prepaid-block__currency-pack')
    GAME_PAGE_PURCHASE_MODAL_PAYMENT_FORM = (By.CLASS_NAME, 'YpcPaymentForm-Body')
    GAME_PAGE_PURCHASE_MODAL_PAYMENT_XSOLLA_FORM = (By.CLASS_NAME, 'wrapper__layout-fixed')
    PURCHASE_POPUP_CLOSE_BUTTON = (By.CLASS_NAME, 'play-purchase-dialog__close')
    PURCHASE_POPUP_ANOTHER_COUNT_INPUT = (By.CLASS_NAME, 'Textinput_view_default')
    PURCHASE_POPUP_CURRENCY_PACK = (By.CLASS_NAME, 'play-prepaid-block__currency-pack')
    PURCHASE_POPUP_CURRENT_BALANCE_VALUE = (By.CLASS_NAME, 'portal-currency__value')
    PURCHASE_POPUP_BALANCE_SPINNER = (By.CLASS_NAME, 'balance__spinner')
    PURCHASE_POPUP_SUPPORT_LINK = (By.CLASS_NAME, 'play-purchase-dialog__support-link')
    PURCHASE_POP_UP_COPYRIGHT = (By.CLASS_NAME, 'play-purchase-dialog__copyright')
    BALANCE_REFILL_GAME_PAGE_EMAIL_BLOCK = (By.CLASS_NAME, 'play-prepaid-block__email')
    BALANCE_REFILL_GAME_PAGE_EMAIL_INPUT = (By.CLASS_NAME, 'play-prepaid-block__email-input')
    BALANCE_REFILL_GAME_PAGE_EMAIL_EDIT = (By.CSS_SELECTOR, '*[data-testid="PlayPrepaidBlock-EmailEdit-Button"]')
    BALANCE_REFILL_GAME_PAGE_EMAIL_BUTTON = (By.CSS_SELECTOR, '*[data-testid="PlayPrepaidBlock-EmailSubmit-Button"]')
    BALANCE_REFILL_GAME_PAGE_EMAIL_HEADER = (By.CLASS_NAME, 'play-prepaid-block__email-label')
    GAME_PAGE_PURCHASE_MODAL = (By.CLASS_NAME, 'play-purchase-dialog')
    GAME_PAGE_PURCHASE_MODAL_CLOSE_BUTTON = (By.CLASS_NAME, 'play-purchase-dialog__close')
    GAME_PAGE_PURCHASE_MODAL_CLOSE_BUTTON_MOBILE = (By.CLASS_NAME, 'play-purchase-dialog__drawer-close')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_DESCRIPTION = (By.CLASS_NAME, 'play-purchase-dialog__about-currency-text')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_CUSTOM_AMOUNT_BLOCK = (By.CLASS_NAME, 'play-prepaid-block__currency-amount')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_CURRENT_BALANCE = (
        By.CSS_SELECTOR,
        '.play-purchase-dialog__header .play-purchase-dialog__currency-balance',
    )
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_PAYMENT_FRAME = (By.CLASS_NAME, 'play-purchase-iframe')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_SPINNER = (
        By.XPATH,
        '//div[contains(@class, "frame-wrapper")]//div[contains(@class, "spin-critical-module")]',
    )
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_CUSTOM = (By.XPATH, '//*[contains(@data-pack-id,"0")]')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_CUSTOM_ARROW = (By.CLASS_NAME, 'play-prepaid-block__input-arrow')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_CUSTOM_ARROW_ACTIVE = (By.CLASS_NAME, 'Icon_type_arrow-input-active')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_INPUT = (By.CSS_SELECTOR, '*[data-testid="PlayPrepaidBlock-Input"]')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_RECEIVE = (By.CLASS_NAME, 'portal-currency__value')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_PROVIDE = (By.CLASS_NAME, 'play-prepaid-block__currency-pack-description')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_PACK_BADGE = (By.CLASS_NAME, 'play-prepaid-block__currency-pack-badge')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_TOOLTIP = (By.CSS_SELECTOR, '*[data-testid="OnboardingTooltip-Popup"]')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_ACTIVE_PACK = (By.CLASS_NAME, 'play-prepaid-block__currency-pack_selected_yes')
    GAME_PAGE_PURCHASE_MODAL_CURRENCY_XSOLLA_TOTAL = (By.CLASS_NAME, 'payment-summary-footer-total-amount-amount')
    BALANCE_REFILL = (By.CLASS_NAME, 'play-purchase-dialog__header')
    BALANCE_REFILL_CLOSE_BUTTON = (By.CLASS_NAME, 'close-button_type_popup')
    BALANCE_REFILL_CLOSE_BUTTON_MOBILE = (By.CLASS_NAME, 'close-button_type_popup-inner')
    BALANCE_REFILL_TITLE = (
        By.CSS_SELECTOR,
        '.play-purchase-dialog__header-balance .play-purchase-dialog__currency-balance-up',
    )
    BALANCE_REFILL_CURRENCY_TITLE = (
        By.CSS_SELECTOR,
        '.play-purchase-dialog__header-balance .play-purchase-dialog__currency-balance-up .portal-currency__value',
    )
    BALANCE_REFILL_PRICE_TITLE = (
        By.CSS_SELECTOR,
        '.play-purchase-dialog__header-balance .play-purchase-dialog__currency-balance-up-price',
    )
    BALANCE_REFILL_CURRENCY_VALUE = (
        By.CSS_SELECTOR,
        '.play-purchase-dialog__header-balance .play-purchase-dialog__currency-balance .portal-currency__value',
    )
    BALANCE_REFILL_DESCRIPTION = (By.CLASS_NAME, 'play-purchase-dialog__about-currency-text')
    BALANCE_REFILL_CUSTOM_INPUT_BLOCK = (By.CSS_SELECTOR, '.play-prepaid-block__currency-amount')
    BALANCE_REFILL_CUSTOM_INPUT_BLOCK_MOBILE = (By.CLASS_NAME, 'play-prepaid-block__email-input')
    BALANCE_REFILL_CUSTOM_INPUT = (By.XPATH, '//input[@max="100000"]')
    BALANCE_REFILL_AUTH_LINK = (By.CLASS_NAME, 'play-purchase-auth-dialog__button')
    BALANCE_REFILL_AUTH_ICON = (By.CLASS_NAME, 'play-purchase-auth-dialog__auth-icon')
    BALANCE_REFILL_AUTH_TEXT = (By.CLASS_NAME, 'play-purchase-auth-dialog__text')
    BALANCE_REFILL_EMAIL_HEADER = (By.CLASS_NAME, 'play-prepaid-block__email-header')
    BALANCE_REFILL_EMAIL_INPUT = (By.CLASS_NAME, 'play-prepaid-block__email-input')
    BALANCE_REFILL_CURRENT = (By.CSS_SELECTOR, '.play-purchase-dialog__header .play-purchase-dialog__currency-balance')
    BALANCE_REFILL_IFRAME = (
        By.XPATH,
        '//div[contains(@class,"play-purchase-iframe_state-ready")][not(contains(@class, "play-purchase-iframe_hidden"))]//iframe',
    )
    BALANCE_REFILL_XSOLLA = (By.XPATH, '//div[@class="container"]/div[@class="columns"]')
    BALANCE_REFILL_XSOLLA_DESCRIPTION = (By.XPATH, '//footer[@class="footer"]')
    BALANCE_REFILL_XSOLLA_WIDGET = (By.XPATH, '//a[contains(@href, "payment/credit-card")]')
    BALANCE_REFILL_XSOLLA_TOTAL = (By.XPATH, '//x-pay-button[@class="pay-button"]//span')
    BALANCE_REFILL_ACTIVE_PACK = (By.CLASS_NAME, 'play-prepaid-block__currency-pack_selected_yes')
    BALANCE_REFILL_PACK_PRICE_HEADER = (By.CLASS_NAME, 'play-purchase-dialog__currency-balance-up-price-wrapper')


class GamePageDisablingAdsLocators:
    GAME_DISABLING_ADS_DIALOG = (By.CLASS_NAME, 'play-purchase-dialog__content')
    GAME_DISABLING_ADS_DIALOG_ICON = (By.CLASS_NAME, 'play-purchase-dialog__header-image-wrapper')
    GAME_DISABLING_ADS_DIALOG_HEADER = (By.CLASS_NAME, 'play-purchase-dialog__details-title')
    GAME_DISABLING_ADS_DIALOG_PRICE = (
        By.CSS_SELECTOR,
        '.play-purchase-dialog__details-price-wrapper .portal-currency__value',
    )
    GAME_DISABLING_ADS_DIALOG_WRAPPER = (By.CLASS_NAME, 'play-purchase-dialog__details-price-wrapper')
    GAME_DISABLING_ADS_DIALOG_YAN_ICON = (By.CLASS_NAME, 'Icon_type_portal-currency')
    GAME_DISABLING_ADS_DIALOG_DESCRIPTION = (By.CLASS_NAME, 'play-purchase-dialog__details-description')
    GAME_DISABLING_ADS_DIALOG_CURRENCY_BALANCE = (By.CLASS_NAME, 'play-purchase-dialog__currency-balance')
    GAME_DISABLING_ADS_DIALOG_PACKS = (By.CLASS_NAME, 'play-prepaid-block__currency-packs-wrapper')
    GAME_DISABLING_ADS_DIALOG_ERROR_BLOCK = (By.CLASS_NAME, 'play-payments-error__text')
    GAME_DISABLING_ADS_DIALOG_AUTH_BUTTON = (By.CLASS_NAME, 'play-payments-error__button')
    GAME_DISABLING_ADS_DIALOG_AUTH_BLOCK = (By.CLASS_NAME, 'play-purchase-dialog__auth')
    GAME_DISABLING_ADS_DIALOG_AUTH_DESCRIPTION = (By.CSS_SELECTOR, '.play-purchase-auth-dialog')
    GAME_DISABLING_ADS_DIALOG_AUTH_ENTER_BUTTON = (By.CLASS_NAME, 'play-purchase-auth-dialog__button_enter')
    GAME_DISABLING_ADS_DIALOG_CLOSE_BUTTON = (By.CLASS_NAME, 'play-purchase-dialog__close')


class GamePageMobileDisablingAdsLocators:
    GAME_DISABLING_ADS_DIALOG_MOBILE = (By.CLASS_NAME, 'play-purchase-dialog__content')
    GAME_DISABLING_ADS_DIALOG_HIDE_MOBILE = (By.CSS_SELECTOR, 'div[class*=play-purchase-dialog__drawer-handle]')
    GAME_DISABLING_ADS_DIALOG_ICON_MOBILE = (By.CLASS_NAME, 'play-purchase-dialog__header-image-wrapper')
    GAME_DISABLING_ADS_DIALOG_HEADER_MOBILE = (By.CLASS_NAME, 'play-purchase-dialog__details-wrapper-column')
    GAME_DISABLING_ADS_DIALOG_PRICE_MOBILE = (
        By.CSS_SELECTOR,
        '.play-purchase-dialog__price-wrapper-row .portal-currency__value',
    )
    GAME_DISABLING_ADS_DIALOG_WRAPPER_MOBILE = (By.CLASS_NAME, 'play-purchase-dialog__price-wrapper-row')
    GAME_DISABLING_ADS_DIALOG_YAN_ICON_MOBILE = (By.CLASS_NAME, 'Icon_type_portal-currency')
    GAME_DISABLING_ADS_DIALOG_DESCRIPTION_MOBILE = (
        By.CLASS_NAME,
        'play-purchase-dialog__description_orientation-portrait',
    )
    GAME_DISABLING_ADS_DIALOG_CURRENCY_BALANCE_MOBILE = (By.CLASS_NAME, 'play-purchase-dialog__currency-balance')
    GAME_DISABLING_ADS_DIALOG_PACKS_MOBILE = (By.CLASS_NAME, 'play-prepaid-block__currency-packs-wrapper')
    GAME_DISABLING_ADS_DIALOG_ERROR_BLOCK_MOBILE = (By.CLASS_NAME, 'play-payments-error__text')
    GAME_DISABLING_ADS_DIALOG_AUTH_BUTTON_MOBILE = (By.CLASS_NAME, 'play-payments-error__button')
    GAME_DISABLING_ADS_DIALOG_AUTH_BLOCK_MOBILE = (By.CLASS_NAME, 'play-purchase-dialog__auth')
    GAME_DISABLING_ADS_DIALOG_AUTH_DESCRIPTION_MOBILE = (By.CSS_SELECTOR, '.play-purchase-auth-dialog')
    GAME_DISABLING_ADS_DIALOG_AUTH_ENTER_BUTTON_MOBILE = (By.CLASS_NAME, 'play-purchase-auth-dialog__button_enter')
    GAME_DISABLING_ADS_DIALOG_CLOSE_BUTTON_MOBILE = (By.CLASS_NAME, 'play-purchase-dialog__drawer-close')


class GamePageElements:
    GAME_PAGE_IMAGE = (By.CSS_SELECTOR, '.game-page__image')
    GAME_PLAY_BUTTON = (By.CSS_SELECTOR, '.game-page-modal .game-play-button')

    GAME_DESCRIPTION = (By.CSS_SELECTOR, '.game-description')
    GAME_DESCRIPTION_TITLE = (By.CLASS_NAME, 'game-description__title')
    GAME_DESCRIPTION_DESCRIPTION = (By.CLASS_NAME, 'game-description__description')
    GAME_INSTRUCTION = (By.CLASS_NAME, 'game-instruction')
    GAME_INSTRUCTION_TITLE = (By.CSS_SELECTOR, '*[data-testid="GameInstruction-Title"]')
    GAME_INSTRUCTION_DESCRIPTION = (By.CSS_SELECTOR, '*[data-testid="GameInstruction-Description"]')
    GAME_HORIZONTAL_CONTAINER_LIST = (By.CLASS_NAME, 'horizontal-container__list')
    GAME_SCREENSHOT = (By.CLASS_NAME, 'game-visual-instruction__wrap')
    GAME_SCREEN_BUTTON_LEFT = (By.CLASS_NAME, 'horizontal-container__control_game-page-left-arrow')
    GAME_SCREEN_BUTTON = (By.CLASS_NAME, 'horizontal-container__button')
    GAME_SCREEN_BUTTON_RIGHT = (By.CLASS_NAME, 'horizontal-container__control_game-page-right-arrow')
    GAME_CLOSE_BUTTON = (By.CLASS_NAME, 'close-button_type_game-page')
    GAME_FRAME = (By.ID, 'game-frame')
    APP_POPUP = (By.CLASS_NAME, 'app-popup')
    APP_DRAWER = (By.CLASS_NAME, 'app-drawer')
    APP_DRAWER_CLOSE_DESKTOP = (By.CSS_SELECTOR, '.app-popup__close > span')
    HIDDEN_APP_POPUP = (By.CLASS_NAME, 'app-popup_hidden')
    UNAVAILABLE_GAME_DESCRIPTION = (By.CLASS_NAME, 'unavailable-game-description__text')
    GAME_FEATURES = (By.CLASS_NAME, 'game-features')

    MODAL = (By.CLASS_NAME, 'game-page-modal')
    TITLE = (By.CLASS_NAME, 'game-page__title')
    AGE = (By.CLASS_NAME, 'game-page__age-rating')
    DEVELOPER = (By.CLASS_NAME, 'game-page__developer')
    DESCRIPTION = (By.CLASS_NAME, 'game-page__short-description')
    PLAY_BUTTON = (By.CLASS_NAME, 'game-page__play-button')
    CATEGORIES = (By.CLASS_NAME, 'game-page__categories')


class SimilarGamesLocators:
    """Similar games area's locators"""

    SIMILAR_GAMES_BLOCK = (By.CLASS_NAME, 'game-page__similar-in-game-page')
    SIMILAR_GAMES_AREA = (By.CLASS_NAME, 'play-similar-games')
    SIMILAR_GAMES_LOADER = (By.CLASS_NAME, 'play-similar-games-stubs_visible')
    SIMILAR_GAMES_ALL_GAMES_BUTTON = (By.CLASS_NAME, 'play-similar-games__all-games-tile')
    SIMILAR_GAMES_CLOSE_BUTTON = (By.CLASS_NAME, 'close-button_type_app-page')
    SIMILAR_GAMES_TILE = (By.CLASS_NAME, 'play-similar-games-tile')
    SIMILAR_GAMES_TITLE = (By.CLASS_NAME, 'play-similar-games-tile__title')
    SIMILAR_GAMES_IMG = (By.CSS_SELECTOR, '.play-similar-games-tile img')


class PlayhopGamePageLocators(GamePageLocators):
    """A class for all locators on game page"""

    HEADER_BALANCE = (By.CLASS_NAME, 'portal-currency__value')
    HEADER_FULLSCREEN_ENABLE_ENABLE = (By.CLASS_NAME, 'Icon_mod_fullscreen-enable')
    HEADER_MENU_INSTRUCTION_BUTTON = (By.CLASS_NAME, 'play-game-header-menu__instruction-button')
    MENU_MOBILE_HEADER = (By.CLASS_NAME, 'play-game-header-menu')

    GUARD_DIALOGUE_MORE_UNIFIED = (By.XPATH, '//div[@id="a"]')

    SERVICE_LOGO = (By.CLASS_NAME, 'play-guard-dialog__header-logo-link')
    SERVICE_LOGO_MOBILE = (By.CLASS_NAME, 'logo-link')
    SERVICE_LOGO_GAMES_IMAGE = (By.CLASS_NAME, 'playhop-logo__image')
    SERVICE_LOGO_GAMES_APPS_MOBILE = (By.CLASS_NAME, 'Icon_type_logo-application')

    CURTAIN_MOBILE = (By.CLASS_NAME, 'game-page__description-wrap')
    AGE_TAG_GUARD = (By.CLASS_NAME, 'play-guard-dialog__description-ageRating')
    PLAYERS_COUNTER = (By.CLASS_NAME, 'play-guard-dialog__description-playersCount-wrapper')

    GAME_SCORE_ROW = (By.CSS_SELECTOR, 'span.game-quality-score')  # для определения нового рейтинга
    GUARD_GAME_SCORE = (By.CLASS_NAME, 'play-guard-dialog__description-players')
    GAME_SCORE_VALUE_IN_GUARD = (
        By.XPATH,
        '//div[contains(@class, "play-guard-dialog__description-players")]/span/span',
    )
    GAME_SCORE_IN_GUARD_MOBILE = (By.XPATH, '//span[contains(@class, "game-page__game-quality-score")]')

    AUTHORIZATION_BUTTON_MAIN = (By.CLASS_NAME, 'auth')
    AUTHORIZATION_BUTTON_GENERAL = (By.CLASS_NAME, 'Button2')

    PLAY_BUTTON = (By.CLASS_NAME, 'play-guard-dialog__apply')

    DISCLAIMER_TEXT_MOBILE = (By.CLASS_NAME, 'play-guard-dialog__disclaimer')
    ADD_RECENT_BUTTON = (By.CLASS_NAME, 'game-recent-button__button')
    SPINNER_WRAPPER = (By.CLASS_NAME, 'spinner-wrapper')
    CANVAS = (By.CLASS_NAME, 'canvas')

    GAME_MENU = (By.CLASS_NAME, 'menu')
    GUARD_LOGO_LINK = (
        By.XPATH,
        '//div[contains(@class, "play-guard-dialog__content")]//div[contains(@class, "domain-logo")]',
    )
    MENU_YANDEX_LOGO = (
        By.XPATH,
        '//div[contains(@class, "play-game-header-menu")]//img[contains(@class, "domain-logo")]',
    )
    MENU_RATING = (By.CLASS_NAME, 'play-game-header-menu__game-rating')
    MENU_BALANCE_BTN = (By.CLASS_NAME, 'play-game-header-menu__balance-button')
    MENU_NEW_GAME_DATA = (By.XPATH, '//span[contains(@class, "play-game-header-menu")]/span')

    MERGE_DIALOG_TEXT = (By.CLASS_NAME, 'merge-conflicts__inner')
    MERGE_DIALOG_OPTIONS = (By.CLASS_NAME, 'merge-conflicts__options')
    MERGE_DIALOG_OPTION = (By.CLASS_NAME, 'merge-conflicts-option')
    MERGE_DIALOG_OPTION_TEXT = (By.CLASS_NAME, 'merge-conflicts-option__left')
    MERGE_MESSAGE = (By.XPATH, '//div[contains(text(), "Данные выбраны")]')

    PURCHASE_POPUP_GAMES = (By.CLASS_NAME, 'balance-refilled__dialog')
    PURCHASE_POPUP_GAMES_CLOSE_BUTTON = (By.CLASS_NAME, 'balance-refilled__close.close')


class HubTagPageLocators:
    """A class for all locators on hub tags page"""

    TITLE_TAG = (By.XPATH, '//title[contains(text(), "{}")]')
    DESCRIPTION_SEO = (By.XPATH, '//meta[contains(@content, "{}")]')


class GameCoffeeLocators:
    OPEN_PAYMENTS_BTN = (By.XPATH, '//button[@onclick="window.payments.drawCatalog()"]')
    PRODUCT = (By.XPATH, '//button[contains(., "{}")]')
    PURCHASE_RESULT = (By.XPATH, '//div[@class="purchase-progress"]')


class NewGameNavigationElements(GamePageLocators):
    CONTAINER_HEADER = (By.CSS_SELECTOR, '*[class*=GameBodyNewNavigation-critical-module__header]')
    CONTAINER_SIDEBAR = (By.CSS_SELECTOR, '*[class*=GameBodyNewNavigation-critical-module__sidebar]')
    CONTAINER_GAME_WINDOW = (By.CSS_SELECTOR, '*[class*=GameBodyNewNavigation-critical-module__stack]')
    CONTAINER_STICKY_BLOCK = (By.CSS_SELECTOR, '*[class*=GameBodyNewNavigation-critical-module__sticky]')
    CONTAINER_FOOTER = (By.CSS_SELECTOR, '*[class*=GameControlPanel-critical-module__control]')

    HEADER_GAME_TITLE = (By.CSS_SELECTOR, '*[data-testid="header-game-info-button"]')
    HEADER_LOGO_LINK = (By.CSS_SELECTOR, '*[data-testid=Header] .logo-link')

    HEADER_MENU_BTN = (By.CSS_SELECTOR, '*[class*=Icon_type_game-menu]')
    HEADER_FULLSCREEN_BTN = (By.CSS_SELECTOR, '*[class*=Icon_type_fullscreen]')

    SIDEBAR_CATEGORY_ITEM_BLOCK = (By.CSS_SELECTOR, '*[class*=categories-block__sidebar-category]')

    CONTROL_PANEL_POPUP = (By.CSS_SELECTOR, '*[data-testid="GameControlPanelInfoPopup"]')
    CONTROL_PANEL_POPUP_ICON = (By.CSS_SELECTOR, '*[class*="GameControlInfoPopup-module__infoPopupIcon"]')
    CONTROL_PANEL_POPUP_TEXT = (By.CSS_SELECTOR, '*[class*="GameControlInfoPopup-module__infoPopupText"]')
    CONTROL_PANEL_POPUP_CLOSE_BTN = (By.CLASS_NAME, 'close-button')

    ALL_GAMES_BTN = (By.CSS_SELECTOR, '*[data-testid="middle-layer-back"]')
