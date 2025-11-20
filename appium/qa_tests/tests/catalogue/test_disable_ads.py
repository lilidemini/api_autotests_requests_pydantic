import time

import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from utilities.currency.utils import skip_disable_adv_tariffs_choice
from data.langs_domains import DEFAULT_LANGS_WITH_RTL, LANG_RU, INT_LANGS
from data.purchase_dialog_modal import ERROR_TEXT
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames
from mapping.catalogue.disable_ads_mapping import (
    test_disable_ads_control_profile_nologin_mapping,
    test_disabled_ads_catalogue_mapping,
    test_send_to_custom_input_minimum_value_trust_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.currency.payment_window_trust_page import PaymentWindowTrust
from pages.currency.payment_window_xsolla_page import PaymentWindowXsolla
from pages.profile_pages import ProfilePage
from pages.currency.purchase_dialogue_modal_pages import PurchaseDialogueModal
from utilities.catalogue.prepare_catalogue import prepare_user_for_currency
from utilities.catalogue.utils import open_catalogue_page_by_place


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@allure.description(test_disable_ads_control_profile_nologin_mapping)
@allure.severity(severity_level='NORMAL')
def test_disable_ads_control_profile_nologin(driver, config, lang):
    expected_tooltip_text = ERROR_TEXT[driver.games_service][lang]
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    profile_page.click_disable_adv_button()
    skip_disable_adv_tariffs_choice(driver)
    with allure.step('Проверки элементов попапа отключения рекламы'):
        noads_purchase_modal = PurchaseDialogueModal(driver)
        current_balance_text = noads_purchase_modal.get_current_balance_value_text()
        error_header_text = noads_purchase_modal.get_error_header_text()
        soft = SoftAsserts()
        noads_purchase_modal.soft_check_purchase_dialogue_modal_elements(soft_assert=soft, needs_login_to_purchase=True)
        soft.assert_true(
            current_balance_text == '0', f'Текущий баланс равен {current_balance_text}, а должен быть равен 0!'
        )
        soft.assert_true(
            error_header_text == expected_tooltip_text[0],
            f'Ожидали заголовок "{expected_tooltip_text[0]}", а получили "{error_header_text}"',
        )
        error_button = noads_purchase_modal.get_error_button_element()
        soft.assert_true(
            error_button.text == expected_tooltip_text[1],
            f'Ожидали название кнопки "{expected_tooltip_text[1]}", а получили "{error_button.text}" ',
        )
        soft.assert_all()
        error_button.click()
        if config.INT_SERVICE and config.GAMES_SERVICE != ServiceNames.YANGO:
            noads_purchase_modal.switch_to_window(-1)
            assert '/auth/xsolla' in driver.current_url, 'Не открылась страница xsolla авторизации'
        else:
            assert 'passport' in driver.current_url, 'Не открылась страница passport авторизации'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # disable_ads login только для яндекс
@allure.description(test_disabled_ads_catalogue_mapping)
@pytest.mark.parametrize(
    'lang, place',
    [
        ('ru', 'main_feed'),
        ('en', 'main_feed'),
        ('ru', 'category_feed'),
        ('ru', 'developer_page'),
        ('ru', 'search_page'),
    ],
)
@allure.severity(severity_level='NORMAL')
def test_disabled_ads_catalogue(driver, lang, config, place, login_and_disable_ads):
    catalogue_page = open_catalogue_page_by_place(driver, config, place, lang=lang, params=None)
    with allure.step('Скролл страницы вниз'):
        catalogue_page.scroll_screens(3)
    catalogue_page.check_ad_is_not_visible()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.severity(severity_level='NORMAL')
@allure.description(test_send_to_custom_input_minimum_value_trust_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_send_to_custom_input_minimum_value_trust(driver, config, platform):
    min_value = 5
    prepare_user_for_currency(driver, config, lang=LANG_RU, is_login=True)
    passport_popup = CataloguePage(driver).open_passport_popup()
    disable_ads_modal = passport_popup.click_disable_adv_button()
    time.sleep(1)  # без ожидания не успевает прогрузиться страница, необходимо для стабилизации
    refill_popup = disable_ads_modal.go_to_refill_window()
    refill_popup.send_data_into_custom(min_value)
    refill_popup.click_on_arrow()
    with allure.step('Ждем появление фрейма Trust'):
        PaymentWindowTrust(driver)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Валидация поля для ввода на минимальное значение')
@pytest.mark.parametrize('lang', INT_LANGS)
def test_send_to_custom_input_minimum_value_xsolla(driver, config, lang):
    min_value = 5
    prepare_user_for_currency(driver, config, lang, is_login=True)
    passport_popup = CataloguePage(driver).open_passport_popup()
    disable_ads_modal = passport_popup.click_disable_adv_button()
    time.sleep(1)  # без ожидания не успевает прогрузиться страница, необходимо для стабилизации
    refill_popup = disable_ads_modal.go_to_refill_window()
    refill_popup.send_data_into_custom(min_value)
    refill_popup.click_on_arrow()
    with allure.step('Ждем появление фрейма Xsolla'):
        PaymentWindowXsolla(driver)
