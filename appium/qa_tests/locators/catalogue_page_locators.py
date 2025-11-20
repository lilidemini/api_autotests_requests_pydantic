from selenium.webdriver.common.by import By


class CataloguePageLocators:
    """A class for all locators on catalogue page"""

    HEADER = (By.CSS_SELECTOR, '*[data-testid="Header"]')
    SEARCH_ICON = (By.XPATH, '//*[contains(@class, "search")]/span[contains(@class, "Icon")]')
    SEARCH_INPUT = (By.CSS_SELECTOR, '*[data-testid="SearchTextInput"]')
    SEARCH_INPUT_BEFORE_CLICK = (By.CSS_SELECTOR, '*[data-testid="OpenSearch"]')
    SEARCH_INPUT_AFTER_CLICK = (By.CSS_SELECTOR, '.page__content *[data-testid="SearchTextInput"]')
    SEARCH_BUTTON = (By.CSS_SELECTOR, '*[data-testid="SearchButton"]')
    CROSS_BUTTON = (By.CSS_SELECTOR, '*[data-testid="SearchClearIcon"]')
    HEADER_USER_PIC = (By.CLASS_NAME, 'user-account-pic')
    HEADER_USER_PIC_WITH_PLUS = (By.CLASS_NAME, 'user-account-pic_plus')
    PORTAL_CURRENCY = (By.CLASS_NAME, 'portal-currency')
    PORTAL_CURRENCY_WRAPPER = (By.CLASS_NAME, 'balance__portal-currency-wrapper')
    MY_GAMES_BUTTON = (By.CSS_SELECTOR, '*[data-testid=RecentGamesCompact-Button]')
    FEED = (By.CLASS_NAME, 'feed')

    DESKTOP_MAIN_SECTION = (By.CSS_SELECTOR, '.page__right')
    TOUCH_MAIN_SECTION = (By.CSS_SELECTOR, '.page__content')

    FEED_BLOCK_UNIVERSAL = (
        By.XPATH,
        '//div[contains(@class, "-width")]/div[contains(@class, "eed")]',
    )  # под все блоки, включая разную рекламу, мобильные и десктоп
    FEED_BLOCK_SUGGESTED = (By.CSS_SELECTOR, '*[data-testid=feed_block_suggested]')
    FEED_BLOCK_CATEGORIZED = (By.CSS_SELECTOR, '*[data-testid=feed_block_categorized]')
    FEED_GROUP = (By.CLASS_NAME, 'adaptive-width')
    FEED_GROUP_NUMBERED = (By.XPATH, '//div[@class="adaptive-width"][{}]')
    FEED_GROUP_NUMBERED_MOBILE = (By.XPATH, '//div[{}]/div[contains(@class, "feed_block_suggested")]')
    FEED_GROUP_NUMBERED_TOUCH = (By.XPATH, '//div[@class="fixed-tablet-width"][{}]')
    FEED_SECTION_NAME = (By.CSS_SELECTOR, 'h2 .section-header__text')
    FEED_RECOMMENDED_SECTION_NAME = (By.CSS_SELECTOR, 'h3 .section-header__text')
    FEED_SECTION_NAME_WOUT_H2 = (By.CSS_SELECTOR, '.section-header__text')  # для промо страницы
    FEED_SECTION_CATEGORIZED_TITLE = (By.XPATH, '//a[contains(@class, "section-header__category-link default-link")]')
    FEED_CATEGORY_HEADER_TITLE = (By.CLASS_NAME, 'feed-with-header__title')
    FEED_UPDATE_BUTTON_BY_TEXT = (By.XPATH, '//span[contains(text(),"{}")]')
    FEED_UPDATE_BUTTON = (By.CSS_SELECTOR, '.feed__loader button')

    FEED_BLOCK_SHORTS = (By.CSS_SELECTOR, '*[data-testid=feed_block_shorts]')

    TRANSITION_CONTROL = (By.CLASS_NAME, 'tab-transition-card')
    TRANSITION_BUTTON_RIGHT = (By.CSS_SELECTOR, '*[data-testid="HorizontalContainerButton-Right"]')
    TRANSITION_BUTTON_LEFT = (By.CSS_SELECTOR, '*[data-testid="HorizontalContainerButton-Left"]')
    TRANSITION_CARD_TEXT = (By.CLASS_NAME, 'tab-transition-card__text')

    PLAYED_FEED = (By.CLASS_NAME, 'played-feed')
    PLAYED_GAME = (By.CLASS_NAME, 'played-games__card')
    PLAYED_GAME_HEADER = (By.CLASS_NAME, 'played-feed__header')
    PLAYED_GAME_ARROW = (
        By.CSS_SELECTOR,
        '.played-games [data-testid="HorizontalContainerButton-{}"]',
    )

    HEADER_GAME_CARD = (By.CSS_SELECTOR, '*[data-testid*=RecentGamesCompact] *[data-testid*=GameCard]')

    GAME_CARD = (By.CLASS_NAME, 'game-card')
    GAME_CARD_GRAPHIC_URL = (By.CSS_SELECTOR, '.game-card__graphic a')
    GAME_CARD_BY_TITLE = (By.XPATH, '//*[@title="{}"]/ancestor::div[contains(@class, "game-card")]')
    GAME_CARD_BY_APP_ID = (By.CSS_SELECTOR, 'li [data-testid="GameCard-{}"]')
    GAME_CARD_INFO = (By.CLASS_NAME, 'game-card__game-info')
    GAME_CARD_DESCRIPTION = (By.CSS_SELECTOR, '.game-card__description a')
    GAME_CARD_DESCRIPTION_FEED = (By.CSS_SELECTOR, 'li .game-card__description a')
    GAME_CARD_GRAPHIC_FEED = (By.CSS_SELECTOR, 'li .game-card__graphic a')
    GAME_CARD_BADGE_BASIC = (By.XPATH, '//div[contains(@class, "badge-critical-module__badge")]')
    GAME_CARD_BADGE = (By.XPATH, '//div[contains(@class, "badge-critical-module__badge")][@title="{}"]')
    GAME_CARD_QUALITY_BADGE = (By.CLASS_NAME, 'game-badges__game-quality-badge')
    GAME_CARD_QUALITY_VALUE_HIGH_BADGE = (By.CLASS_NAME, 'game-quality-score__value_high')
    GAME_CARD_QUALITY_VALUE_LOW_BADGE = (
        By.XPATH,
        '//*[contains(@class, "game-quality-score__value")][not(contains(@class, "high"))]',
    )
    GAME_CARD_QUALITY_VALUE_LOW_BADGE_MOBILE = (
        By.XPATH,
        '//*[contains(@class, "game-quality-score__value") and not(contains(@class, "high")) and not(ancestor::*[contains(@class,"categorized-grid_wide")])]',
    )
    GAME_CARD_AGE_BADGE = (By.CLASS_NAME, 'game-badges__age-rating-badge')
    GAME_CARD_POPULARITY_BADGE = (By.CLASS_NAME, 'popularity-badge')
    GAME_CARD_POPULARITY_BADGE_RATING = (By.CLASS_NAME, 'popularity-badge__rating')
    GAME_CARD_TITLE = (By.CLASS_NAME, 'game-card__title')
    GAME_CARD_DEVELOPER = (By.CLASS_NAME, 'game-card__developer')
    GAME_CARD_RECOMENDED = (By.CLASS_NAME, 'game-card_size_adaptive_recommended_new')
    GAME_CARD_RECOMENDED_MOBILE = (By.CLASS_NAME, 'game-card_type_suggested')
    GAME_CARD_RECOMENDED_TITLE = (By.CLASS_NAME, 'game-card__title')
    GAME_CARD_RECOMMENDED_LIST = (By.CLASS_NAME, 'grid-list')
    GAME_CARD_WITH_PROMO_BADGE = (By.XPATH, '//div[contains(@class, "hasIcon")]/../..')
    GAME_CARD_CASINO_DISCLAIMER = (
        By.XPATH,
        '//div[contains(@class, "game-features__item_fullWidthMobile")]/div[contains(@class, "value")]',
    )
    GAME_CARD_IMAGE = (By.CSS_SELECTOR, '.game-card img[class*=game-image]')

    PAGE_DESCRIPTION = (By.CLASS_NAME, 'page-description')
    PAGE_DESCRIPTION_TITLE = (By.CLASS_NAME, 'page-description__title')
    PAGE_DESCRIPTION_SUBTITLE = (By.CLASS_NAME, 'page-description__subtitle-1')
    PAGE_DESCRIPTION_TEXT = (By.CLASS_NAME, 'page-description__description')
    PAGE_DESCRIPTION_TOP_RATED_GAME_LINK = (
        By.XPATH,
        '//a[contains(@href, "/games/app/")][contains(@class, "games-link")]',
    )

    PROMO_CARD = (By.CLASS_NAME, 'promo-card__promo')
    YOUR_GAME_CARD = (By.CLASS_NAME, 'played-games__card')
    YOUR_GAMES_NEEDED_GAME_CARD = (By.XPATH, '//div[contains(@class, "played-games")]/div[@data-testid="GameCard-{}"]')
    YOUR_GAMES_NEEDED_GAME_CARD_TITLE = (
        By.XPATH,
        '//img[@title="{}"]/ancestor::*[contains(@class, "played-games")]',
    )
    YOUR_GAME_CARD_IMAGE = (By.CSS_SELECTOR, '.played-games__card .game-card__image')
    YOUR_GAME_CARD_HREF = (By.CLASS_NAME, 'played-games__card [href]')
    YOUR_GAME_DELETE_BUTTON = (By.XPATH, '//span[contains(@class,"Icon Icon_size_m")]')
    YOUR_GAME_CHANGE_AND_DONE_BUTTON_PER_LANG = (By.XPATH, '//span[text()="{}"]')
    YOUR_GAME_COMPACT = (By.CLASS_NAME, 'game-card_type_recent_games_compact')
    FEEDBACK_MODAL = (By.CLASS_NAME, 'feedback__dialog')
    FEEDBACK_MODAL_CONTENT = (By.CLASS_NAME, 'feedback__content')
    FEEDBACK_MODAL_IMAGE = (By.XPATH, '//div[contains(@class, "feedback__content")]//img[contains(@src, "avatar")]')
    FEEDBACK_MODAL_TITLE = (By.XPATH, '//h2[contains(@class, "feedback__title")]')

    SEO_PAGINATION = (By.CLASS_NAME, 'pagination')
    SEO_PAGINATION_HREF = (By.CSS_SELECTOR, '.pagination [href]')
    SEO_PAGINATION_PAGE = (By.XPATH, '//a[contains(@class, "pagination-button")]')
    SEO_PAGINATION_PAGE_2 = (By.XPATH, '//a[contains(@class, "pagination-button") and contains(text(), "2")]')
    SEO_INTER_LINKS = (By.CLASS_NAME, 'feed-seo-inter-links__box')
    SEO_INTER_LINK_CARD = (By.CLASS_NAME, 'feed_link')
    SEO_INTER_LINK_CARD_ICON_TAG = (By.CSS_SELECTOR, '.feed_link__content *[class*=Icon_type_tags]')
    SEO_INTER_LINK_CARD_ICON_CATEGORY = (By.CSS_SELECTOR, '.feed_link__content *[class*=Icon_type_category]')

    SEO_META_DESCRIPTION = (By.CSS_SELECTOR, 'meta[name="description"]')
    SEO_META_DESCRIPTION_OG = (By.CSS_SELECTOR, 'meta[property="og:description"]')
    SEO_META_TITLE = (By.CSS_SELECTOR, 'meta[property="og:title"]')
    SEO_TITLE = (By.CSS_SELECTOR, 'head title')

    CATEGORY_FOR_BABIES = (By.XPATH, '//span[contains(@data-name, "for_babies")]')
    CATEGORY_FOR_KIDS = (By.XPATH, '//span[contains(@data-name, "kids")]')
    CASINO_DISCLAIMER = (By.XPATH, '//div[contains(@class, "disclaimer") and contains(@class, "feed")]')
    ROBOT_CATALOGUE_H1_HEADER = (By.XPATH, '//h1//parent::div[contains(@class, "robot-header")]')

    GAME_EVENTS_BLOCK = (
        By.XPATH,
        '//div[contains(@class, "GameNewsContainer-critical-catalog-module__gameNewsContainer")]',
    )
    GAME_EVENTS_PLAY_BUTTON = (
        By.XPATH,
        '//button[contains(@class, "PromoButton-critical-catalog-module__promoButton")]',
    )


class PlayhopCataloguePageLocators(CataloguePageLocators):
    """A class for all locators on catalogue page"""

    TRANSITION_BUTTON_RIGHT = (By.CLASS_NAME, 'horizontal-container__control_side_right')
    TRANSITION_BUTTON_LEFT = (By.CLASS_NAME, 'horizontal-container__control_side_left')

    PAGE_DESCRIPTION_TOP_RATED_GAME_LINK = (By.CLASS_NAME, 'games-link')

    PROMO_BLOCK = (By.XPATH, '//div[contains(@class, "page__page promos-page")]')

    FEEDBACK_MODAL_IMAGE = (By.CLASS_NAME, 'feedback__image')

    BEST_GAMES_LINK = (By.CSS_SELECTOR, '[data-testid="link-best-games"]')


class HubTagPageLocators:
    """A class for all locators on hub tags page"""

    HEADER = (By.XPATH, '//h1[contains(@class, "section-header")]/span[contains(@class, "section-header")]')
    TITLE_TAG = (By.XPATH, '//title[text()="{}"]')
    DESCRIPTION_SEO = (By.XPATH, '//meta[@name="description"]')
    TAGS_LIST = (By.CSS_SELECTOR, '[data-testid="tags-page-list"]')


class CategoryHubPageLocators:
    """A class for all locators on category hub page"""

    CATEGORY_LIST = (By.XPATH, '//ul[contains(@class, "categories-page__columns")]')
    CATEGORIES = (By.CSS_SELECTOR, '.categories-page__columns .categories-links-list__list-item')
    SEO_HEADER = (By.XPATH, '//h1[@class="section-header__header"]/span')
    SEO_META_DESCRIPTION = (By.XPATH, '//meta[@name="description"]')


class NoAdsPopupLocators:
    NO_ADS_POPUP = (By.CLASS_NAME, 'no-ads-popup__content')
    NO_ADS_POPUP_TEXT = (By.CSS_SELECTOR, 'p.no-ads-popup__text')
    NO_ADS_POPUP_CLOSE = (By.CLASS_NAME, 'no-ads-popup__close-button')
