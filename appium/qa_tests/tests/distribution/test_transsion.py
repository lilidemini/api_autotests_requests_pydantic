from datetime import datetime

import allure
import pytest

from data.flags import SKIP_GUARD
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.catalogue_page_locators import NoAdsPopupLocators
from data.langs_domains import LANG_EN
from mapping.transsion_mapping import (
    test_mobile_no_ads_popup_for_transsion_mapping,
    test_mobile_no_ads_popup_in_game_for_transsion_mapping,
    test_mobile_adv_interstitial_for_transsion_mapping,
)
from pages.game_pages import GamePage
from data.services_config_data import ServiceNames
from data.user_agents.transsion_ua import TRANSSION_USER_AGENT_MOBILE
from utilities.common.utils import set_user_agent, wait_for_rest_of_time
from pages.catalogue.catalogue_pages import CataloguePage


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # transsion only in yandex
@allure.severity(severity_level='CRITICAL')
@allure.description(test_mobile_no_ads_popup_for_transsion_mapping)
def test_mobile_no_ads_popup_for_transsion(driver, config):
    with allure.step('Открытие страницы каталога с Transsion UA'):
        driver.get(config.start_url(url=config.MAIN_URL_COM, params={'flags': '{"no_ads_popup_force":true}'}))
        set_user_agent(config, driver, TRANSSION_USER_AGENT_MOBILE)
        driver.refresh()
        catalogue_page = CataloguePage(driver)
    with allure.step('Попап отключения рекламы как на скриншоте НЕ появился в каталоге'):
        catalogue_page.wait_element_not_to_appear(NoAdsPopupLocators.NO_ADS_POPUP)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # transsion only in yandex
@allure.severity(severity_level='CRITICAL')
@allure.description(test_mobile_no_ads_popup_in_game_for_transsion_mapping)
def test_mobile_no_ads_popup_in_game_for_transsion(driver, config):
    with allure.step('Открытие страницы игры с Transsion UA'):
        driver.get(config.start_url(url=config.MAIN_URL_COM))
        set_user_agent(config, driver, TRANSSION_USER_AGENT_MOBILE)
        driver.get(
            config.start_url(url=config.GAME_URL_HEDGIES, lang=LANG_EN, params={'flags': '{"no_ads_popup_force":true}'})
        )
        set_user_agent(
            config, driver, TRANSSION_USER_AGENT_MOBILE
        )  # для мобилок driver.get выше устанавливает мобильную эмуляцию и сбивает UA, повторный шаг необходим
        game_page = GamePage(driver)
    # гард оставлен специально, чтобы проверять его появление в треншене
    game_page.close_guard_dialogue()
    with allure.step('Проверка отсутствия попапа отключения рекламы в игре'):
        game_page.wait_element_not_to_appear(NoAdsPopupLocators.NO_ADS_POPUP)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # transsion only in yandex
@pytest.mark.parametrize('lang', ['ru', 'en'])
@allure.severity(severity_level='CRITICAL')
@allure.description(test_mobile_adv_interstitial_for_transsion_mapping)
@pytest.mark.slow
def test_mobile_adv_interstitial_for_transsion(driver, config, lang):
    with allure.step('Открытие страницы игры с Transsion UA'):
        utm_timeout = 40
        driver.get(config.start_url(lang=lang))
        set_user_agent(config, driver, TRANSSION_USER_AGENT_MOBILE)
        driver.get(config.start_url(url=config.GAME_BUBBLE_HIT, lang=lang, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        set_user_agent(
            config, driver, TRANSSION_USER_AGENT_MOBILE
        )  # для мобилок driver.get выше устанавливает мобильную эмуляцию и сбивает UA, повторный шаг необходим
        start_time = datetime.now().timestamp()
        game_page = GamePage(driver)
    game_page.no_fullscreen_adv_is_displayed()
    with allure.step('Проверяем показ стики'):
        is_sticky_presented = game_page.is_sticky_presented()
        assert is_sticky_presented, 'Стики реклама не появилась на странице'
    with allure.step('Ожидаем вызов рекламы'):
        wait_for_rest_of_time(full_time=utm_timeout, start_time=start_time)
    game_page.trigger_interstitial_ad()
    game_page.wait_and_check_modal_ad()
