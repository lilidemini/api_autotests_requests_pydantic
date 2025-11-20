from selenium.webdriver.common.by import By


class InstallPageLocators(object):
    INSTALL_PAGE = (By.CLASS_NAME, 'page_type_install')
    INSTALL_PAGE_ONBOARDING = (By.CLASS_NAME, 'onboarding__content')
    INSTALL_PAGE_ONBOARDING_HEADER = (By.CLASS_NAME, 'promo-slide__header')
    INSTALL_PAGE_ONBOARDING_TITLE = (By.CLASS_NAME, 'promo-slide__title')
    INSTALL_PAGE_ONBOARDING_SUBTITLE = (By.CLASS_NAME, 'promo-slide__subtitle')
    INSTALL_PAGE_ONBOARDING_INSTALL_BUTTON = (By.CSS_SELECTOR, '*[data-testid="OnboardingButton-Active"]')
    INSTALL_PAGE_ONBOARDING_INSTALL_BUTTON_TEXT = (
        By.CSS_SELECTOR,
        '*[data-testid="OnboardingButton-Active-ButtonContent"]',
    )

    INSTALL_PAGE_ONBOARDING_BUTTON_PREV = (By.CLASS_NAME, 'onboarding__nav-button_prev')
    INSTALL_PAGE_ONBOARDING_BUTTON_NEXT = (By.CLASS_NAME, 'onboarding__nav-button_next')
    INSTALL_PAGE_ONBOARDING_DOTS = (By.CLASS_NAME, 'onboarding__dots')
