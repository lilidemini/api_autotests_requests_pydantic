import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from locators.disabling_ads_tariffs_locators import AdvDisablingTariffsLocators
from pages.currency.disabling_ads_tariffs_dialog_pages import DisablingAdsTariffsDialog
from pages.game_pages import GameMenuPopup
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Закрытие окна выбора тарифа отключения рекламы')
def test_close_disable_adv_tariffs_popup(driver, config, opened_game_default_lang):
    opened_game_default_lang.close_ad_or_continue()
    opened_game_default_lang.click_menu_button()
    opened_game_default_lang.menu = GameMenuPopup(driver)
    opened_game_default_lang.menu.click_disable_ad_button()
    disable_adv_tariffs = DisablingAdsTariffsDialog(driver)
    disable_adv_tariffs.click_close_button()
    with allure.step('Попап выбора тарифа отключения рекламы не отображается'):
        disable_adv_tariffs.element_invisible(AdvDisablingTariffsLocators.POPUP)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@allure.description('Отображение основных элементов выбора тарифа отключения рекламы')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_check_disable_adv_tariffs_popup(driver, config, lang, platform, opened_game_skip_guard):
    opened_game_skip_guard.close_ad_or_continue()
    soft = SoftAsserts()
    opened_game_skip_guard.click_menu_button()
    opened_game_skip_guard.menu = GameMenuPopup(driver)
    opened_game_skip_guard.menu.click_disable_ad_button()
    disable_adv_tariffs = DisablingAdsTariffsDialog(driver)
    disable_adv_tariffs.soft_check_elements_on_disable_ads_tariffs(soft_assert=soft)
    soft.assert_all()
