import random
import allure

from data.flags import SKIP_GUARD
from data.games import GAME_HEDGIES_APP_ID
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from pages.currency.payment_window_xsolla_page import PaymentWindowXsolla
from pages.currency.payment_window_trust_page import PaymentWindowTrust
from pages.currency.email_no_login_game_page import EmailNoLoginGamePage
from pages.currency.email_no_login_pages import EmailNoLogin
from pages.currency.purchase_dialogue_modal_pages import ItemPurchasedModal
from data.accounts.games_account_data import EMAIL
from data.full_buy import SUCCESS_BUY_BORDERS_DATA
from locators.purchase_dialogue_locators import ItemPurchasedLocators
from locators.external_elements_locators import ExternalElementsLocators
from pages.base_pages import BasePage
from utilities.api_helpers.admin_autotests_handlers import AdminAutotestsAPIHelper
from utilities.catalogue.prepare_catalogue import hide_shortcut_popup
from utilities.common.compare_screenshots import check_screenshots


@allure.step('Ждем отображение и переключаемся на фрейм платёжной системы')
def go_to_payment_frame(driver, country_code):
    if country_code == '225' and not driver.is_int_service:
        payment_system = PaymentWindowTrust(driver)
    else:
        payment_system = PaymentWindowXsolla(driver)
    return payment_system


@allure.step('Ждем отображение и переключаемся на фрейм платёжной системы')
def go_to_payment_frame_inapp(driver, country_code):
    if country_code == '225':
        payment_system = PaymentWindowTrust(driver)
    else:
        payment_system = PaymentWindowXsolla(driver)
    return payment_system


@allure.step('Открытие игры, прописывание пользователю страны')
def open_game_set_user_homeland(driver, config, homeland, currency, custom_tld):
    from pages.game_pages import GamePage  # вынес сюда, чтобы избежать цикличного импорта

    with allure.step(
        'Открываем страницу игры, чтобы данные нового пользователя появились в БД, закрываем шорткат попапа'
    ):
        url = config.start_url(custom_tld, game_id=GAME_HEDGIES_APP_ID, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT)
        driver.get(url)
        hide_shortcut_popup(driver)
        game_page = GamePage(driver)
    with allure.step(f'Прописываем пользователю страну (homeland {homeland} для валюты {currency})'):
        set_user_homeland(driver=driver, config=config, homeland=homeland)
    return game_page


@allure.step('Выставляем страну пользователю')
def set_user_homeland(driver, config, homeland, login=None):
    helper = AdminAutotestsAPIHelper(config)
    if login:
        helper.patch_user_homeland(homeland=homeland, login=login)
    else:
        igames = driver.get_cookie_value('igames')
        helper.create_user_in_igames_user(homeland=homeland, igames=igames)


def select_purchase(refill_popup, purchase):
    if purchase == 'pack':
        with allure.step('Выбираем первый пак янов'):
            refill_popup.get_packs()
            will_get_yans = refill_popup.packs[1].recieve.text
            refill_popup.packs[1].click()
    elif purchase == 'custom':
        with allure.step('Вводим кастомное количество янов'):
            will_get_yans = str(random.randint(265, 300))
            refill_popup.send_data_into_custom(value_to_send=will_get_yans)
    else:
        raise Exception('Incorrect purchase in test!')
    return will_get_yans


@allure.step('Выбор пака валюты и покупка')
def select_purchase_and_buy(driver, purchase, refill_popup, country_code, is_login=False):
    will_get_yans = select_purchase(refill_popup, purchase)
    if is_login:
        if purchase == 'custom':
            arrow = refill_popup.element_clickable(ExternalElementsLocators.BALANCE_REFILL_ACTIVE_ARROW)
            refill_popup.click_through_action(arrow)
        if driver.is_mobile and driver.is_int_service:
            refill_popup.click_top_up_button()
    else:
        enter_email_for_nologin(driver)

    payment_system = go_to_payment_frame(driver, country_code=country_code)
    payment_system.open_new_card_option()
    payment_system.enter_test_credentials()
    payment_system.click_pay_button()
    driver.switch_to.default_content()

    refill_popup.element_invisible(ExternalElementsLocators.BALANCE_REFILL, 30)
    return will_get_yans


@allure.step('Ожидание появления диалога успешной покупки')
def assert_dialogue_successful_purchase(driver, will_get_yans):
    page = BasePage(driver)
    with allure.step('Ждём диалога успеха покупки'):
        page.get_visible_element(ItemPurchasedLocators.BALANCE_REFILLED_POPUP)
    with allure.step('Ожидание, пока не пропадет спиннер в диалоге успешной покупки'):
        page.element_invisible(ItemPurchasedLocators.BALANCE_REFILLED_SPINNER, 10)
    with allure.step('Проверка отображения корректного текущего баланса в диалоге'):
        current_balance = page.get_visible_element(ItemPurchasedLocators.BALANCE_REFILLED_CURRENT_BALANCE_TEXT)
        assert (
            will_get_yans in current_balance.text
        ), f'Фактический текст {current_balance.text} не совпал с ожидаемым {will_get_yans}'


@allure.step('Ожидание отображения кода восстановления в окне успешной покупки')
def assert_recovery_code(driver):
    page = ItemPurchasedModal(driver)
    recovery_code = page.get_visible_element(ItemPurchasedLocators.BALANCE_REFILLED_RECOVERY_CODE)
    assert recovery_code.text != '', 'Текст блока оказался пуст'
    recovery_code_value = page.get_visible_element(ItemPurchasedLocators.BALANCE_REFILLED_RECOVERY_CODE_VALUE)
    assert recovery_code_value.text != '', 'Значение кода восстановления оказалось пустым'


@allure.step('Ввод электронной почты (корректное значение)')
def enter_email_for_nologin(driver, email=EMAIL):
    is_game_opened = f'/{driver.service_config.paths.app}/' in driver.current_url
    email_screen = EmailNoLoginGamePage(driver) if is_game_opened else EmailNoLogin(driver)
    email_screen.enter_valid_email_and_click(email)


@allure.step('Проверяем отображение диалога успешной покупки (скрыв сумму покупки и код восстановления)')
def screenshot_check_for_success_buy_dialogue(refill_popup: BasePage, custom_tld: str, platform: str, is_login: False):
    context = 'login' if is_login else 'nologin'
    borders = SUCCESS_BUY_BORDERS_DATA[context][refill_popup.driver.games_service][platform]

    if platform == 'desktop' and not is_login:
        # Для десктопа и незалогиненных пользователей учитываем TLD
        borders = borders.get(custom_tld)

    # Убираем анимацию в шапке успешного окна покупки
    if refill_popup.driver.is_int_service:
        refill_popup.hide_element_from_page(ItemPurchasedLocators.BALANCE_REFILLED_ANIMATION_PLAYHOP)
    if not is_login:
        refill_popup.hide_element_from_page(ItemPurchasedLocators.BALANCE_REFILLED_RECOVERY_CODE_VALUE)
    refill_popup.hide_element_from_page(ItemPurchasedLocators.BALANCE_REFILLED_CURRENT_BALANCE_TEXT)
    refill_popup.hide_element_from_page(ItemPurchasedLocators.BALANCE_REFILLED_GOT_VALUE_TEXT)
    refill_popup.hide_element_from_page(ItemPurchasedLocators.BALANCE_REFILLED_GOT_CURRENCY_TEXT)
    success_dialogue_popup = refill_popup.get_visible_element(ItemPurchasedLocators.BALANCE_REFILLED_POPUP)
    login_status = 'login' if is_login else 'no_login'
    check_screenshots(
        success_dialogue_popup,
        f'success_buy_dialogue/{login_status}/{platform}/{custom_tld}.png',
        borders=borders,
        adaptive_snapshots=5,
    )
