from selenium.webdriver.common.by import By


class RewardedVideoLocators:
    RV_INTERNATIONAL_FRAME = (
        By.XPATH,
        '//*[@data-testid="ingame-banner_rewarded_google"]/iframe[contains(@id, "google_ads_iframe")]',
    )
    RV_GOOGLE_ADV_ACCEPT_SOUND = (By.CSS_SELECTOR, '.rewardDialogueWrapper .rewardResumebutton')
    RV_GOOGLE_SOUND_CLOSE_BUTTON = (By.XPATH, '//img[contains(@src, "close")]')
    RV_GOOGLE_SOUND_CONTAINER = (By.XPATH, '//div[contains(@class, "rewardedAdUiAttributionContainer")]')
    RV_GOOGLE_SOUND_COUNTER = (By.XPATH, '//div[@class="videoAdUi"]//div[contains(text(), "Reward in")]')
    RV_GOOGLE_SOUND_COUNTER_RU = (
        By.XPATH,
        '//div[@class="videoAdUi"]//div[contains(text(), "Вы получите")]',
    )
    RV_GOOGLE_COUNTER_1212 = (By.ID, 'count-down-container')
    RV_GOOGLE_COUNTER_FULLSCREEN_1212 = (By.ID, 'count_down')
    RV_GOOGLE_FULLSCREEN_CLOSE_BUTTON = (By.ID, 'close_button_icon')
    RV_GOOGLE_CLOSE_BUTTON = (By.ID, 'dismiss-button-element')
    RV_GOOGLE_CLOSE_BUTTON_INACTIVE = (By.XPATH, '//div[(@id="close-button" and @class="disabled")]')

    RV_BUTTON_1212 = (By.CLASS_NAME, 'video3x3antiblock')
    RV_GIFT_BLOCKS_1212 = (By.CSS_SELECTOR, '.piece .anti-chunk')

    RV_AD_COUNTER = (By.XPATH, '//div[contains(text(), "До получения награды")]')
    RV_AD_COUNTER_UNITED = (By.CLASS_NAME, 'rewarded-counter__text')
    RV_AD_CLOSE_BUTTON = (By.XPATH, '//button[contains(@data-testid, "RewardedCounter-Button")]')
    RV_AD_CLOSE_BUTTON_MOCKED = (By.ID, 'close_button_icon')
    RV_PCODE_AD_COUNTER = (By.XPATH, '//div[contains(@data-fullscreen-element-name, "timeout")]')
    RV_PCODE_AD_CLOSE = (By.CSS_SELECTOR, '*[data-fullscreen-element-name="close-btn"]')
    RV_YANDEX_BANNER = (By.XPATH, '//div[@data-testid="ingame-banner_rewarded_yandex"]')
    RV_CLOSE = (By.XPATH, '//span[contains(@class, "close")][contains(@class, "rewarded")]')
    RV_MODAL_REWARDED = (By.XPATH, '//div[contains(@id, "yandex_rtb_rewarded")]')

    RV_ADSENSE_ADV = (By.CSS_SELECTOR, '[id="creative"]')
    RV_ADSENSE_ADV_MOCK = (By.CLASS_NAME, 'adsense-google-mock-reward_content')
    RV_ADSENSE_ADV_CLOSE_MOCK = (By.CLASS_NAME, 'adsense-google-mock-reward_closeButton')
    RV_ADSENSE_FRAME = (
        By.XPATH,
        '//ins[contains(@data-slotcar-rewarded, "true")]//iframe[contains(@id, ' '"aswift")]',
    )
    RV_ADSENSE_INNER_FRAME = (By.CSS_SELECTOR, 'iframe[id="ad_iframe"]')
    RV_ADSENSE_ADV_BUTTON = (By.CSS_SELECTOR, '[id="google-rewarded-video"] [class="learnMoreContainer"]')
    RV_ADSENSE_ADV_TEXT_BUTTON = (By.CSS_SELECTOR, '.text-button')


class InterstitialLocators:
    AD_LOADING_SPINNER = (By.XPATH, '//div[contains(@class, "FullscreenBlock")]//div[contains(@class, "spin-")]')
    MODAL_AD = (By.XPATH, '//div[contains(@class, "inner")]//div[contains(@id, "yandex_rtb")]')
    MODAL_AD_CROSS = (By.XPATH, '//span[contains(@class, "modal__close")]')
    MODAL_AD_CROSS_UNITED = (By.XPATH, '//div[contains(@class, "adv")]//span[contains(@class, "close")]')
    MODAL_AD_PCODE = (By.XPATH, '//div[@data-fullscreen-element-name="ad-content"]')
    MODAL_AD_QUESTION = (By.XPATH, '//a[contains(@href, "/surveys.yandex")]')
    MODAL_ADV = (By.CSS_SELECTOR, '.play-modal')
    MODAL_ADV_FULLSCREEN = (By.CSS_SELECTOR, '.play-modal_fullscreen')
    MODAL_ADV_IS_VISIBLE = (By.CSS_SELECTOR, '.play-modal_visible')
    MODAL_ADV_IS_BLURED = (By.CSS_SELECTOR, '.play-modal_with-blur')
    MODAL_ADV_YNDX = (By.CLASS_NAME, 'play-yandex-modal__wrap')

    FULLSCREEN_ADV_CLOSE_BUTTON = (By.CLASS_NAME, 'close-button_type_adv-fullscreen')
    FULLSCREEN_ADV_CLOSE_BUTTON_GOOGLE = (By.CSS_SELECTOR, '[data-testid="adv-fullscreen-closeButton"]')
    FULLSCREEN_ADV_PCODE_CLOSE = (By.XPATH, '//*[@data-fullscreen-element-name="close-btn"]/div')
    FULLSCREEN_ADV_CLOSE_BUTTON_GOOGLE_HIDDEN = (
        By.XPATH,
        '//*[contains(@class, "hidden")]//*[@data-testid="adv-fullscreen-closeButton"]',
    )
    FULLSCREEN_PREBID_FRAME = (By.CSS_SELECTOR, '[data-testid="interstitial-banner_google"]')
    FULLSCREEN_ADV_PLACEHOLDER = (
        By.XPATH,
        '//*[not(contains(@class, "hidden"))]/*[contains(@id, "fullscreenBlock_container")]',
    )
    ADSENSE_FULLSCREEN_ADV = (By.ID, 'fullscreenBlock_container_adsense_responsive')


class GoogleInstreamLocators:
    ADV_CONTAINER = (By.CSS_SELECTOR, '[data-testid="interstitial-slot_google-instream"]')
    INSTREAM_IFRAME = (By.XPATH, '//div[contains(@data-testid,"interstitial-slot_google-instream")]/iframe[1]')
    LEARN_MORE_BUTTON = (By.CLASS_NAME, 'learnMoreButton')
    COUNTDOWN_SKIP_BUTTON = (By.CSS_SELECTOR, '[aria-label="Skip Ad"]')
    COUNTDOWN_BUTTON_TEXT = (By.CLASS_NAME, 'videoAdUiPreSkipText')
    INSTREAM_ADV_GOOGLE = (By.CLASS_NAME, 'videoAdUiPlayPauseControl')
    INSTREAM_UNIVERSAL_ADV = (By.CLASS_NAME, 'enigma-watermark')


class GridAdvLocators:
    GRID_TILE_SKELETON = (By.XPATH, '//li[@data-testid="feed-grid-tile"]//div[contains(@class, "skeleton")]')
    GRID_ADV_ELEMENT = (By.XPATH, '//*[@data-testid="feed-grid-banner"]/div[1]')


class CatalogueAdvLocators:
    FEED_AD_GROUP = (By.CLASS_NAME, 'monetization')
    FEED_BLOCK_MONETIZATION = (By.CSS_SELECTOR, '*[data-testid=feed_block_monetization]')
    FEED_MONETIZATION_BLOCK_YANDEX_NEW = (
        By.XPATH,
        '//div[contains(@data-testid, "feed-banner_page") and contains(@data-testid, "yandex")]',
    )
    FEED_FIRST_MONETIZATION_BLOCK_YANDEX_NEW = (By.CSS_SELECTOR, '*[data-testid="feed-banner_page0_yandex"]')
    FEED_MONETIZATION_ITEM = (By.CSS_SELECTOR, '.monetization-group__item div')
    FEED_MONETIZATION_GPT = (By.CSS_SELECTOR, '.monetization_gpt div')
    FEED_MONETIZATION_DISTRIB_BLOCK = (
        By.XPATH,
        '//iframe[contains(@id, "google_ads_iframe")][contains(@id, "Catalog_Top")]',
    )
    FEED_MONETIZATION_MOCK_ADSENSE = (
        By.XPATH,
        '//div[contains(@class, "FeedAdvBlock")]/*[contains(@class, "google")]',
    )
    FEED_ADV_TOP_UNIVERSAL_BLOCK = (By.ID, 'google_ads_iframe_/6355419/Travel/Europe_0__container__')


class PopupAdvLocators:
    GPP_POPUP = (By.CLASS_NAME, 'fc-button-background')
    GPP_POPUP_DIALOG = (By.CLASS_NAME, 'fc-confirmation-dialog-container')
