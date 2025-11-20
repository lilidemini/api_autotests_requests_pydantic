from selenium.webdriver.common.by import By


class PurchaseDialogueLocators(object):
    PURCHASE_DIALOGUE = (By.CLASS_NAME, 'purchase-dialog__content')
    PURCHASE_DIALOGUE_HEADER = (By.CLASS_NAME, 'purchase-dialog__header')
    PURCHASE_DIALOGUE_PRODUCT_IMAGE = (By.CLASS_NAME, 'purchase-dialog__product-image-wrapper')
    PURCHASE_DIALOGUE_DETAILS = (By.CSS_SELECTOR, 'div.purchase-dialog__details-wrapper')
    PURCHASE_DIALOGUE_PRODUCT_TITLE = (By.CLASS_NAME, 'purchase-dialog__product-title')
    PURCHASE_DIALOGUE_PLUS_DISCOUNT = (By.CLASS_NAME, 'purchase-dialog__product-price-wrapper_discounted')
    PURCHASE_DIALOGUE_PRODUCT_DESCRIPTION = (By.CLASS_NAME, 'purchase-dialog__product-description')
    PURCHASE_DIALOGUE_BUY_BUTTON = (By.CLASS_NAME, 'purchase-dialog__product-button')
    PURCHASE_DIALOGUE_CURRENT_BALANCE = (By.CLASS_NAME, 'purchase-dialog__current')
    PURCHASE_DIALOGUE_CURRENT_BALANCE_VALUE = (By.CSS_SELECTOR, '.purchase-dialog__current .portal-currency__value')
    PURCHASE_DIALOGUE_BALANCE_REFILL = (By.CLASS_NAME, 'purchase-dialog__balance-refill')
    PURCHASE_DIALOGUE_CLOSE = (By.CLASS_NAME, 'close-button')
    PURCHASE_DIALOGUE_ERROR = (By.CLASS_NAME, 'purchase-dialog__error')
    PURCHASE_DIALOGUE_ERROR_TEXT = (By.XPATH, '//h1[contains(@class, "purchase-dialog__error")]')
    PURCHASE_DIALOGUE_ERROR_HEADER = (By.CLASS_NAME, 'purchase-dialog__error-header')
    PURCHASE_DIALOGUE_ERROR_BUTTON = (By.CSS_SELECTOR, '.purchase-dialog__error button')
    PURCHASE_DIALOGUE_CUSTOM_INPUT = (By.CSS_SELECTOR, '.purchase-dialog__input .purchase-dialog__input-control input')
    PURCHASE_DIALOGUE_ACTIVE_ARROW_CUSTOM_INPUT = (By.CLASS_NAME, 'Icon_mod_arrow-input-active')
    PURCHASE_DIALOGUE_PACK = (By.CLASS_NAME, 'purchase-dialog__pack')
    PURCHASE_DIALOGUE_PRODUCT_AMOUNT = (
        By.XPATH,
        '//div[contains(@class, "purchase-dialog__product-price-wrapper")]//span[contains(@class, "portal-currency__value")]',
    )


class ItemPurchaseDialogueLocators(object):
    PURCHASE_DIALOGUE_HEADER = (By.CLASS_NAME, 'play-purchase-dialog__header-purchase')


class ItemPurchasedLocators(object):
    BALANCE_REFILLED_POPUP = (By.CLASS_NAME, 'modal-wrapper__container')
    BALANCE_REFILLED_CLOSE_BUTTON = (By.CLASS_NAME, 'close-button_type_balance-refilled')
    BALANCE_REFILLED_IMAGE = (By.CLASS_NAME, 'balance-refilled__img-wrap')
    BALANCE_REFILLED_ANIMATION_PLAYHOP = (By.CLASS_NAME, 'balance-refilled__cover')
    BALANCE_REFILLED_SUCCESS_TEXT = (By.CLASS_NAME, 'balance-refilled__purchase-completed')
    BALANCE_REFILLED_CURRENT_BALANCE_TEXT = (By.CLASS_NAME, 'balance-refilled__balance')
    BALANCE_REFILLED_GOT_VALUE_TEXT = (By.CSS_SELECTOR, '.modal-wrapper__container .portal-currency__value')
    BALANCE_REFILLED_GOT_CURRENCY_TEXT = (By.XPATH, '//div[@class="balance-refilled__diff"]/span')
    BALANCE_REFILLED_OK_BUTTON = (By.CLASS_NAME, 'balance-refilled__button')
    BALANCE_REFILLED_RECOVERY_CODE = (By.CLASS_NAME, 'balance-refilled__recovery-code')
    BALANCE_REFILLED_RECOVERY_CODE_VALUE = (By.CLASS_NAME, 'balance-refilled__recovery-code-value')
    BALANCE_REFILLED_SPINNER = (By.CSS_SELECTOR, '.balance-refilled__balance .balance-refilled__spinner')


class InAppPurchasedDialogueLocators(object):
    TEST_PURCHASE_CHECKBOX = (By.XPATH, '//div[contains(@class, "checkbox-critical-module__checked")]')

    INAPP_DIALOGUE = (By.XPATH, '//div[@data-testid="inAppForm"]//div[contains(@class, "PaymentsModal")]')
    INAPP_DIALOGUE_SPINNER = (
        By.XPATH,
        '//div[contains(@class, "PaymentsModal")]//div[contains(@class, "spin-critical-module__spin")]',
    )
    INAPP_DIALOGUE_LOGO = (By.XPATH, '//div[contains(@class, "logo-with-button")]//img')
    INAPP_DIALOGUE_ARROW = (By.XPATH, '//span[contains(@class,"Icon_type_arrow-down")]')
    INAPP_DIALOGUE_NOT_ENOUGH_BALANCE_TEXT = (By.CSS_SELECTOR, '*[data-testid="ProductPriceInfo-Description"]')
    INAPP_CLOSE_DIALOGUE_BTN = (By.XPATH, '//div[@data-testid="inAppForm"]//span[contains(@class, "close-button")]')
    INAPP_BACK_TO_THE_GAME_BTN = (By.XPATH, '//div[@data-testid="inAppForm"]//button')
    INAPP_CURRENCY_BALANCE_BLOCK = (By.XPATH, '//div[@data-testid="payment-form-yans-amount"]')
    INAPP_CURRENCY_BALANCE_AMOUNT = (
        By.XPATH,
        '//div[@data-testid="payment-form-yans-amount"]//span[contains(@class, "portal-currency__value")]',
    )
    INAPP_ITEM_TITLE = (By.CSS_SELECTOR, '*[class^="product-card-module__productTitle"]')
    INAPP_ITEM_DESCRIPTION = (By.CSS_SELECTOR, '*[class^="product-card-module__productText"]')
    INAPP_TOTAL_AMOUNT_PAYMENT = (By.CSS_SELECTOR, '*[data-testid="ProductPriceInfo"] .portal-currency__value')
    INAPP_BUY_BTN = (By.XPATH, '//button[@data-testid="payment-form-pay-button"]')
    INAPP_COPYRIGHT = (By.XPATH, '//span[contains(@class, "PaymentsFooter-critical-module__copyright")]')
    INAPP_SUPPORT_BTN = (By.XPATH, '//a[contains(@class, "PaymentsFooter-critical-module__support")]')
    SUCCESSFUL_INAPP_DIALOGUE = (By.XPATH, '//div[@data-testid="PaymentsSuccessState"]')
    SUCCESSFUL_INAPP_PURCHASE_ICON = (By.XPATH, '//span[contains(@class, "Icon_type_done")]')
    SUCCESSFUL_INAPP_PURCHASE_TITLE = (
        By.XPATH,
        '//div[@data-testid="PaymentsSuccessState"]//span[contains(@class, "payment-success-state-module__title")]',
    )
    SUCCESSFUL_INAPP_PURCHASE_BACK_TO_GAME_BTN = (By.XPATH, '//button[@type="submit"]')

    INAPP_SECURED_FOOTER_XSOLLA = (
        By.XPATH,
        '//div[contains(@data-testid, "PaymentsFooter")]//span[contains(text(), "Xsolla")]',
    )
    INAPP_SECURED_FOOTER_TRUST = (
        By.XPATH,
        '//div[contains(@data-testid, "PaymentsFooter")]//span[contains(text(), "SSL")]',
    )
    INAPP_PAYMENTS_VISA = (By.XPATH, '//span[contains(@class, "Icon_type_visa")]')
    INAPP_PAYMENTS_MASTER_CARD = (By.XPATH, '//span[contains(@class, "Icon_type_master-card")]')
    INAPP_PAYMENTS_GOOGLE_PAY = (By.XPATH, '//span[contains(@class, "Icon_type_google-pay")]')
    INAPP_PAYMENTS_SBP = (By.XPATH, '//span[contains(@class, "Icon_type_sbp")]')
    INAPP_PAYMENTS_MIR = (By.XPATH, '//span[contains(@class, "Icon_type_mir")]')
    INAPP_PAYMENTS_YA_PAY = (By.XPATH, '//span[contains(@class, "Icon_type_yandex")]')

    INAPP_EMAIL_INPUT = (By.XPATH, '//input[@data-testid="payment-form-email-input"]')

    INAPP_PACK = (By.XPATH, '//div[contains(@class, "CurrencyPack-module__pack")]')
    INAPP_PACK_PRICE = (By.CSS_SELECTOR, 'div[class*=CurrencyPack-module__price]')
    INAPP_PACK_COINS_VALUE = (By.CSS_SELECTOR, 'span[class*=portal-currency__value]')
    INAPP_PACK_NEXT_BTN = (By.CSS_SELECTOR, 'button[class*=module__arrowButton]')

    INAPP_SEXY_OFFER_GIFTS = (By.CSS_SELECTOR, '*[data-testid="InlineGiftCard"]')
