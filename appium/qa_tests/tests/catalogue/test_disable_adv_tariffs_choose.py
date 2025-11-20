import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from mapping.catalogue.disable_adv_tariffs_choose import (
    test_check_disable_adv_tariffs_popup_mapping,
    test_click_disable_adv_for_one_day_and_month_mapping,
)
from pages.currency.purchase_dialogue_modal_pages import PurchaseDialogueModal
from locators.profile_page_locators import ProfilePageLocators
from utilities.common.utils import get_expected_lang
from locators.disabling_ads_tariffs_locators import AdvDisablingTariffsLocators
from pages.currency.disabling_ads_tariffs_dialog_pages import DisablingAdsTariffsDialog
from pages.profile_pages import ProfilePage
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Закрытие окна выбора тарифа отключения рекламы')
def test_close_disable_adv_tariffs_popup(driver, config):
    lang = get_expected_lang(driver)
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
        profile_page.click_disable_adv_button()
        disable_adv_tariffs = DisablingAdsTariffsDialog(driver)
        disable_adv_tariffs.click_close_button()
        with allure.step('Попап выбора тарифа отключения рекламы не отображается'):
            disable_adv_tariffs.element_invisible(AdvDisablingTariffsLocators.POPUP)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description(test_check_disable_adv_tariffs_popup_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_check_disable_adv_tariffs_popup(driver, config, lang, platform):
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        soft = SoftAsserts()
        profile_page = ProfilePage(driver)
        profile_page.expand_ad_disable_block_mobile()
        profile_page.click_disable_adv_button()
        disable_adv_tariffs = DisablingAdsTariffsDialog(driver)
        disable_adv_tariffs.soft_check_elements_on_disable_ads_tariffs(soft_assert=soft)
        soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description(test_click_disable_adv_for_one_day_and_month_mapping)
@pytest.mark.parametrize('is_login', [True, False])
@pytest.mark.parametrize('is_one_day', [True, False])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_click_disable_adv_for_one_day_and_month(
    driver, config, lang, platform, is_login, is_one_day, open_profile_page
):
    if driver.is_mobile:
        open_profile_page.element_clickable(ProfilePageLocators.ADV_DISABLE_BLOCK_MOBILE).click()
    open_profile_page.click_disable_adv_button()
    disable_adv_tariffs = DisablingAdsTariffsDialog(driver)
    price_in_select_tarrifs_modal = disable_adv_tariffs.get_tariffs_price(one_day=is_one_day)
    disable_adv_tariffs.select_disabling_ads_tariff(one_day=is_one_day)
    purchase_dialogue = PurchaseDialogueModal(driver)
    price_in_purchase_dialogue = purchase_dialogue.get_amount_of_disable_ads()
    assert (
        price_in_select_tarrifs_modal == price_in_purchase_dialogue
    ), f'Цена в окне выбора тарифа - {price_in_select_tarrifs_modal} не совпала с ценой в диалоге покупки - {price_in_purchase_dialogue}'
