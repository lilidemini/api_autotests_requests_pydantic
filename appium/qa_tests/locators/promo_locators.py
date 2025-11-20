from selenium.webdriver.common.by import By


class PromosPageLocators(object):
    """A class for all locators on promos page"""

    PROMO_CARD = (By.CLASS_NAME, 'promo-card')
    PROMO_CARD_IMAGE = (By.CLASS_NAME, 'promo-card__promo-img')
    PROMO_CARD_CONTENT = (By.CLASS_NAME, 'promo-card__content')
    # PROMO_CARD_GAME = (By.CLASS_NAME, 'promo-card__game')
    # PROMO_CARD_GAME_ICON = (By.CLASS_NAME, 'promo-card__game-icon')
    # PROMO_CARD_GAME_TITLE = (By.CLASS_NAME, 'promo-card__game-title')
    # PROMO_CARD_GAME_DEVELOPER = (By.CLASS_NAME, 'promo-card__game-developer')
    PROMO_CARD_PROMO_TITLE = (By.CLASS_NAME, 'promo-card__promo-title')
    PROMO_CARD_END_TIME = (By.CLASS_NAME, 'promo-card__end-time')
    PROMO_CARD_PROMO_DESCRIPTION = (By.CLASS_NAME, 'promo-card__promo-description')
    PROMO_CARD_BUTTON = (By.XPATH, '//div[contains(@class, "promo-card__footer")]/button')
    PROMO_CARD_URL = (By.CLASS_NAME, 'game-url')
    PROMO_CARD_FOOTER = (By.CLASS_NAME, 'promo-card__footer')
    PROMO_CARD_IMG = (By.CSS_SELECTOR, 'img[class*=game-image]')


class PromoOnboardingLocators(object):
    PROMO_ONBOARDING = (By.CLASS_NAME, 'prowo__content')
    PROMO_ONBOARDING_CLOSE_BUTTON_MOBILE = (By.CLASS_NAME, 'prowo__slider-close')
    PROMO_ONBOARDING_LOGO = (By.CLASS_NAME, 'promo-slide__logo')
    PROMO_ONBOARDING_SLIDE_TITLE = (By.CLASS_NAME, 'promo-slide__title')
    PROMO_ONBOARDING_SLIDE_SUBTITLE = (By.CLASS_NAME, 'promo-slide__subtitle')
    PROMO_ONBOARDING_CLOSE_BUTTON = (By.CLASS_NAME, 'close-button_type_popup')
    PROMO_ONBOARDING_CLOSE_BUTTON_REWARDED = (By.CLASS_NAME, 'close-button_type_rewarded')
    PROMO_ONBOARDING_CLOSE_BUTTON_MOBILE_REWARDED = (By.CSS_SELECTOR, '*[data-testid="RewardedCounter-Button"]')
    PROMO_ONBOARDING_SLIDER_DOTS = (By.CLASS_NAME, 'promo__dots')
    PROMO_ONBOARDING_MAIN_BUTTON = (By.CLASS_NAME, 'promo-slide__button')
    PROMO_ONBOARDING_BUTTON = (By.CSS_SELECTOR, '*[data-testid="PromoButton-Active"]')
    PROMO_ONBOARDING_NEXT_SLIDE_BUTTON = (By.CLASS_NAME, 'prowo__nav-button_next')
    PROMO_ONBOARDING_PREVIOUS_SLIDE_BUTTON = (By.CLASS_NAME, 'prowo__nav-button_prev')
    PROMO_ONBOARDING_SLIDE = (By.CLASS_NAME, 'promo-slide')
