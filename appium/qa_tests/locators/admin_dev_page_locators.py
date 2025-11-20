from selenium.webdriver.common.by import By


class AdminNewDevPageLocators(object):
    DEV_ACCOUNT_CREATE_PAGE = (By.CLASS_NAME, 'page')
    DEV_ACCOUNT_CREATE_PAGE_LOGO = (By.XPATH, '//span[contains(@class, "Logo-module__link")]')
    DEV_ACCOUNT_CREATE_PAGE_CREATE_APP_BUTTON = (By.CLASS_NAME, 'apps-header__create-app')
    DEV_ACCOUNT_CREATE_PAGE_ICON_CHAT = (By.XPATH, '//button[contains(@class, "messenger-button")]')
    DEV_ACCOUNT_CREATE_PAGE_ICON_USER = (By.CLASS_NAME, 'UserID-Avatar-Image')
    DEV_ACCOUNT_CREATE_PAGE_PAGE_TITLE = (By.CLASS_NAME, 'g-text_variant_header-2')
    DEV_ACCOUNT_CREATE_PAGE_TEXT_INPUT_CONTROL = (By.CSS_SELECTOR, '[data-testid="title"]')
    DEV_ACCOUNT_CREATE_PAGE_TEXT = (By.XPATH, '//span[contains(@class, "createDeveloper-module__description")]')
    DEV_ACCOUNT_CREATE_PAGE_BUTTON_CREATE = (By.CSS_SELECTOR, '.form__controls-wrapper .g-button')
    DEV_ACCOUNT_CREATE_PAGE_PAGE_COPYRIGHT_FOOTER = (By.CSS_SELECTOR, '.copyright')
    DEV_ACCOUNT_CREATE_PAGE_TIP = (By.CLASS_NAME, 'create-developer-page__tip')
    CSRF_TOKEN_META = (By.XPATH, '//meta[@name = "csrf-token"]')


class AdminDevPageLocators(object):
    DEV_ACCOUNT_PAGE = (By.CLASS_NAME, 'page_full-height')
    DEV_ACCOUNT_PAGE_LOGO = (By.XPATH, '//span[contains(@class, "Logo-module__link")]')
    DROPDOWN_MENU_SWITCHER = (By.CLASS_NAME, 'g-dropdown-menu__switcher-wrapper')
    DROPDOWN_MENU = (By.CLASS_NAME, 'g-dropdown-menu__popup-content')
    DEV_ACCOUNT_PAGE_APP_BUTTON = (By.XPATH, '//a[contains(text(), "Приложения")]')
    DEV_ACCOUNT_PAGE_PROFILE_BUTTON = (By.XPATH, '//a[contains(@href, "/console/developer")]')
    DEV_ACCOUNT_PAGE_LINKED_ACCOUNTS = (
        By.XPATH,
        '//div[contains(text(),"Пользователи")]',
    )
    DEV_ACCOUNT_PAGE_CREATE_APP_BUTTON = (By.CLASS_NAME, 'apps-header__create-app')
    DEV_ACCOUNT_PAGE_ICON_USER = (By.CLASS_NAME, 'UserID-Avatar-Image')
    DEV_ACCOUNT_PAGE_SEARCH_INPUT_NAME = (By.XPATH, '//span[text()="Название"]/../input')
    DEV_ACCOUNT_PAGE_SEARCH_INPUT = (By.CLASS_NAME, 'applications-list__filter-input')
    DEV_ACCOUNT_PAGE_APPLICATION_LIST_HEADER = (By.CSS_SELECTOR, '.apps-header')
    DEV_ACCOUNT_PAGE_APPLICATION_LIST_FILTERS = (By.CLASS_NAME, 'applications-list__filters')
    DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_TYPE_APP = (
        By.XPATH,
        '//th[contains(@class, "applications-list__table_col_type_app")]',
    )
    DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_TYPE_DATE = (
        By.XPATH,
        '//th[contains(@class, "applications-list__table_col_type_date")]',
    )
    DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_TYPE_STATUS = (
        By.XPATH,
        '//th[contains(@class, "applications-list__table_col_type_status")]',
    )
    DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE = (By.CSS_SELECTOR, '.applications-list .applications-list__table')
    DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW = (By.CLASS_NAME, 'applications-list-item__table__app-row')
    DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_APP_NO_ICON = (
        By.CLASS_NAME,
        'applications-list-item__table_app_no-icon',
    )
    DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_APP_HOVER_TEXT_TITLE = (
        By.CLASS_NAME,
        'applications-list-item__table_hover-text_title',
    )
    DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_DRAFT_LABEL = (
        By.CLASS_NAME,
        'applications-list-item__table_draft-label',
    )
    DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_DATE = (By.CLASS_NAME, 'applications-list-item__table_changed')
    DEV_ACCOUNT_PAGE_APPLICATION_LIST_TABLE_APP_ROW_STATUS_TYPE_CREATED = (
        By.CLASS_NAME,
        'applications-list-item__table_status_cell',
    )
    DEV_ACCOUNT_PAGE_FOOTER = (By.CSS_SELECTOR, '.copyright')
    DOCUMENTATION = (
        By.XPATH,
        '//a[contains(text(),"Документация")]',
    )
    FEEDBACK = (
        By.XPATH,
        '//div[contains(text(),"Обратная связь")]',
    )
    DEVELOPER_BLOG = (
        By.XPATH,
        '//div[contains(text(),"Новости для разработчиков")]',
    )
    COMMUNITY = (
        By.XPATH,
        '//div[contains(text(),"Telegram-сообщество")]',
    )


class AdminDevPageApplicationsDraftLocators(object):
    DRAFT_TAB = (By.CSS_SELECTOR, '[data-qa="application-info-draft"]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_GET_PAGE = (By.CLASS_NAME, 'tabs__tab_application-info-draft')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_GET_PAGE_APPLICATION_INFO_TITLE = (
        By.CLASS_NAME,
        'application-info__header_title',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_TITLE_SELECTED = (By.CLASS_NAME, 'tabs__title_selected')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_METRICS = (By.XPATH, '//span[contains(text(),"Метрики")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_PURCHASES = (By.XPATH, '//span[contains(text(),"Инап-покупки")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_ADVERTISING = (By.XPATH, '//span[contains(text(),"Реклама")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_LEADERBOARDS = (By.XPATH, '//span[contains(text(),"Лидерборды")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_PROMOS = (By.XPATH, '//span[contains(text(),"Промоакции")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_REVIEWS = (By.XPATH, '//span[contains(text(),"Отзывы")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TABS_SETTINGS = (By.XPATH, '//span[contains(text(),"Настройки")]')

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_CREATE_BUTTON = (
        By.XPATH,
        '//div[contains(@class, "application-draft__languages")]//button[contains(@class, "g-button_size_l")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_LIST_SELECTED = (By.CLASS_NAME, 'application-draft__languages')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_LIST_ENGLISH = (
        By.XPATH,
        '//div[contains(@class, "gc-adaptive-tabs__tab-container_last-tab")]//div[contains(text(),"Английский")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANGUAGES_LIST_REMOVE_ICON = (
        By.XPATH,
        '//div[contains(@class, "gc-adaptive-tabs")]//button[contains(@class,"g-button_size_s")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_LANG_PERCENT = (
        By.XPATH,
        '//div[contains(@class, "LangTab-module__featureMeter")]',
    )

    DEV_ACCOUNT_APPLICATION_DRAFT_TRANSLATION_TITLE = (By.XPATH, '//label[contains(@for, "gameLanguages")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_TRANSLATION_SELECT = (By.XPATH, '//span[text()="Категории"]')
    DEV_ACCOUNT_APPLICATION_DRAFT_TRANSLATION_BUTTON = (
        By.XPATH,
        '//button[contains(@class, "g-button_width_auto")]',
    )

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_NAME_INPUT_FIELD = (By.XPATH, '//input[contains(@id, "title")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_NAME_TITLE = (By.XPATH, '//label[contains(@for, "title")]')

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SEO_DESCRIPTION_TITLE = (By.XPATH, '//label[contains(@for, "seo-description")]')
    APPLICATION_DRAFT_PAGE_DEVELOPER_COMMENT_INPUT_FIELD = (
        By.XPATH,
        '//textarea[contains(@name, "developer-comment")]',
    )
    APPLICATION_DRAFT_PAGE_SEO_DESCRIPTION_INPUT_FIELD = (
        By.XPATH,
        '//textarea[contains(@id, "seo-description")]',
    )

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ABOUT_GAME_TITLE = (
        By.XPATH,
        '//div[@data-testid="description"]//label[contains(@for, "description")]',
    )
    APPLICATION_DRAFT_PAGE_ABOUT_GAME_INPUT_FIELD = (
        By.XPATH,
        '//div[@data-testid="description"]//textarea[contains(@id, "description")]',
    )
    APPLICATION_DRAFT_VALIDATION_LOCATOR = (By.CLASS_NAME, 'form-length-tip__length_valid')

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_BLOCK = (By.CLASS_NAME, 'label-wrapper')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_BLOCK_TITLE = (By.CLASS_NAME, 'label-wrapper__label')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_BLOCK_TEXTAREA = (By.TAG_NAME, 'textarea')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_BLOCK_WARNING = (By.CLASS_NAME, 'form-length-tip__warn')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_BLOCK_LENGTH_TEXT = (By.CLASS_NAME, 'form-length-tip__length')

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_HOW_TO_PLAY_TITLE = (
        By.XPATH,
        '//div[@data-testid="instruction"]//label[contains(@for, "instruction")]',
    )
    APPLICATION_DRAFT_PAGE_HOW_TO_PLAY_INPUT_FIELD = (By.XPATH, '//textarea[contains(@id, "instruction")]')

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_VERSION_TITLE = (By.XPATH, '//label[contains(@for, "version")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_VERSION_INPUT_FIELD = (By.XPATH, '//input[contains(@id, "version")]')

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CATEGORIES_SELECT_CONTROL = (
        By.XPATH,
        '//div[contains(@class,"g-select")]/..//span[contains(text(),"Категории")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CATEGORIES_TITLE = (By.XPATH, '//label[contains(@for, "categories")]')

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TAGS_TITLE = (By.XPATH, '//label[contains(@for, "tags")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TAGS_INPUT_FIELD = (By.XPATH, '//input[contains(@placeholder, "Теги")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TAG = (By.CLASS_NAME, 'g-select-list__option')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_TAG_PIN = (
        By.XPATH,
        '//div[contains(@data-qa, "FormSuggestedItemsInput-SelectedItem")]',
    )

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_KEYWORDS_TITLE = (By.XPATH, '//label[contains(@for, "keywords")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_KEYWORDS_INPUT_FIELD = (By.XPATH, '//input[contains(@id, "keywords")]')

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_ICON_TITLE = (By.XPATH, '//label[contains(@for, "icon")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_ICON_BUTTON_ATTACH_CONTROL = (
        By.XPATH,
        '//input[contains(@id, "icon")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_ICON_TEXT = (
        By.XPATH,
        '//div[@data-testid="icon"]//span[contains(@class,"g-button__icon_side_start")]',
    )

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_COVER_TITLE = (By.XPATH, '//label[contains(@for, "cover")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_COVER_BUTTON_ATTACH_CONTROL = (
        By.XPATH,
        '//input[contains(@id, "cover")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_PROMO_MATERIALS_TITLE_HEADER = (
        By.XPATH,
        '//h3[contains(text(), "Видео геймплея")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_VERTICAL_VIDEO_TITLE = (
        By.XPATH,
        '//label[contains(@for, "video-common-promo-vertical")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_BUTTON_VERTICAL_VIDEO_ATTACH_CONTROL = (
        By.XPATH,
        '//input[contains(@id, "video-common-promo-vertical")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_HORIZONTAL_VIDEO_TITLE = (
        By.XPATH,
        '//label[contains(@for, "video-common-promo-horizontal")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_BUTTON_HORIZONTAL_VIDEO_ATTACH_CONTROL = (
        By.XPATH,
        '//input[contains(@id, "video-common-promo-horizontal")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_BUTTON_GIF_IMAGE_TITLE = (
        By.XPATH,
        '//label[contains(@for, "gif-common-promo")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_CHANGEABLE_FIELDS_BUTTON_GIF_IMAGE_ATTACH_CONTROL = (
        By.XPATH,
        '//input[contains(@id, "gif-common-promo")]',
    )

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SOURCES_ARCHIVE_TITLE = (By.XPATH, '//label[contains(@for, "sources")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SOURCES_ARCHIVE_ATTACH_CONTROL = (By.XPATH, '//input[contains(@id, "sources")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_TITLE_HEADER = (By.XPATH, '//label[contains(text(), "Скриншоты")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_HINT = (
        By.XPATH,
        '//div[@data-testid="screenshotsPlatform"]//div[contains(@class, "hint")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_MOBILE_SCREENSHOT_ORIENTATION_TITLE = (
        By.XPATH,
        '//label[contains(@for, "mobile.visual-instructions-orientation")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_MOBILE_SCREENSHOT_ORIENTATION_BUTTON = (
        By.XPATH,
        '//div[contains(@data-testid,"mobile.visual-instructions-orientation")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_MOBILE_ADD_SCREENSHOTS_TITLE = (
        By.XPATH,
        '//label[contains(@for, "screenshots-mobile")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_INSTRUCTIONS_MOBILE_ADD_SCREENSHOTS_ATTACH_CONTROL = (
        By.XPATH,
        '//input[contains(@id, "screenshots-mobile")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_AGE_RATING_TITLE = (By.XPATH, '//label[contains(@for, "ageRating")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_AGE_RATING_BUTTON = (
        By.XPATH,
        '//div[contains(@class,"g-select")]/..//span[contains(text(),"Любая")]',
    )

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_SUPPORTED_PLATFORM_TITLE = (
        By.XPATH,
        '//label[contains(@for, "platformsFeature")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_ORIENTATION_TITLE = (
        By.XPATH,
        '//label[contains(@for, "orientationFeature")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_CLOUD_SAVE_TITLE = (
        By.XPATH,
        '//label[contains(@for, "cloudSaveFeature")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_CLOUD_SAVE_CHECKBOX_CONTROL = (
        By.XPATH,
        '//input[contains(@id, "cloudSaveFeature")]',
    )

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_LAST_MODIFICATION_TITLE = (
        By.XPATH,
        '//span[contains(text(), "Последнее изменение")]',
    )

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_POSTPONE_PUBLICATION_TITLE = (
        By.XPATH,
        '//label[contains(@for, "handbrake")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_POSTPONE_PUBLICATION_CHECKBOX_CONTROL = (
        By.XPATH,
        '//input[contains(@id, "handbrake")]',
    )

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_DEVELOPERS_COMMENT_TITLE = (
        By.XPATH,
        '//label[contains(@for, "developer-comment")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_FEATURES_DEVELOPERS_COMMENT_INPUT = (
        By.XPATH,
        '//textarea[contains(@id, "developer-comment")]',
    )

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ADVERTISING_VIDEO_TITLE_HEADER = (
        By.XPATH,
        '//label[contains(text(), "Рекламные видео")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ADVERTISING_VIDEO_TITLE = (By.XPATH, '//label[contains(@for, "ad-videos")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ADVERTISING_VIDEO_BUTTON_ATTACH_CONTROL = (
        By.XPATH,
        '//input[contains(@id, "ad-videos")]',
    )

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_PANEL_BUTTONS_SAVE = (By.XPATH, '//span[contains(text(), "Сохранить")]')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_PANEL_BUTTONS_SUBMIT_FOR_MODERATION = (
        By.XPATH,
        '//span[contains(text(), "Отправить")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_STICKY_PANEL_BUTTON_MORE = (
        By.XPATH,
        '//div[contains(@class,"form__controls-wrapper_sticky")]/..//div[contains(@class,"module__extraControls")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_STICKY_PANEL_BUTTONS_DELETE = (By.XPATH, '//span[contains(text(), "Удалить")]')

    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SOURCES_HINT = (
        By.XPATH,
        '//div[@data-testid="sources"]//div[contains(@class, "hint")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ADV_VIDEOS_HINT = (
        By.XPATH,
        '//div[@data-testid="ad-videos"]//div[contains(@class, "hint")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_GAME_NAME_HINT = (
        By.XPATH,
        '//div[@data-testid="title"]//div[contains(@class, "hint")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_SEO_DESCRIPTION_HINT = (
        By.XPATH,
        '//div[@data-testid="seo-description"]//div[contains(@class, "hint")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ABOUT_GAME_HINT = (
        By.XPATH,
        '//div[@data-testid="description"]//div[contains(@class, "hint")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_HOW_TO_PLAY_HINT = (
        By.XPATH,
        '//div[@data-testid="instruction"]//div[contains(@class, "hint")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_ICON_TEXT = (
        By.XPATH,
        '//div[@data-testid="icon"]//div[contains(text(), "512×512px")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_MASKABLE_ICON_TEXT = (
        By.XPATH,
        '//div[@data-testid="maskableIcon"]//div[contains(text(), "512×512px")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_COVER_TEXT = (
        By.XPATH,
        '//div[@data-testid="cover"]//div[contains(text(), "800×470px")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_DRAFT = (By.CSS_SELECTOR, '[data-qa="application-info-draft"]')
    DEV_ACCOUNT_APPLICATION_DRAFT_SWITCH = (
        By.XPATH,
        '//label[contains(@class,"g-switch")]//input[contains(@aria-checked,"false")]',
    )
    DEV_ACCOUNT_APPLICATION_DRAFT_AI_SWITCH = (
        By.XPATH,
        '//input[contains(@name,"generatedContextAllowCheckBox")]/../input[contains(@aria-checked,"true")]',
    )


class AdminDraftPageApplicationMetricsInapTabLocators(object):
    METRICS_INAP_TAB = (By.XPATH, '//button[@data-qa = "inapp"]')
    METRICS_INAP_ALERT = (By.XPATH, '//div[contains(@class,"application-alerts")]')
    METRICS_INAP_THROBBER = (By.CLASS_NAME, 'g-spin__inner')
    METRICS_INAP_PAGE = (By.CLASS_NAME, 'tabs__tab_inapp')
    METRICS_INAP_CONTENT = (By.XPATH, '//div[contains(@style,"display: block")]')
    METRICS_INAP_METRICS_TAB = (By.XPATH, '//div[contains(@title,"Метрики")]')
    METRICS_INAP_REPORT_TAB = (By.XPATH, '//div[contains(@title,"Отчёт")]')
    METRICS_INAP_TRANSACTIONS_TAB = (By.XPATH, '//div[contains(@title,"Транзакции")]')
    METRICS_INAP_WIDGETS = (By.XPATH, '//div[contains(@class,"application-widgets_count_3")]')
    METRICS_INAP_CHARTS = (By.CSS_SELECTOR, '.g-row .chartkit__container')
    METRICS_INAP_HINT = (By.XPATH, '//div[contains(@class,"Tooltip")]')
    METRICS_INAP_TABLE = (By.XPATH, '//div[contains(@class,"g-table")]')
    METRICS_INAP_SELECT = (By.XPATH, '//div[contains(@class,"g-select")]')
    METRICS_INAP_DATE = (By.XPATH, '//div[contains(@class,"g-date")]')
    METRICS_INAP_INPUT = (By.XPATH, '//div[contains(@class,"g-text-input")]')


class AdminDraftPageApplicationPurchasesTabLocators(object):
    PURCHASES_TAB = (By.XPATH, '//button[contains(@data-qa,"application-purchases")]')
    PURCHASES_TAB_INAP_TAB = (By.XPATH, '//div[contains(@title,"Инапы")]')
    PURCHASES_TAB_SETTINGS_TAB = (By.XPATH, '//div[contains(@title,"Настройки")]')
    PURCHASES_TAB_PRICES_TAB = (By.XPATH, '//div[contains(@title,"Цены в\u00a0странах и\u00a0регионах")]')
    PURCHASES_TAB_OBJECT_FOR_INPUT = (
        By.XPATH,
        '//div[contains(@class, "application-purchases-test-users__new-login")]//input',
    )
    PURCHASES_TAB_OBJECT_FOR_BUTTON = (
        By.XPATH,
        '//div[contains(@class, "application-purchases-test-users__new-login")]/button',
    )
    PURCHASES_TAB_VAT_STATUS = (By.XPATH, '//span[contains(text(), "НДС")]')
    PURCHASES_TABLE = (By.CLASS_NAME, 'g-table__table')
    PURCHASES_CONTROLS = (By.XPATH, '//div[contains(@class, "PurchasesSection")]/div[contains(@style, "flex-wrap")]')
    PURCHASES_SIGNITURE = (By.XPATH, '//div[contains(@class,"SettingsSection")]/div[contains(@class,"g-box")]')
    PURCHASES_TAB_BUTTON_CREATE = (
        By.XPATH,
        '//div[contains(@class, "tabs__tab_application-purchases")]/..//a[contains(@class, "g-button")]',
    )
    PURCHASES_BUTTON_PLUS = (
        By.XPATH,
        '//div[contains(@class, "PurchasesSection")]//button[contains(@title, "Создать")]',
    )
    PURCHASES_TAB_TEST_USERS = (By.XPATH, '//div[contains(@class, "module__testUsers")]')
    PURCHASES_WINDOW = (By.CLASS_NAME, 'g-modal__content-aligner')
    PURCHASES_WINDOW_CANCEL_BUTTON = (By.XPATH, '//span[contains(text(), "Отмена")]')
    PURCHASES_WINDOW_SUBMIT_BUTTON = (By.XPATH, '//button[@type = "submit"]')
    PURCHASES_WINDOW_DELETE_BUTTON = (By.XPATH, '//span[contains(text(), "Удалить")]')
    PURCHASES_WINDOW_UPLOAD_BUTTON = (By.XPATH, '//span[contains(text(), "Изменить")]')
    PURCHASES_WINDOW_BUTTON_OK = (By.XPATH, '//span[contains(text(), "OK")]')
    PURCHASES_WINDOW_ID = (By.XPATH, '//input[@name = "id"]')
    PURCHASES_WINDOW_TITLE_RU = (By.XPATH, '//input[@name = "title-ru"]')
    PURCHASES_WINDOW_TAB_EN = (By.XPATH, '//div[@title = "Английский"]')
    PURCHASES_WINDOW_TITLE_EN = (By.XPATH, '//input[@name = "title-en"]')
    PURCHASES_WINDOW_PRICE = (By.XPATH, '//input[@name = "price-value"]')
    PURCHASES_WINDOW_ICON_UPLOAD_BUTTON = (
        By.XPATH,
        '//div[contains(@class, "application-purchases-edit-modal__form")]//input[@name = "image"]',
    )
    PURCHASES_DEFAULT_ICON_UPLOAD_BUTTON = (By.XPATH, '//input[@name = "image"]')
    PURCHASES_WINDOW_FILE_ATTACH = (By.XPATH, '//img[contains(@class, "form-attach__image")]')
    PURCHASES_WINDOW_FILE_DELETE = (By.XPATH, '//div[contains(@class, "form-attach__close")]')
    PURCHASES_WINDOW_THROBBER = (By.CLASS_NAME, 'g-spin__inner')
    PURCHASES_TAB_INAP = (By.XPATH, '//div[contains(@class, "g-table")]//td[contains(text(), "999")]')
    PURCHASES_PRICE_DOWNLOAD = (
        By.XPATH,
        '//button[contains(@class, "CurrencyRegionalPrices-module__downloadCSVButton")]',
    )
    PURCHASES_PRICE_TABLE = (
        By.XPATH,
        '//div[contains(@class, "CurrencyRegionalPrices-module__table")]',
    )
    PURCHASES_YAN_INPUT = (By.XPATH, '//span[contains(@class, "yanInput")]')
    PURCHASES_BUTTON_MORE = (By.CSS_SELECTOR, '.g-tab-panel .g-dropdown-menu__switcher-button')
    PURCHASES_CSV_SAMPLE = (By.XPATH, '//div[contains(text(), "пример")]')
    PURCHASES_CSV_DOWNLOAD = (By.XPATH, '//div[contains(text(), "таблицу")]')
    PURCHASES_CSV_UPLOAD = (By.XPATH, '//button[contains(@class, "FileInputButton")]')
    PURCHASES_CSV_BUTTON = (By.XPATH, '//input[@name = "csv"]')
    PURCHASES_STATUS_ALLOW = (By.XPATH, '//span[contains(text(), "подключены")]')
    PURCHASES_CSV_CONFIRM_DIALOG = (By.XPATH, '//div[contains(@class, "ValidationModal-module__content")]')
    PURCHASES_CSV_CONFIRM_DIALOG_IMPORT_BUTTON = (By.XPATH, '//span[contains(text(), "Импортировать")]')
    PURCHASES_TOASTER = (By.XPATH, '//div[contains(@class, "g-toast_theme_success")]')
    PURCHASES_TAB_INAP1_FROM_CSV = (By.XPATH, '//div[contains(@class, "g-table")]//td[contains(text(), "100")]')
    PURCHASES_TAB_INAP2_FROM_CSV = (By.XPATH, '//div[contains(@class, "g-table")]//td[contains(text(), "101")]')
    PURCHASES_ICON = (By.XPATH, '//img[contains(@class,"AppIcon")]')
    PURCHASES_ALERT_DEFAULT_ICON = (By.CLASS_NAME, 'g-alert')
    PURCHASES_WELCOME_BANNER = (By.XPATH, '//section[contains(@class, "WelcomeBanner")]')
    PURCHASES_WELCOME_CARD = (By.XPATH, '//section[contains(@class, "WelcomeCards")]')
    PURCHASES_DOC = (By.XPATH, '//a[contains(@href, "/purchases")]')


class AdminDraftPageApplicationAdsTabLocators(object):
    ADS_TAB = (By.XPATH, '//button[contains(@data-qa,"ads")]')
    ADS_TAB_MAIL_ELEMENT = (By.XPATH, '//div[contains(@class, "tab_selected tabs__tab_ads")]')
    ADS_TAB_SETTINGS_RSYA_BLOCK = (By.XPATH, '//h1[contains(text(),"Статистика РСЯ")]')
    ADS_TAB_SETTINGS_RSYA_BUTTON = (By.CLASS_NAME, 'monetization-button')
    ADS_TAB_SETTINGS_RSYA_LINKS = (By.CLASS_NAME, 'application-ads-settings__rsya-links')
    ADS_TAB_SETTINGS_VIDEO_COURSE_BLOCK = (By.XPATH, '//h1[contains(text(),"Пройдите экспресс-курс")]')
    ADS_TAB_SETTINGS_VIDEO_COURSE_SECTION = (By.CLASS_NAME, 'application-ads-settings__section')
    ADS_TAB_SETTINGS_VIDEO_COURSE_BUTTON = (By.XPATH, '//span[contains(text(),"Посмотреть курс")]')
    ADS_TAB_SETTINGS_STICKY_BANNERS_TITLE_HEADER = (
        By.XPATH,
        '//span[contains(text(), "Sticky баннеры")]',
    )
    ADS_TAB_SETTINGS_STICKY_BANNER_IN_PORTRAIT_ORIENTATION_TITLE = (
        By.XPATH,
        '//label[contains(@for, "stickyAdvMobilePortrait")]',
    )
    ADS_TAB_SETTINGS_BANNER_IN_PORTRAIT_ORIENTATION_BUTTON = (
        By.XPATH,
        '//span[contains(text(), "Внизу (рекомендуемое)")]',
    )
    ADS_TAB_SETTINGS_STICKY_BANNER_IN_LANDSCAPE_ORIENTATION_TITLE = (
        By.XPATH,
        '//label[contains(@for, "stickyAdvMobileLandscape")]',
    )
    ADS_TAB_SETTINGS__IN_DESKTOP_ORIENTATION_TITLE = (
        By.XPATH,
        '//label[contains(@for, "stickyAdvDesktop")]',
    )
    ADS_TAB_SETTINGS_STICKY_BANNER_IN_DESKTOP_ORIENTATION_CHECKBOX = (
        By.XPATH,
        '//input[contains(@id, "stickyAdvDesktop")]',
    )
    ADS_TAB_SETTINGS_STICKY_BANNER_DO_NOT_SHOW_THE_STICKY_BANNER_TITLE = (
        By.XPATH,
        '//label[contains(@for, "stickyAdvDisabledOnStart")]',
    )
    ADS_TAB_SETTINGS_STICKY_BANNER_DO_NOT_SHOW_THE_STICKY_BANNER_CHECKBOX = (
        By.XPATH,
        '//input[contains(@id, "stickyAdvDisabledOnStart")]',
    )
    ADS_TAB_SETTINGS_STICKY_TEXT = (
        By.XPATH,
        '//span[contains(text(), "Viewport для отображения игры уменьшается")]',
    )


class AdminDraftPageApplicationLeaderboardsTabLocators(object):
    LEADERBOARDS_TAB = (By.XPATH, '//button[contains(@data-qa,"leaderboards")]')
    LEADERBOARDS_TAB_ALL_BUTTONS = (By.CLASS_NAME, 'leaderboard-title-input__button')
    LEADERBOARDS_TAB_APPLICATION_OBJECT = (By.CLASS_NAME, 'application-leaderboards')
    LEADERBOARDS_TAB_APPLICATION_OBJECT_TITLE = (By.XPATH, '//h2[contains(@class,"application-block__title")]')
    LEADERBOARDS_TAB_TECHNICAL_NAME_TITLE = (By.XPATH, '//h3[contains(text(),"Техническое название")]')
    LEADERBOARDS_TAB_TECHNICAL_NAME_INPUT = (By.XPATH, '//input[contains(@placeholder,"Техническое название")]')
    LEADERBOARDS_TAB_LOCALIZED_NAME_TITLE = (
        By.XPATH,
        '//h3[contains(text(),"Локализированное отображаемое название лидерборда")]',
    )
    LEADERBOARDS_TAB_DISPLAYED_NAME_TITLE_RU = (
        By.XPATH,
        '//h3[contains(text(),"[ru] Отображаемое название лидерборда")]',
    )
    LEADERBOARDS_TAB_DISPLAYED_NAME_INPUT = (
        By.XPATH,
        '//input[contains(@placeholder,"[ru] Отображаемое название лидерборда")]',
    )
    LEADERBOARDS_TAB_BASIC_LEADERBOARD_TITLE = (By.XPATH, '//h3[contains(text(),"Основной лидерборд")]')
    LEADERBOARDS_TAB_BASIC_LEADERBOARD_CHECKBOX = (By.CLASS_NAME, 'g-checkbox_checked')
    LEADERBOARDS_TAB_TYPE_LEADERBOARD_TITLE = (By.XPATH, '//h3[contains(text(),"Тип лидерборда")]')
    LEADERBOARDS_TAB_TYPE_LEADERBOARD_RADIOBOX_NUMERIC = (By.XPATH, '//span[contains(text(),"numeric")]')
    LEADERBOARDS_TAB_TYPE_LEADERBOARD_RADIOBOX_TIME = (By.XPATH, '//span[contains(text(),"time")]')
    LEADERBOARDS_TAB_SORTING_TITLE = (By.XPATH, '//h3[contains(text(),"Направление сортировки")]')
    LEADERBOARDS_TAB_SORTING_RADIOBOX_DESCENDING = (By.XPATH, '//span[contains(text(),"убыванию")]')
    LEADERBOARDS_TAB_SORTING_RADIOBOX_ASCENDING = (By.XPATH, '//span[contains(text(),"возрастанию")]')
    LEADERBOARDS_TAB_SCORE_OFFSET_TITLE = (By.XPATH, '//h3[contains(text(),"Размер десятичной")]')
    LEADERBOARDS_TAB_SCORE_OFFSET_INPUT = (By.XPATH, '//input[contains(@placeholder,"Размер десятичной")]')
    LEADERBOARDS_TAB_BUTTON_SAVE = (
        By.XPATH,
        '//div[contains(@class, "application-leaderboard-form")]//span[contains(text(),"Сохранить")]',
    )
    LEADERBOARD_TITLE_PER_LOCALE = (By.XPATH, '//h3[contains(text(),"[{}]")]')
    LEADERBOARD_TITLE_INPUT_PER_LOCALE = (By.XPATH, '//input[contains(@placeholder,"[{}]")]')


class AdminDraftPageApplicationPromotionsTabLocators(object):
    PROMOTIONS_TAB = (By.CLASS_NAME, 'tabs__tab_application-promotions')
    PROMOTIONS_TAB_BUTTON = (By.XPATH, '//button[contains(@data-qa,"application-promotions")]')
    PROMOTIONS_TAB_BUTTON_CREATE_PROMO = (By.XPATH, '//button[contains(@class,"createButton")]')
    PROMOTIONS_TAB_MODAL_WINDOW = (By.XPATH, '//div[contains(@class,"g-modal_open")]')
    PROMOTIONS_TAB_FORM_TITLE = (By.XPATH, '//div[contains(@data-testid,"title")]//input[contains(@type, "text")]')
    PROMOTIONS_TAB_FORM_TIME = (By.CSS_SELECTOR, '#endTime0')
    PROMOTIONS_TAB_FORM_TIME_BUTTON_DELETE = (
        By.XPATH,
        '//div[contains(@data-testid,"endTime")]//button[contains(@class,"g-clear-button")]',
    )
    PROMOTIONS_TAB_FORM_SUBMIT_BUTTON = (By.XPATH, '//button[contains(@type,"submit")]')
    PROMOTIONS_TAB_FORM_CONFIRM_DIALOG = (By.XPATH, '//div[contains(@class,"ConfirmDialog-module")]')
    PROMOTIONS_TAB_BUTTON_OK = (By.XPATH, '//span[contains(text(), "OK")]')
    PROMOTIONS_TAB_ROW = (By.CLASS_NAME, 'g-table__body')
    PROMOTIONS_TAB_BUTTON_MORE = (By.CLASS_NAME, 'extraControls')
    PROMOTIONS_TAB_BUTTON_DELETE = (By.XPATH, '//span[contains(text(), "Удалить")]')


class AdminDraftPageApplicationReviewsTabLocators(object):
    REVIEWS_TAB = (By.XPATH, '//button[contains(@data-qa,"application-reviews")]')
    REVIEWS_TAB_ESTIMATES_TITLE = (By.XPATH, '//h2[contains(text(),"Оценки")]')
    REVIEWS_TAB_ESTIMATES_KEY = (By.XPATH, '//span[contains(text(),"Оценка игры")]')
    REVIEWS_TAB_REVIEWS_OBJECT = (By.CSS_SELECTOR, '.application-reviews')
    REVIEWS_TAB_REVIEWS_TITLE = (By.XPATH, '//span[contains(text(),"Отзывы") and @class="application-reviews__key"]')
    REVIEWS_TAB_REVIEWS_VALUE = (By.XPATH, '//h2/span[contains(@class, "application-reviews__value")]')
    REVIEWS_TAB_HINT = (By.CLASS_NAME, 'application-reviews__hint')


class AdminDraftPageApplicationSettingsTabLocators(object):
    SETTINGS_TAB = (By.XPATH, '//button[contains(@data-qa,"settings")]')
    SETTINGS_TAB_TITLE = (By.CLASS_NAME, 'application-csp-rules__title')
    REASON_OBJECT = (By.XPATH, '//div[contains(@data-testid,"reason")]')
    REASON_TITLE = (By.XPATH, '//label[contains(text(),"Причина использования хостов")]')
    HOST_OBJECT = (By.XPATH, '//div[contains(@data-testid,"requestedHosts") and contains(@class, "label")]')
    HOST_TITLE = (By.XPATH, '//label[contains(text(),"Хосты")]')
    RESULT = (By.XPATH, '//summary[contains(text(),"Текущий список хостов")]')
    SAVE_BUTTON = (By.XPATH, '//span[contains(text(),"Сохранить")]')
    CSP_LINK = (By.XPATH, '//a[contains(text(),"Content Security Policy")]')
    DEVELOPER_INSTRUCTION_LINK = (By.XPATH, '//a[contains(text(),"Руководстве разработчика")]')
    MESSAGE_TEXT_1 = (By.XPATH, '//p[contains(text(), "целях дополнительной")]')
    MESSAGE_TEXT_2 = (By.XPATH, '//p[contains(text(), "нашими специалистами")]')


class AdminDevPageProfileLocators(object):
    PROFILE_TITLE = (By.CLASS_NAME, 'page__title')
    PROFILE_TABLE_ROW_NAMES = (By.CLASS_NAME, 'description-property__name')
    PROFILE_TABLE_ROW_VALUES = (By.CLASS_NAME, 'description-property__value')
    DEV_BUTTON = (By.XPATH, '//div[contains(@class,"developer")]//a[contains(@href, "/developer/")]')
    LOGO_BUTTON = (By.CLASS_NAME, 'form-attach__attachment')
    LANGUAGE_BUTTON_SELECT = (By.CSS_SELECTOR, '[data-testid="lang"]')
    ADDITIONAL_INPUT = (By.XPATH, '//input[contains(@type,"email")]')
    TELEGRAM_INPUT = (By.XPATH, '//input[contains(@name,"telegram")]')
    ACCEPT_BUTTON = (By.XPATH, '//span[contains(text(), "Применить")]')
    DECLINE_BUTTON = (By.XPATH, '//span[contains(text(), "Отказаться")]')
    OFFER_CHECKBOX = (By.CLASS_NAME, 'g-checkbox__control')
    OFFER_DECLINE_BUTTON = (By.XPATH, '//span[contains(text(),"Отказаться")]')
    OFFER_ALERT_BUTTON = (
        By.XPATH,
        '//div[contains(@class,"oferta-for-user-profile__modal-button-container")]/..//button[contains(@class,"g-button_pin_round-round")]',
    )
    DARK_THEME_BUTTON = (By.XPATH, '//input[@value="dark"]')
    DARK_THEME_MODE = (By.CLASS_NAME, 'g-root_theme_dark')


class AdminDevPageEducationLocators(object):
    EDUCATION_PAGE_CLICK = (
        By.XPATH,
        '//div[contains(text(),"Обучение")]',
    )
    EDUCATION_PAGE_404 = (By.CLASS_NAME, 'b-page')


class AdminDevPageChatLocators(object):
    CHAT_BUTTON = (By.XPATH, '//button[contains(@class,"chat-button")]')
    CHAT_POPUP = (By.XPATH, '//div[contains(@class,"ya-chat-base__mount_visible")]')


class AdminDevPageUserMenuLocators(object):
    USER_POPUP_FRAME = (By.CLASS_NAME, 'UserWidget-Iframe')
    USER_MENU_ICON = (By.CLASS_NAME, 'UserID-Account')
    USER_MENU_POPUP = (By.CLASS_NAME, 'UserWidget-Dialog')
    USER_MENU_POPUP_LOGOUT = (By.XPATH, '//div[contains(@data-testid, "show-logout-page")]')
    USER_MENU_POPUP_RSYA = (By.XPATH, '//div[contains(@class,"List Menu")]')


class AdminDraftPagePublishDraftLocators(object):
    PUBLISHED_TAB = (By.CSS_SELECTOR, '[data-qa="application-info-published"]')
    LANG_PERCENT = (By.XPATH, '//div[contains(@class, "LangTab-module__featureMeter")]')
    LANGUAGE_PANEL = (By.XPATH, '//div[contains(@class,"application-published-data__languages")]')
    LANGUAGE_RUS_BUTTON = (
        By.XPATH,
        '//div[contains(text(),"Русский")]',
    )
    LANGUAGE_SELECTOR = (
        By.XPATH,
        '//div[contains(@class,"gc-adaptive-tabs__select-switcher")]',
    )
    OBJECT = (By.CLASS_NAME, 'application-published-data__grouped-block')
    GAME_TRANSLATED = (By.XPATH, '//span[contains(text(),"Игра переведена")]')
    GAME_TRANSLATED_VALUE = (By.XPATH, '//span[contains(text(),"Игра переведена")]/following-sibling::span')
    NAME = (By.XPATH, '//span[contains(text(),"Название")]')
    NAME_VALUE = (By.XPATH, '//span[contains(text(),"Ежики!")]')
    SEO = (By.XPATH, '//span[contains(text(),"Описание для SEO")]')
    SEO_VALUE = (By.XPATH, '//span[contains(text(),"игра,ежики,нано,ферма,farm,принцеса")]')
    ABOUT_GAME = (By.XPATH, '//span[contains(text(),"Об\u00a0игре")]')
    ABOUT_GAME_VALUE = (By.XPATH, '//span[contains(text(),"Скорее в игру! Другие Ежики уже ждут тебя!")]')
    HOW_TO_PLAY = (By.XPATH, '//span[contains(text(),"Как играть")]')
    HOW_TO_PLAY_VALUE = (By.XPATH, '//span[contains(text(),"Выполняй заказы на фестивалях и получай монеты")]')
    VERSION = (By.XPATH, '//span[contains(text(),"Версия")]')
    VERSION_VALUE = (By.XPATH, '//span[contains(text(),"0.0.0")]')
    LINK_TO_THE_GAME = (By.XPATH, '//span[contains(text(),"Ссылка на")]')
    LINK_TO_THE_GAME_OPEN_BUTTON = (By.XPATH, '//a[text()="Открыть"]')
    LINK_TO_THE_GAME_DOWNLOAD_ARCHIVE_BUTTON = (By.XPATH, '//span[contains(text(),"Скачать архив")]')
    CATEGORY = (By.XPATH, '//span[contains(text(),"Категории")]')
    CATEGORY_VALUE = (By.XPATH, '//span[contains(text(),"Симуляторы, Экономические")]')
    TAGS = (By.XPATH, '//span[contains(text(),"Теги")]')
    TAGS_VALUE = (By.XPATH, '//span[contains(text(),"бесплатные, браузерные, визуальные")]')
    KEYWORDS = (By.XPATH, '//span[contains(text(),"Ключевые слова")]')
    KEYWORDS_VALUE = (By.XPATH, '//span[contains(text(),"ферма, ежики, игра, farm, game, garden")]')
    ICON = (By.XPATH, '//span[contains(text(),"Иконка")]')
    PUBLISHED_ICON = (By.CLASS_NAME, 'application-published-data__app-icon')
    COVER = (By.XPATH, '//span[contains(text(),"Обложка")]')
    PUBLISHED_COVER = (By.CLASS_NAME, 'application-published-data__app-cover')
    VIDEO_GAMEPLAY_TITLE = (By.XPATH, '//h4[contains(text(),"Видео геймплея")]')
    VERTICAL_VIDEO_TITLE = (By.XPATH, '//span[contains(text(),"Вертикальное видео")]')
    VERTICAL_VIDEO_VALUE = (
        By.XPATH,
        '//ul[contains(@class,"video-table video-table_orientation_portrait application-published-data__promo")]',
    )
    HORIZONTAL_VIDEO_TITLE = (By.XPATH, '//span[contains(text(),"Горизонтальное видео")]')
    HORIZONTAL_VIDEO_VALUE = (
        By.XPATH,
        '//ul[contains(@class,"video-table video-table_orientation_landscape application-published-data__promo")]',
    )
    GIF_TITLE = (By.XPATH, '//span[contains(text(),"Gif-изображение")]')
    GIF_VALUE = (By.CLASS_NAME, 'application-published-data__gif')
    SCREENSHOTS_TITLE = (By.XPATH, '//h4[contains(text(),"Скриншоты")]')
    MOBILE_TAB = (By.XPATH, '//button[contains(@data-qa,"mobile")]')
    DESKTOP_TAB = (By.XPATH, '//button[contains(@data-qa,"desktop")]')
    SCREENSHOTS_VALUE = (By.XPATH, '//h4[contains(text(), "Скриншоты")]/..//div[@class="description-property__value"]')
    GENERAL_TITLE = (By.XPATH, '//h3[contains(text(),"Общее")]')
    PLATFORM = (By.XPATH, '//span[contains(text(),"Поддерживаемые платформы")]')
    PLATFORM_VALUE = (By.XPATH, '//span[contains(text(),"Android(Остальное), Android(Яндекс Браузер)")]')
    ORIENTATION = (By.XPATH, '//span[contains(text(),"Ориентация")]')
    ORIENTATION_VALUE = (By.XPATH, '//span[contains(text(),"Альбомная")]')
    AGE = (By.XPATH, '//span[contains(text(),"Возрастной рейтинг")]')
    AGE_VALUE = (By.XPATH, '//span[contains(text(),"0+")]')
    AUTHORIZATION_OBJECT = (
        By.XPATH,
        '//span[contains(text(),"Игра поддерживает авторизацию")]',
    )
    AUTHORIZATION_VALUE = (
        By.XPATH,
        '//span[contains(text(),"Игра поддерживает авторизацию")]/following-sibling::span',
    )
    CLOUD = (By.XPATH, '//a[contains(@href, "sdk/sdk-player")]/..')
    LAST_MODIFICATION = (By.XPATH, '//span[contains(text(),"Последнее изменение")]')
    FIRST_MODIFICATION = (By.XPATH, '//span[contains(text(),"Дата первой публикации")]')
    BUTTON_DELETE = (By.XPATH, '//span[contains(text(),"Удалить")]')


class AdminDraftPageApplicationPanelLocators(object):
    APPLICATION_PANEL_TAB = (By.CSS_SELECTOR, '[data-qa="application-panel"]')
    PAGE = (By.CSS_SELECTOR, '.application-info')
    HINT = (By.XPATH, '//div[contains(@class, "rating")]//*[contains(@class, "g-icon")]')
    HINT_CONTENT = (By.CLASS_NAME, 'g-tooltip')
    HINTS = (By.CSS_SELECTOR, '.application-panel__content .g-icon')
    WIDGET = (By.CLASS_NAME, 'application-widgets__subtitle-name')
    STATUS = (By.CLASS_NAME, 'application-panel__status_type_published')
    APPLICATION_ALERTS = (By.CSS_SELECTOR, '.application-alerts')
    APPLICATION_ALERTS_BUTTON = (By.XPATH, '//span[contains(text(), "Как подключить")]')
    WIDGET_PLAY_TIME = (By.XPATH, '//span[contains(text(),"Время играния")]')
    WIDGET_PLAYERS = (By.XPATH, '//span[contains(text(),"Игроки")]')
    WIDGET_PLAY_TIME_PER_PLAYER = (By.XPATH, '//span[contains(text(),"Время играния на\u00a0игрока")]')
    WIDGET_GAME_READY_API = (By.XPATH, '//span[contains(text(), "Game Ready, сек")]')
    WIDGET_GAME_READY_API_CONTENT = (By.CLASS_NAME, 'application-widgets__subtitle-content')
    PIE_CHART_DISTRIBUTION_OF_PLAYERS_BY_COUNTRY = (
        By.XPATH,
        '//span[contains(text(), "Распределение игроков по странам")]',
    )
    PIE_CHART_DISTRIBUTION_OF_PLAYERS_BY_PLATFORMS = (
        By.XPATH,
        '//span[contains(text(), "Распределение игроков по платформам")]',
    )


class AdminDraftPageUploadFiles(object):
    ARCHIVE_ATTACH_CONTROL = (By.XPATH, '//input[contains(@name, "sources")]')
    BUTTON_DOWNLOAD_ARCHIVE = (By.XPATH, '//span[contains(text(), "Скачать архив")]')
    MOBILE_ADD_SCREENSHOTS_ATTACH_CONTROL = (
        By.XPATH,
        '//input[contains(@name, "screenshots-mobile")]',
    )
    BUTTON_SAVE = (By.XPATH, '//span[contains(text(), "Сохранить")]')
    ICON_BUTTON_ATTACH_CONTROL = (By.XPATH, '//input[contains(@name, "icon")]')
    COVER_BUTTON_ATTACH_CONTROL = (By.XPATH, '//input[contains(@name, "cover")]')
    DESKTOP_ADD_SCREENSHOTS_ATTACH_CONTROL = (By.XPATH, '//input[contains(@name, "screenshots-desktop")]')
    PORTRAIT_VIDEO_BUTTON_ATTACH_CONTROL = (By.XPATH, '//input[contains(@name, "video-common-promo-vertical")]')
    VIDEO_PLACEHOLDER = (By.CLASS_NAME, 'form-attach__no-video')
    GIF_BUTTON_ATTACH_CONTROL = (By.XPATH, '//input[contains(@name, "gif-common-promo")]')
    INSTRUCTIONS_SELECT_DESKTOP = (By.XPATH, '//span[contains(text(),"Десктопные")]')
    INSTRUCTIONS_SELECT = (
        By.XPATH,
        '//div[@data-testid="screenshotsPlatform"]//button[@data-qa="instructions"]',
    )
    INPUT_NAME = (By.XPATH, '//input[contains(@name, "title")]')
    THROBBER = (By.CLASS_NAME, 'g-spin__inner')
    LOAD_INDICATOR = (By.XPATH, '//div[contains(text(), "Файл загружен")]')
    LOAD_INDICATOR_FILE_VERIFIED = (By.XPATH, '//div[contains(text(), "Файл проверен")]')
    ATTACH_SCREENSHOT = (By.CLASS_NAME, 'form-attach__image-wrap_multiple')
    REORDER_BUTTON = (By.CLASS_NAME, 'form-attach__reorder-button')
    CROSS_BUTTON = (By.CLASS_NAME, 'form-attach__close')
    ATTACH_ICON_AND_COVER = (By.XPATH, '//img[contains(@src, "https://avatars.mdst.yandex.net/get-games")]')
    AD_VIDEO_BUTTON_ATTACH_CONTROL = (By.XPATH, '//input[contains(@name, "ad-videos")]')
    BUTTON_OPEN_DRAFT_WITH_DEBUG = (By.XPATH, '//a[contains(text(), "Открыть черновик с debug-панелью")]')
    BUTTON_OPEN_DRAFT = (By.XPATH, '//a[contains(text(), "Открыть черновик")]')


class AdminDraftPagePublishedDraftLocators(object):
    CREATE_DRAFT_BUTTON = (By.XPATH, '//span[contains(text(), "Создать черновик")]')
    SEND_TO_MODERATION_BUTTON = (By.XPATH, '//span[contains(text(), "Отправить")]')
    SKIP_CHECKS_BUTTON = (By.XPATH, '//span[contains(text(), "Пропустить проверки")]')
    ACCEPT_BUTTON = (By.XPATH, '//span[contains(text(), "Принять")]')
    PUBLISH_BUTTON = (By.XPATH, '//span[contains(text(), "Опубликовать")]')


class AdminDraftPageModalWindowLocators(object):
    BUTTON_OK = (By.XPATH, '//span[contains(text(), "OK")]')


class AdminDraftPagePromoCampaignLocators(object):
    DIRECT_TAB = (By.CSS_SELECTOR, '[data-qa="direct"]')
    DIRECT_PROMO_BLOCK = (By.CSS_SELECTOR, '[class |= PromoTab-module__block]')
    INPUT_TITLE = (By.XPATH, '//span[contains(text(), "Недельный бюджет")]')
    INPUT = (By.CSS_SELECTOR, '[name="weekly_spend_limit"]')
    TEXT_WITH_RECOMMENDATION = (By.CLASS_NAME, 'direct-campaign-edit__tip')
    PLATFORMS = (By.XPATH, '//span[contains(text(), "Платформы")]')
    PLATFORMS_ANDROID = (By.XPATH, '//span[contains(text(), "Android")]')
    PLATFORMS_IOS = (By.XPATH, '//span[contains(text(), "iOS")]')
    PLATFORMS_DESKTOP = (By.XPATH, '//span[contains(text(), "Desktop")]')
    DISABLE_CREATE_BUTTON = (By.XPATH, '//div[contains(@class, "direct-campaign-edit__submit-button")]')
    CREATE_BUTTON = (By.XPATH, '//button[contains(@type, "submit")]')
    ERROR = (By.CLASS_NAME, 'direct-campaign-edit__error-item')
    DIRECT_CAMPAIGN_REFRESH_BALANCE = (By.XPATH, '//button[contains(@title, "Обновить")]')
    DIRECT_CAMPAIGN_TOP_UP_BALANCE = (By.XPATH, '//span[contains(text(), "Пополнить")]')
    DIRECT_CAMPAIGN_BALANCE = (By.CLASS_NAME, 'direct-account-balance')
    LEGAL_MESSAGE = (By.XPATH, '//a[contains(@class, "legalNote-module")]')
    DIRECT_CAMPAIGN = (By.CSS_SELECTOR, '.direct-campaign')
    DIRECT_CAMPAIGN_STATUS_ACTIVE = (By.XPATH, '//div[contains(text(), "Активна")]')
    STOP_BUTTON = (By.XPATH, '//span[contains(text(), "Остановить")]')
    DIRECT_CAMPAIGN_STATUS_STOPPED = (By.XPATH, '//div[contains(text(), "Остановлена")]')
    CHANGE_BUTTON = (By.XPATH, '//span[contains(text(), "Изменить")]')
    SAVE_BUTTON = (By.CSS_SELECTOR, '[data-qa="campaign-save-button"]')
    LAUNCH_BUTTON = (By.XPATH, '//span[contains(text(), "Запустить")]')
    CANCEL_BUTTON = (By.XPATH, '//span[contains(text(), "Отмена")]')
    DELETE_PROMO_BUTTON = (By.XPATH, '//span[contains(text(), "Удалить")]')
    CONTENT = (By.CLASS_NAME, 'PromoTab-module__wrap--B_CnP')
    CHART_PLAYERS = (By.CLASS_NAME, 'chartkit__container')
    CHART_FILTERS = (
        By.XPATH,
        '//button[contains(@class, "g-select")]',
    )
    CHARTS_TAB = (By.XPATH, '//div[contains(text(), "Метрики")]')


class AdminDraftPageFrameLocators(object):
    FRAME = (By.CLASS_NAME, 'application-varioqub__frame')


class AdminDraftPageGameTranslationLocators(object):
    GAME_TRANSLATION_CONTENT = (By.CLASS_NAME, 'application-game-translation')


class AdminDraftPagePlatformsForDevLocators(object):
    PLATFORM_BUTTON = (
        By.XPATH,
        '//div[contains(@data-testid,"platformsFeature")]/..//div[contains(@class,"g-select")]',
    )
    PLATFORM_ALL_BUTTON = (By.XPATH, '//div[contains(@data-qa, "list-active-item")]')
    DESKTOP = (By.XPATH, '//input[contains(@value,"desktop")]')
    MOBILE = (By.XPATH, '//input[contains(@value,"touchphone.all")]')
    ANDROID = (By.XPATH, '//input[contains(@value,"android")]')
    IOS = (By.XPATH, '//input[contains(@value,"ios")]')
    TV = (By.XPATH, '//input[contains(@value,"tv")]')


class AdminDraftPageABExperimentLaunch(object):
    THROBBER = (By.CLASS_NAME, 'g-spin')
    ICON_BUTTON_ATTACH_CONTROL = (By.XPATH, '//div[contains(@class, "media_icons")]//input')
    COVER_BUTTON_ATTACH_CONTROL = (By.XPATH, '//div[contains(@class, "media_covers")]//input')
    BACK_BUTTON = (By.CLASS_NAME, 'application-abt__backward')
    RUSSIAN_DRAFT_TITLE = (By.XPATH, '//span[contains(text(), "Русский")]')
    ENGLISH_DRAFT_TITLE = (By.XPATH, '//span[contains(text(), "Английский")]')
    SWITCH_ON = (By.CLASS_NAME, 'g-switch_checked')
    SEND_TO_MODERATION_BUTTON = (By.XPATH, '//span[contains(text(), "Отправить на модерацию")]')
    CANCEL_MODERATION_BUTTON = (By.XPATH, '//span[contains(text(), "Отозвать с модерации")]')
    STOP_BUTTON = (By.XPATH, '//span[contains(text(), "Остановить")]')
    CLOSE_BUTTON = (By.XPATH, '//span[contains(text(), "Закрыть заявку")]')
    STATUS_TITLE_CREATE = (By.XPATH, '//span[contains(text(), "Создание")]')
    STATUS_TITLE_MODERATION = (By.XPATH, '//span[contains(text(), "Модерация")]')
    STATUS_TITLE_LAUNCHED = (By.XPATH, '//span[contains(text(), "Запущен")]')
    STATUS_TITLE_STOPPED = (By.XPATH, '//span[contains(text(), "Остановлен")]')
    ACCEPT_CHECKS_BUTTON = (By.XPATH, '//span[contains(text(), "Пропустить проверки")]')
    ACCEPT_BUTTON = (By.XPATH, '//span[contains(text(), "Принять")]')
    ACCEPT_EXPERIMENT_BUTTON = (By.XPATH, '//span[contains(text(), "Принять эксперимент")]')
    ALERT = (By.XPATH, '//span[contains(text(), "Обновления появятся в каталоге через несколько минут")]')
    BUTTON_OK = (By.XPATH, '//span[contains(text(), "ОК")]')
    ABT_DESCRIPTION = (By.CLASS_NAME, 'g-text_variant_body-2')
    ABT_WIDGETS = (By.CLASS_NAME, 'application-abt__exp')
    ABT_BUTTON = (By.CLASS_NAME, 'g-button_width_max')
    ABT_CONTENT = (By.CSS_SELECTOR, '.tabs__content .application-abt_state_none')
    DEV_ACCOUNT_APPLICATION_DRAFT_PAGE_AB = (By.CSS_SELECTOR, '[data-qa="application-abt"]')


class AdminEuroOfferLocators(object):
    OFFER_ALERT = (By.CLASS_NAME, 'oferta-alert')
    CHECKBOX = (By.XPATH, '//div[contains(@class, "oferta-alert")]//input[@type="checkbox"]')
    OFFER_BUTTON_ACCEPT = (
        By.XPATH,
        '//button[contains(@class,"g-button")]/..//span[contains(text(),"Принять")]',
    )


class AdminApplicationsPageLocators(object):
    APPLICATIONS_LIST = (By.CLASS_NAME, 'applications-list')
    SEARCH_INPUT = (By.CLASS_NAME, 'applications-list__filter-input')
    APPLICATIONS = (By.CLASS_NAME, 'applications-list-item__table_hover-text_title')
    THROBBER = (By.CLASS_NAME, 'g-loader_size_l')
    SELECT_ADMIN = (
        By.XPATH,
        '//span[contains(text(),"Статус")]/..//button[contains(@class,"applications-list__filter-select_multi")]',
    )
    FILTER_BUTTON_ADMIN = (
        By.XPATH,
        '//span[contains(text(),"Статус")]/..//div[contains(@class,"applications-list__select-row")]',
    )
    STATUS = (
        By.XPATH,
        '//a[contains(@class,"applications-list-item__table_app_link")]/..//div[contains(@class,"yc-label__content")]',
    )
    SELECT_DEV = (
        By.XPATH,
        '//span[contains(text(),"Черновик")]/..//button[contains(@class,"applications-list__filter-select_multi")]',
    )
    FILTER_BUTTON_DEV = (By.XPATH, '//span[contains(text(),"Черновик")]/..//div[contains(text(),"Отклонен")]')
    MENU_BUTTON = (By.CSS_SELECTOR, 'div.g-dropdown-menu__switcher-wrapper.applications-list__filter-block')
    HIDE_DRAFTS_CHECKBOX = (
        By.XPATH,
        '//div[contains(@class,"g-menu__item-content")]/..//input[contains(@class,"g-checkbox__control")]',
    )


class AdminFlagsTabLocators(object):
    FLAGS_TAB = (By.XPATH, '//button[contains(@data-qa,"flags")]')
    CREATE_BUTTON = (By.XPATH, '//span[contains(@title,"Добавить флаг")]')
    CONTINUE_BUTTON = (By.XPATH, '//span[contains(@title,"Продолжить")]')
    INPUT_NAME = (By.XPATH, '//input[contains(@placeholder,"FLAG")]')
    INPUT_VALUE = (By.XPATH, '//input[contains(@placeholder,"Укажите значение")]')
    SAVE_BUTTON = (By.XPATH, '//span[contains(@title,"Сохранить")]')
    RESULT = (By.XPATH, '//div[contains(@class,"remote-config__name")]')
    CONFIG_PUBLISH_BUTTON = (By.XPATH, '//span[contains(@title,"Опубликовать конфиг")]')
    PUBLISH_BUTTON = (By.XPATH, '//div[contains(@class,"prompt_type_big")]/..//span[contains(@title,"Опубликовать")]')
    DROPDOWN_BUTTON = (
        By.CSS_SELECTOR,
        'td.remote-config__cell_type_actions div.button__content',
    )
    REMOVE_FLAG = (By.XPATH, '//div[contains(text(),"Удалить флаг")]')
    REMOVE_BUTTON = (By.XPATH, '//span[contains(@title,"Удалить")]')
    THROBBER = (By.CLASS_NAME, 'spinner_visible')


class AdminExperimentsTabLocators(object):
    EXPERIMENTS_TAB = (By.XPATH, '//button[contains(@data-qa,"experiments")]')
    PANEL = (By.CLASS_NAME, 'screen-layout__main-panel')
    TITLE = (By.CLASS_NAME, 'screen-layout__title-navigation')
    INPUT_TITLE = (By.XPATH, '//input[contains(@name, "title")]')
    RIGHT_PANEL = (By.CLASS_NAME, 'form__right-panel-item')
    INPUT_KEY = (By.XPATH, '//input[contains(@placeholder,"Key")]')
    INPUT_VALUE = (By.XPATH, '//input[contains(@placeholder,"Value")]')
    CREATE_EXP_BUTTON = (By.XPATH, '//button[contains(@id,"list-create-button")]')
    SAVE_BUTTON = (By.XPATH, '//button[contains(@id,"form-save-and-launch-button")]')
    LAUNCH_BUTTON = (By.XPATH, '//span[contains(text(),"Запустить")]')
    EXPERIMENT = (By.CLASS_NAME, 'list-screen__experiment-cell')


class AdminPaginationLocators(object):
    PAGINATION = (By.CLASS_NAME, 'g-pagination')
    BACK_BUTTON = (By.XPATH, '//button[contains(@title,"Первая")]')
    NEXT_BUTTON = (By.XPATH, '//button[contains(@title,"Следующая")]')
    SELECTED_BUTTON = (
        By.XPATH,
        '//button[contains(@class,"g-button_selected")]',
    )


class AdminMetricsLocators(object):
    METRICS_FALLBACK = (
        By.XPATH,
        '//div[@class="application-metrics"]/div[@class="application-metrics__fallback"]',
    )
    METRICS_TAB = (By.XPATH, '//button[contains(@data-qa,"metrics")]')
    METRICS_PAGE = (By.CLASS_NAME, 'tabs__tab_metrics')
    CONTENT = (By.CLASS_NAME, 'metric-tab__category-content')
    CHARTS_CONTAINER = (By.CLASS_NAME, 'chartkit__island')
    TOOLTIP = (By.CSS_SELECTOR, '.metric-tab__category-content .g-icon')
    PRODUCT_METRICS_TAB = (By.XPATH, '//div[contains(@title,"Продуктовые метрики")]')
    MONETIZATION_METRICS_TAB = (By.XPATH, '//div[contains(@title,"Метрики монетизации")]')
    TECHNICAL_METRICS_TAB = (By.XPATH, '//div[contains(@title,"Технические метрики")]')
    SWITCH_ON = (By.CLASS_NAME, 'g-switch_checked')
    SWITCH_OFF = (By.CLASS_NAME, 'g-switch_size_m')
    SELECTOR = (By.CLASS_NAME, 'g-select-control__button_pin_round-round')
    LEGEND = (By.CLASS_NAME, 'highcharts-legend-box')
    HIGHCHARTS_CONTAINER = (By.CLASS_NAME, 'highcharts-background')
    SELECTED_POPUP = (By.CLASS_NAME, 'ya-chat-popup-ui')
    DESKTOP_PLATFORM = (By.XPATH, '//span[contains(text(),"desktop")]')
    CHARTKIT_LOADER = (By.CSS_SELECTOR, '.g-loader')
    THROBBER = (By.CLASS_NAME, 'g-spin')


class AdminAILocators(object):
    AI_TAB = (By.XPATH, '//button[contains(@data-qa,"generated-content")]')
    AI_DESCRIPTION = (By.CLASS_NAME, 'content-generation__description')


class AdminDistributionTabLocators(object):
    DISTRIBUTION_TAB = (By.XPATH, '//button[contains(@data-qa,"distribution")]')
    DISTRIBUTION_CONTENT = (By.CLASS_NAME, 'application-distribution-form')


class AdminScopesLocators(object):
    ACCESS_ERROR = (By.XPATH, '//div[contains(text(),"Доступ запрещен")]')


class AdminLinkedAccountsLocators(object):
    LINKEDACCOUNTS_TITLE = (By.XPATH, '//h1[contains(text(), "Пользователи и\u00a0доступ")]')
    LINKEDACCOUNTS_BUTTON = (By.XPATH, '//div[contains(@class, "linked-accounts__header")]/button')
    LINKEDACCOUNTS_TABLE = (By.CLASS_NAME, 'linked-accounts__table')


class AdminDraftPageBuildExpLaunch(object):
    BUILD_EXP_TAB = (By.CSS_SELECTOR, '[data-qa="build-exp"]')
    MAIN_PAGE_CONTENT = (By.CSS_SELECTOR, '.tabs__content .tabs__tab_build-exp')
    MAIN_PAGE_LANDING = (By.CLASS_NAME, 'island_view_landing')
    SUBMIT_REQUEST_TO_MODERATION_BUTTON = (By.XPATH, '//span[contains(text(), "Отправить")]')
    SUBMIT_REQUEST_BUTTON = (By.XPATH, '//span[contains(text(), "Отправить заявку")]')
    SELECT_FILE_BUTTON = (By.XPATH, '//button[contains(@theme, "upload")]')
    ALERT = (By.CLASS_NAME, 'application-alerts')
    EXPERIMENT_NAME = (By.CSS_SELECTOR, '[id="experiment_name"]')
    EXPERIMENT_DESCRIPTION = (By.CSS_SELECTOR, '[id="experiment_description"]')
    PREPARE_STATE = (By.XPATH, '//span[contains(text(), "Подготовка")]')
    MODERATION_STATE = (By.XPATH, '//span[contains(text(), "Модерация")]')
    LAUNCH_STATE = (By.XPATH, '//span[contains(text(), "Запуск")]')
    RESULTS_STATE = (By.XPATH, '//span[contains(text(), "Итоги")]')
    SELECT_FILE_INPUT = (By.CSS_SELECTOR, 'input[type="file"]')
    SUCCESS_NOTIFICATION = (By.CLASS_NAME, 'g-toast_theme_success')
    SUCCESS_MESSAGE = (By.XPATH, '//span[contains(text(), "Файл загружен")]')
    APPLICATION_ALERT = (By.CSS_SELECTOR, '.g-box .application-alerts')
    SUCCESS_ALERT = (By.XPATH, '//span[contains(text(), "Версия прошла проверку")]')
    DELETE_REQUEST_BUTTON = (By.XPATH, '//span[contains(text(), "Удалить заявку")]')
    MODERATION_ALERT = (By.XPATH, '//span[contains(text(), "Версия на\u00a0модерации")]')
    CANCEL_REQUEST_BUTTON = (By.XPATH, '//span[contains(text(), "Отозвать заявку")]')
    OLD_VERSION_ALERT = (By.XPATH, '//span[contains(text(), "Вы\u00a0оставили старую версию")]')
    PREVIEW_LINK = (By.CLASS_NAME, 'g-link_visitable')


class NewProfilePageLocators(object):
    PUBLIC_PROFILE_TAB = (By.CSS_SELECTOR, '[data-qa="public-profile"]')
    LEGAL_PROFILE_TAB = (By.CSS_SELECTOR, '[data-qa="legal-profile"]')
    DETAILS_TAB = (By.CSS_SELECTOR, '[data-qa="details"]')
    USER_AND_ACCESS_TAB = (By.CSS_SELECTOR, '[data-qa="user-and-access"]')
    DOCUMENTS_TAB = (By.CSS_SELECTOR, '[data-qa="documents"]')
    LEGAL_PROFILE_TAB_TITLE = (By.CSS_SELECTOR, 'span.g-text.g-text_variant_header-1')
    DETAILS_TAB_CONTENT = (By.CSS_SELECTOR, '.tabs__tab_selected.tabs__tab_details')
    USER_AND_ACCESS_TAB_CONTENT = (By.CSS_SELECTOR, '.tabs__tab_selected.tabs__tab_user-and-access')
    DOCUMENTS_TAB_CONTENT = (By.CSS_SELECTOR, '.tabs__tab_selected.tabs__tab_documents')


class NewProfileDocumentsTabLocators(object):
    AGREEMENT_TAB = (By.XPATH, '//div[contains(text(), "Договор")]')
    FINANCIAL_DOCUMENTS_TAB = (By.XPATH, '//div[contains(text(), "Финансовые документы")]')
    SUCCESS_STATE = (By.CLASS_NAME, 'g-label_theme_success')
    AGREEMENT_MODULE = (By.CSS_SELECTOR, 'div[class*="Agreement-module__table"]')
    NUMBER_OF_AGREEMENT = (By.CLASS_NAME, 'g-text_variant_header-2')
