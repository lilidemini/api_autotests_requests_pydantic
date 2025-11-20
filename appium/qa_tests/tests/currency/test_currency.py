import random

import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from utilities.experimental_features.partner_events_utils import disable_partner_tooltip
from data.accounts.yango_accounts_data import YANGO_DEFAULT_ACCOUNT
from utilities.common.string_methods import normalize_string
from data.accounts.games_account_data import YNDX_DEFAULT_ACCOUNT
from data.accounts.playhop_account_data import XSOLLA_DEFAULT_ACCOUNT
from data.langs_domains import DEFAULT_LANGS, DEFAULT_LANGS_WITH_RTL, INT_LANGS, LANG_RU
from data.page_elements import TOP_UP_BALANCE_EMPTY_TEXT, EMAIL_HEADER_TEXTS, EMAIL_NEXT_BUTTON_TEXT
from data.purchase_dialog_modal import PURCHASE_DIALOG_WARNING_NO_LOGIN, TOOLTIP_TEXT
from data.redirs_const import REDIRECTIONS_DATA_TAG_500
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames, XSOLLA_AUTH_SERVICES
from locators.external_elements_locators import ExternalElementsLocators, PlayhopExternalElementsLocators
from mapping.currency.currency_mapping import (
    test_xsolla_payment_summary_text_mapping,
    test_no_email_for_auth_user_mapping,
    test_xsolla_total_custom_amount_mapping,
    test_check_balance_and_icon_not_auth_mapping,
    test_check_balance_and_icon_auth_mapping,
    test_check_top_up_balance_button_catalogue_mapping,
    test_check_accepts_portal_currency_button_in_popup_mapping,
    test_check_disable_ads_window_from_profile_login_mapping,
    test_check_disable_ads_window_from_profile_nologin_mapping,
    test_send_to_custom_input_minimum_value_mapping,
    test_send_to_custom_input_maximum_value_mapping,
    test_check_prepared_packs_mapping,
    test_go_to_authorization_from_refill_window_games_mapping,
    test_refill_modal_opening_from_passport_mapping,
    test_balance_refill_modal_tooltips_mapping,
    test_header_changes_after_field_cleared_mapping,
    test_balance_refill_email_validation_mapping,
    test_xsolla_total_pack_mapping,
    test_go_to_authorization_from_refill_window_int_services_mapping,
    test_xsolla_payments_methods_mapping,
    test_balance_refill_check_email_elements_mapping,
    test_check_catalogue_refill_popup_sbp_mapping,
    test_close_balance_popup_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.currency.email_no_login_pages import EmailNoLogin
from pages.currency.payment_window_trust_page import PaymentWindowTrust
from pages.currency.payment_window_xsolla_page import PaymentWindowXsolla
from pages.currency.purchase_dialogue_modal_pages import PurchaseDialogueModal
from pages.profile_pages import ProfilePage
from utilities.catalogue.prepare_catalogue import prepare_user_for_currency
from utilities.common.skip_testing_entity import skip_test_by_env
from utilities.common.utils import (
    check_currency_icons,
    clear_input,
    get_random_string_with_letters_digits,
    get_expected_lang,
)
from utilities.currency.utils import prepare_refill_header_text, check_prices_are_equal, change_user_balance
from utilities.currency.utils import skip_disable_adv_tariffs_choice

MIN_AMOUNT_VALUE, MAX_AMOUNT_VALUE = 5, 100000


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('is_login', [True], ids=['login'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_check_balance_and_icon_auth_mapping)
def test_check_balance_and_icon_auth(driver, config, lang, is_login, platform, open_catalogue_page):
    if 'games-prestable' in config.MAIN_URL or 'games-test' in config.MAIN_URL:
        change_user_balance(
            driver,
            config,
            yandex_login=YNDX_DEFAULT_ACCOUNT.login,
            yango_login=YANGO_DEFAULT_ACCOUNT.login,
            xsolla_email=XSOLLA_DEFAULT_ACCOUNT.login,
        )
    currency_amount = open_catalogue_page.wait_currency_loading()
    assert (
        currency_amount > 0
    ), f'Количество портальной валюты для авторизованного пользователя должно быть больше 0, а не "{currency_amount}"!'
    check_currency_icons(driver)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_check_balance_and_icon_not_auth_mapping)
def test_check_balance_and_icon_not_auth(driver, config, lang, is_login, platform, open_catalogue_page):
    currency_amount = open_catalogue_page.wait_currency_loading()
    assert (
        currency_amount == 0
    ), f'Количество портальной валюты для неавторизованного пользователя должно быть 0, а не "{currency_amount}"!'
    check_currency_icons(driver)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('is_login', [True, False], ids=['login', 'nologin'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_check_top_up_balance_button_catalogue_mapping)
def test_check_top_up_balance_button_catalogue(driver, config, lang, is_login, platform):
    prepare_user_for_currency(driver, config, lang, is_login)
    disable_partner_tooltip(driver, lang)
    currency_popup = CataloguePage(driver).open_balance_popup()
    expected_buy_currency_button_text = currency_popup.get_buy_currency_button_text(lang)
    top_up_balance_text = currency_popup.get_top_up_balance_button_text()
    with allure.step('Проверка текстов названий валют'):
        assert (
            top_up_balance_text == expected_buy_currency_button_text
        ), f'Тексты не совпадают! Текст на кнопке {top_up_balance_text}, ожидали {expected_buy_currency_button_text}'
    currency_popup.open_modal_balance(is_login=is_login)
    check_currency_icons(driver)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('is_login', [True, False], ids=['login', 'nologin'])
@allure.description(test_check_accepts_portal_currency_button_in_popup_mapping)
def test_check_accepts_portal_currency_button_in_popup(driver, config, platform, is_login):
    lang = get_expected_lang(driver)
    prepare_user_for_currency(driver, config, lang, is_login)
    disable_partner_tooltip(driver, lang)
    currency_popup = CataloguePage(driver).open_balance_popup()
    tabs = driver.window_handles
    currency_popup.click_games_accept_portal_currency_button()
    with allure.step('Переход на новую вкладку'):
        currency_popup.new_window_opened(tabs, timeout=5)
        currency_popup.switch_to_window(1)
    with allure.step(f'Проверка тега {REDIRECTIONS_DATA_TAG_500[driver.games_service][lang]} в URL'):
        currency_popup.wait_string_in_url(REDIRECTIONS_DATA_TAG_500[driver.games_service][lang])


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_close_balance_popup_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_close_balance_popup(driver, config, platform):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    balance_popup = catalogue_page.open_balance_popup()
    balance_popup.close_balance_popup()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@allure.description('Проверка открытия окна отключения рекламы из паспорта')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_check_disable_ads_window_from_passport(driver, config, lang, platform):
    prepare_user_for_currency(driver, config, lang, is_login=True)
    passport_popup = CataloguePage(driver).open_passport_popup()
    passport_popup.click_disable_adv_button()
    passport_modal = PurchaseDialogueModal(driver)
    soft = SoftAsserts()
    passport_modal.soft_check_purchase_dialogue_modal_elements(soft_assert=soft)
    soft.assert_all()
    passport_modal.go_to_refill_window()
    check_currency_icons(driver)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@allure.description(test_check_disable_ads_window_from_profile_login_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
def test_check_disable_ads_window_from_profile_login(driver, config, lang):
    prepare_user_for_currency(driver, config, lang, is_login=True)
    driver.get(config.start_url(url=config.PROFILE_URL, lang=lang))
    profile_page = ProfilePage(driver)
    profile_page.click_disable_adv_button()
    skip_disable_adv_tariffs_choice(driver)
    purchase_dialogue = PurchaseDialogueModal(driver)
    soft = SoftAsserts()
    purchase_dialogue.soft_check_purchase_dialogue_modal_elements(soft_assert=soft)
    soft.assert_all()
    check_currency_icons(driver)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@allure.description(test_check_disable_ads_window_from_profile_nologin_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('is_login', [False], ids=['nologin'])
def test_check_disable_ads_window_from_profile_nologin(driver, config, lang, is_login, open_profile_page):
    expected_text = PURCHASE_DIALOG_WARNING_NO_LOGIN[lang]
    profile_page = ProfilePage(driver)
    profile_page.click_disable_adv_button()
    skip_disable_adv_tariffs_choice(driver)
    disable_adv_modal = PurchaseDialogueModal(driver)
    soft = SoftAsserts()
    disable_adv_modal.soft_check_purchase_dialogue_modal_elements(soft_assert=soft, needs_login_to_purchase=True)
    soft.assert_all()
    check_currency_icons(driver)
    with allure.step('Проверяем текст подсказки о необходимости авторизоваться'):
        purchase_dialog_warning = disable_adv_modal.get_no_login_warning_text()
        assert (
            purchase_dialog_warning == expected_text
        ), f'Тексты отличаются: ожидали {expected_text}, получили {purchase_dialog_warning}'


@pytest.mark.not_for_headless
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description(test_refill_modal_opening_from_passport_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_refill_modal_opening_from_passport(driver, config, lang, platform):
    prepare_user_for_currency(driver, config, lang, is_login=True)
    passport_popup = CataloguePage(driver).open_passport_popup()
    passport_popup.open_refill_modal()
    check_currency_icons(driver)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False), (False, True)], ids=['login', 'nologin'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_header_changes_after_field_cleared_mapping)
def test_header_changes_after_field_cleared(driver, config, lang, is_login, platform, use_igames_cookie, refill_popup):
    value_to_send = random.randint(MIN_AMOUNT_VALUE, MAX_AMOUNT_VALUE)
    expected_text = prepare_refill_header_text(driver, lang, value_to_send)
    refill_popup.send_data_into_custom(value_to_send=value_to_send)
    with allure.step('Проверка сменяемости текста заголовка'):
        header_text = normalize_string(refill_popup.get_title_text())
        assert header_text == expected_text, f'Ожидаемый заголовок {expected_text}, полученный заголовок {header_text}'
    with allure.step('Очищаем поле для ввода и ждем исчезновение стрелки'):
        clear_input(refill_popup.get_custom_input_element(), default_pause=1)
        refill_popup.element_invisible(ExternalElementsLocators.BALANCE_REFILL_ACTIVE_ARROW)
    with allure.step('Проверяем текст заголовка пополнения баланса'):
        assert refill_popup.get_title_text() == TOP_UP_BALANCE_EMPTY_TEXT[lang], (
            f'Заголовок пополнения баланса не совпадает. Ожидаемый текст {TOP_UP_BALANCE_EMPTY_TEXT[lang]}, '
            f'фактический текст {refill_popup.get_title_text()}'
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False), (False, True)], ids=['login', 'nologin'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_send_to_custom_input_minimum_value_mapping)
def test_send_to_custom_input_minimum_value(driver, config, lang, is_login, platform, use_igames_cookie, refill_popup):
    value_to_send = str(MIN_AMOUNT_VALUE)
    expected_text = prepare_refill_header_text(driver, lang, value_to_send)
    with allure.step('Вводим минимальное значение'):
        refill_popup.send_data_into_custom(value_to_send=value_to_send)
    with allure.step('Проверка сменяемости текста заголовка'):
        text_from_input = refill_popup.get_custom_input_element().get_attribute('value')
        assert text_from_input == value_to_send, f'Значение в поле для ввода {text_from_input} вместо {value_to_send}'
        header_text = normalize_string(refill_popup.get_title_text())
        assert header_text == expected_text, f'Ожидаемый заголовок {expected_text}, полученный заголовок {header_text}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False), (False, True)], ids=['login', 'nologin'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_send_to_custom_input_maximum_value_mapping)
def test_send_to_custom_input_maximum_value(driver, config, lang, is_login, platform, use_igames_cookie, refill_popup):
    value_to_send = str(MAX_AMOUNT_VALUE)
    expected_text = prepare_refill_header_text(driver, lang, value_to_send)
    with allure.step('Вводим двойное максимальное значение'):
        refill_popup.send_data_into_custom(value_to_send=str(2 * MAX_AMOUNT_VALUE))
    with allure.step('Проверка сменяемости текста заголовка'):
        text_from_input = refill_popup.get_custom_input_element().get_attribute('value')
        assert text_from_input == value_to_send, f'Значение в поле для ввода {text_from_input} вместо {value_to_send}'
        header_text = normalize_string(refill_popup.get_title_text())
        assert header_text == expected_text, f'Ожидаемый заголовок {expected_text}, полученный заголовок {header_text}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False), (False, True)], ids=['login', 'nologin'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка заголовка окна пополнения при вводе 0')
def test_send_to_custom_input_zero_value(driver, config, lang, is_login, platform, use_igames_cookie, refill_popup):
    with allure.step('Вводим нулевое значение'):
        refill_popup.send_data_into_custom(value_to_send=0)
        refill_popup.element_invisible(ExternalElementsLocators.BALANCE_REFILL_ACTIVE_ARROW)
    with allure.step('Проверяем текст заголовка пополнения баланса'):
        assert refill_popup.get_title_text() == TOP_UP_BALANCE_EMPTY_TEXT[lang], (
            f'Заголовок пополнения баланса не совпадает. Ожидаемый текст {TOP_UP_BALANCE_EMPTY_TEXT[lang]}, '
            f'фактический текст {refill_popup.get_title_text()}'
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False), (False, False)], ids=['login', 'nologin'])
@allure.description(test_check_prepared_packs_mapping)
def test_check_prepared_packs(driver, config, lang, is_login, use_igames_cookie, refill_popup):
    selected_pack = refill_popup.select_random_pack()
    refill_popup.check_active_pack_is_correct(selected_pack)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(False, True)], ids=['nologin'])
@allure.description('Проверка доступности пакетов после загрузки окна пополнения')
def test_check_changing_pack_after_payment_frame_loading(
    driver, config, lang, is_login, use_igames_cookie, refill_popup
):
    randomized_email = f'{get_random_string_with_letters_digits(length=10)}@1.com'
    with allure.step('Вводим почту и переходим к платежному фрейму'):
        email_no_login = EmailNoLogin(driver)
        email_no_login.enter_valid_email_and_click(randomized_email)
    with allure.step('Ожидание загрузки платежного фрейма'):
        refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_MODAL_EMAIL_EDIT)
        refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_FRAME)
    selected_pack = refill_popup.select_random_pack()
    refill_popup.check_active_pack_is_correct(selected_pack)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'is_login, use_igames_cookie',
    [(True, False), (False, True)],
    ids=['login', 'nologin'],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_balance_refill_modal_tooltips_mapping)
def test_balance_refill_modal_tooltips(driver, config, lang, is_login, platform, use_igames_cookie, refill_popup):
    expected_tooltip_text = TOOLTIP_TEXT[driver.games_service][lang]
    with allure.step('Получаем тултип из пакета'):
        tooltip_packs = refill_popup.get_tooltip_text()
    with allure.step('Получаем тултип из стрелки'):
        refill_popup.send_data_into_custom(value_to_send=1)
        tooltip_arrow = refill_popup.get_tooltip_text()
    with allure.step('Закрываем окно пополнения'):
        refill_popup.close()
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_currency_loading()
    currency_popup = catalogue_page.open_balance_popup()
    currency_popup.open_modal_balance(is_login)
    with allure.step('Получаем тултип из профита'):
        tooltip_profit = refill_popup.get_tooltip_text()
    tooltip_texts = [tooltip_packs, tooltip_arrow, tooltip_profit]
    with allure.step('Проверка тултипов'):
        assert (
            tooltip_texts == expected_tooltip_text
        ), f'Получили тултипы {tooltip_texts}, ожидали {expected_tooltip_text}'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # pasport check only for yandex
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(False, True)], ids=['nologin'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_go_to_authorization_from_refill_window_games_mapping)
def test_go_to_authorization_from_refill_window_games(
    driver, config, lang, is_login, platform, use_igames_cookie, refill_popup
):
    refill_popup.soft_check_auth_link()
    with allure.step('Клик на ссылку "Войти"'):
        refill_popup.scroll_down()
        refill_popup.element_clickable(ExternalElementsLocators.BALANCE_REFILL_AUTH_LINK).click()
    with allure.step('Проверка наличия passport в URL'):
        refill_popup.wait_string_in_url('passport', 15)


@pytest.mark.applicable_services(*XSOLLA_AUTH_SERVICES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', INT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(False, True)], ids=['nologin'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_go_to_authorization_from_refill_window_int_services_mapping)
def test_go_to_authorization_from_refill_window_int_services(
    driver, config, lang, is_login, platform, use_igames_cookie, refill_popup
):
    with allure.step('Проверка компонентов кнопки авторизации'):
        refill_popup.soft_check_auth_link()
    with allure.step('Клик на ссылку "Войти"'):
        refill_popup.scroll_down()
        refill_popup.element_clickable(PlayhopExternalElementsLocators.BALANCE_REFILL_AUTH_LINK).click()
    with allure.step('Проверка наличия auth/xsolla в URL'):
        refill_popup.switch_to_window(-1)
        refill_popup.wait_string_in_url('auth/xsolla')


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip trust
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', [LANG_RU])
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False)], ids=['login'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Ввод случайного количество янов и проверка фрейма траста')
def test_trust_total_custom_amount(driver, config, lang, is_login, platform, use_igames_cookie, refill_popup):
    custom_amount = random.randint(MIN_AMOUNT_VALUE, MAX_AMOUNT_VALUE)
    with allure.step('Вводим случайное число в допустимом пределе'):
        refill_popup.send_data_into_custom(custom_amount)
        refill_popup.element_clickable(ExternalElementsLocators.BALANCE_REFILL_ACTIVE_ARROW).click()
    price_value_header, price_currency_header = refill_popup.get_price_components_from_header(lang, custom_amount)
    with allure.step('Ждем появление фрейма Trust'):
        trust_window = PaymentWindowTrust(driver)
    price_value_trust, price_currency_trust = trust_window.get_total()
    check_prices_are_equal(price_value_header, price_value_trust, custom_amount)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip trust
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', [LANG_RU])
@pytest.mark.parametrize('is_login, use_igames_cookie', [(False, False)], ids=['nologin'])
@allure.description('Проверка отображения цены пака в тотале Trust')
def test_trust_total_pack(driver, config, lang, is_login, use_igames_cookie, refill_popup):
    with allure.step('Выбираем случайный пак и получаем его стоимость'):
        selected_pack = refill_popup.select_random_pack()
        price_value_pack, price_currency_pack = selected_pack.get_pack_price(lang)
    price_value_header, price_currency_header = refill_popup.get_price_components_from_header(lang, price_value_pack)
    with allure.step('Ждем появление фрейма Trust'):
        trust_window = PaymentWindowTrust(driver)
    price_value_trust, price_currency_trust = trust_window.get_total()
    check_prices_are_equal(price_value_header, price_value_trust, price_value_pack)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', INT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False), (False, False)], ids=['login', 'nologin'])
@allure.description(test_xsolla_total_custom_amount_mapping)
def test_xsolla_total_custom_amount(driver, config, lang, is_login, use_igames_cookie, refill_popup):
    custom_amount = random.randint(MIN_AMOUNT_VALUE, MAX_AMOUNT_VALUE)
    with allure.step('Вводим случайное число в допустимом пределе и кликаем на стрелочку ->'):
        refill_popup.send_data_into_custom(custom_amount)
        refill_popup.element_clickable(ExternalElementsLocators.BALANCE_REFILL_ACTIVE_ARROW).click()
    price_value_header, price_currency_header = refill_popup.get_price_components_from_header(lang, custom_amount)
    with allure.step('Инициализация Xsolla'):
        xsolla_window = PaymentWindowXsolla(driver)
        xsolla_window.switch_to_payment_methods_widget()
        price_value_xsolla, price_currency_xsolla = xsolla_window.get_total(lang)
    check_prices_are_equal(price_value_header, price_value_xsolla, custom_amount)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', INT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False), (False, False)], ids=['login', 'nologin'])
@allure.description(test_xsolla_total_pack_mapping)
def test_xsolla_total_pack(driver, config, lang, is_login, use_igames_cookie, refill_popup):
    with allure.step('Выбираем случайный пак и получаем его стоимость'):
        selected_pack = refill_popup.select_random_pack()
    price_value_pack, price_currency_pack = selected_pack.get_pack_price(lang)
    price_value_header, price_currency_header = refill_popup.get_price_components_from_header(lang, price_value_pack)
    with allure.step('Инициализация Xsolla'):
        xsolla_window = PaymentWindowXsolla(driver)
        xsolla_window.switch_to_payment_methods_widget()
        price_value_xsolla, price_currency_xsolla = xsolla_window.get_total(lang)
    check_prices_are_equal(price_value_header, price_value_xsolla, price_value_pack)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', [*INT_LANGS, 'ar'])
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False), (False, False)], ids=['login', 'nologin'])
@allure.description(test_xsolla_payment_summary_text_mapping)
def test_xsolla_payment_summary_text(driver, lang, config, is_login, use_igames_cookie, refill_popup):
    custom_amount = str(random.randint(MIN_AMOUNT_VALUE, MAX_AMOUNT_VALUE))
    with allure.step('Вводим случайное число в допустимом пределе'):
        refill_popup.send_data_into_custom(custom_amount)
        refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_ACTIVE_ARROW).click()
    with allure.step('Инициализация Xsolla'):
        xsolla_window = PaymentWindowXsolla(driver)
        xsolla_window.switch_to_payment_methods_widget()
    xsolla_window.assert_payment_summary_text_by_service(config, custom_amount, lang)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', INT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False)], ids=['login'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_no_email_for_auth_user_mapping)
def test_no_email_for_auth_user(driver, config, lang, is_login, platform, use_igames_cookie, refill_popup):
    with allure.step('Проверка, что поле Email не отображается'):
        refill_popup.element_invisible(ExternalElementsLocators.BALANCE_REFILL_EMAIL_INPUT)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', INT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(True, False)], ids=['login'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_xsolla_payments_methods_mapping)
def test_xsolla_payments_methods(driver, config, lang, is_login, platform, use_igames_cookie, refill_popup):
    if driver.is_mobile:
        refill_popup.click_top_up_button()
    xsolla_window = PaymentWindowXsolla(driver)
    xsolla_window.switch_to_payment_methods_widget()
    xsolla_window.check_payment_methods()
    xsolla_window.check_default_payment_method_is_card()


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_balance_refill_check_email_elements_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('is_login, use_igames_cookie', [(False, True)], ids=['nologin'])
def test_balance_refill_check_email_elements(driver, lang, config, platform, is_login, use_igames_cookie, refill_popup):
    with allure.step('Проверка отображения элементов окна пополнения'):
        email_no_login = EmailNoLogin(driver)
        email_header_text = email_no_login.get_email_header_text()
        assert email_header_text in EMAIL_HEADER_TEXTS, f'Получили неожиданный заголовок email: "{email_header_text}"'
        email_button_next_text = email_no_login.get_button_next_element().text
        assert (
            email_button_next_text == EMAIL_NEXT_BUTTON_TEXT[platform][lang]
        ), f'Получили неожиданный текст кнопки: "{email_button_next_text}"'


@pytest.mark.not_for_headless
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_balance_refill_email_validation_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('is_login, use_igames_cookie', [(False, True)], ids=['nologin'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_balance_refill_email_validation(driver, lang, config, is_login, use_igames_cookie, platform, refill_popup):
    with allure.step('Валидация поля "Электронная почта" в окне пополнения'):
        email_no_login = EmailNoLogin(driver)
        email_no_login.assert_email_validation()
    with allure.step('Проверка наличия кнопки "Редактировать" для формы Trust'):
        # Для xsolla сразу переходим во фрейм после ввода почты, поэтому актуально только для Trust
        if lang == LANG_RU and driver.is_mobile:
            refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_MODAL_EMAIL_EDIT)
            refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_FRAME)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip trust
@allure.description(test_check_catalogue_refill_popup_sbp_mapping)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', [LANG_RU])
@pytest.mark.parametrize('is_login', [True, False], ids=['login', 'nologin'])
def test_check_catalogue_refill_popup_sbp(driver, config, lang, is_login):
    # TODO: Убрать ограничение, когда решат включить оплату "С баланса телефона" на проде или
    # отключить на тестинге (ответственный @aefremenko95)
    skip_test_by_env(
        config,
        ['prestable', 'games-test'],
        reason='На тестинге и престабле запущен эксперимент оплаты "С баланса телефона"',
    )
    email = f'test{random.randint(0, 999)}@test.ru'
    prepare_user_for_currency(driver, config, lang, is_login)
    disable_partner_tooltip(driver, lang)
    currency_popup = CataloguePage(driver).open_balance_popup()
    balance_modal = currency_popup.open_modal_balance(is_login=is_login)
    if not is_login:
        EmailNoLogin(driver).enter_valid_email_and_click(email)
    with allure.step('Ожидание загрузки платежного фрейма'):
        balance_modal.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_FRAME)
    with allure.step('Ждем появление фрейма Trust'):
        trust_window = PaymentWindowTrust(driver)
    trust_window.check_sbp_option()
