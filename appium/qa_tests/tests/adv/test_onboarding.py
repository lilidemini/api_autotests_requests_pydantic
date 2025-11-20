import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from selenium.common.exceptions import NoAlertPresentException

from data.flags import SKIP_GUARD
from pages.catalogue.catalogue_pages import CataloguePage
from data.langs_domains import DEFAULT_LANGS
from locators.promo_locators import PromoOnboardingLocators
from data.adv_data import REWARDED_BLOCK_URL
from data.services_config_data import INT_SERVICES, ServiceNames
from data.testdata import APP_ID_STR
from mapping.adv.onboarding_mapping import (
    test_interstitial_promo_onboarding_show_mapping,
    test_rewarded_promo_onboarding_show_mapping,
    test_interstitial_go_to_main_page_mapping,
)
from pages.game_pages import GamePage
from utilities.common.url_builder import ServiceURLBuilder


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip пока что нет onboarding на плейхопе
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
@allure.description(test_interstitial_promo_onboarding_show_mapping)
def test_interstitial_promo_onboarding_show(driver, config, lang, platform, interstitial_promo_onboarding):
    soft = SoftAsserts()
    interstitial_promo_onboarding.soft_check_elements_on_promo_onboarding(soft_assert=soft)
    soft.assert_true(
        interstitial_promo_onboarding.is_promo_onboarding_slide_subtitle_displayed()
    ), 'Текст промо невидим пользователю, нужно проверить верстку промо.'
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip пока что нет onboarding на плейхопе
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_interstitial_go_to_main_page_mapping)
def test_interstitial_go_to_main_page(driver, config, lang, interstitial_promo_onboarding):
    interstitial_promo_onboarding.click_onboarding_btn()
    with allure.step('Открытие главной страницы в новой вкладке'):
        interstitial_promo_onboarding.number_of_windows_to_be(2)
        interstitial_promo_onboarding.switch_to_window(-1)
        CataloguePage(driver)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip пока что нет onboarding на плейхопе
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
@allure.description(test_rewarded_promo_onboarding_show_mapping)
def test_rewarded_promo_onboarding_show(driver, config, lang, platform, rewarded_promo_onboarding):
    soft = SoftAsserts()
    rewarded_promo_onboarding.soft_check_elements_on_promo_onboarding(soft_assert=soft, rewarded=True)
    soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip пока что нет onboarding на плейхопе
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
@allure.description('Переход на главную страницу из онбординга')
def test_rewarded_promo_onboarding_go_to_main_page(driver, config, lang, rewarded_promo_onboarding):
    rewarded_promo_onboarding.click_onboarding_btn()
    with allure.step('Открытие главной страницы в новой вкладке'):
        rewarded_promo_onboarding.number_of_windows_to_be(2)
        rewarded_promo_onboarding.switch_to_window(-1)
        CataloguePage(driver)


@pytest.mark.applicable_services(*INT_SERVICES)
@allure.severity(severity_level='CRITICAL')
@allure.description('Тест на отсутствие промо в игре в международном сервисе')
def test_playhop_no_promo_onboarding(driver, config):
    with allure.step('Открытие игры с флагами для онбординга'):
        url = (
            ServiceURLBuilder(config)
            .set_game_path(APP_ID_STR)
            .add_query_params(
                params={
                    'flags': '{"adv-block":{"fullscreen":"none","rewarded":"none","fullscreen_landscape":"none"},'
                    '"splash_screen_time_limit":1}',
                    'debug-mode': 1,
                    **SKIP_GUARD,
                }
            )
            .build()
        )
        driver.get(url)
        game_page = GamePage(driver)
    with allure.step('Проверка, что промо нет в международном сервисе'):
        game_page.element_invisible(PromoOnboardingLocators.PROMO_ONBOARDING)


@pytest.mark.applicable_services(*INT_SERVICES)
@allure.severity(severity_level='CRITICAL')
@allure.description('Тест на отсутствие промо в игре в международном сервисе в мобильной версии')
def test_playhop_mobile_no_promo_onboarding(driver, config):
    with allure.step('Открытие игры с флагами для промо'):
        url = (
            ServiceURLBuilder(config)
            .set_game_path(APP_ID_STR)
            .add_query_params(
                params={
                    'flags': '{"adv-block":{"fullscreen":"none","rewarded":"none","fullscreen_landscape":"none"},'
                    '"splash_screen_time_limit":1}',
                    'debug-mode': 1,
                    **SKIP_GUARD,
                }
            )
            .build()
        )
        driver.get(url)
        game_page = GamePage(driver)
    with allure.step('Проверка, что промо нет в международном сервисе в мобильной версии'):
        game_page.element_invisible(PromoOnboardingLocators.PROMO_ONBOARDING)


@pytest.mark.applicable_services(*INT_SERVICES)
@allure.severity(severity_level='CRITICAL')
@allure.description('Проверка отсутствия промо в ревардед рекламе в международном сервисе')
@pytest.mark.slow
def test_playhop_no_promo_onboarding_rewarded(driver, config):
    with allure.step('Открытие игры 1212!'):
        driver.get(
            config.start_url(url=config.GAME_URL_1212_INGAME_CHECKS, params={'flags': REWARDED_BLOCK_URL, **SKIP_GUARD})
        )
        game_page = GamePage(driver)
    game_page.click_rewarded_video_1212()
    with allure.step('Проверка, что промо нет в международном сервисе'):
        try:
            driver.switch_to.alert.accept()
        except NoAlertPresentException:
            driver.switch_to.default_content()
        game_page.element_invisible(PromoOnboardingLocators.PROMO_ONBOARDING)


@pytest.mark.applicable_services(*INT_SERVICES)
@allure.severity(severity_level='CRITICAL')
@allure.description('Проверка отсутствия промо в ревардед рекламе в международном сервисе в мобильной версии')
@pytest.mark.slow
def test_playhop_mobile_no_promo_onboarding_rewarded(driver, config):
    with allure.step('Открытие игры 1212!'):
        driver.get(
            config.start_url(url=config.GAME_URL_1212_INGAME_CHECKS, params={'flags': REWARDED_BLOCK_URL, **SKIP_GUARD})
        )
        game_page = GamePage(driver)
    game_page.click_rewarded_video_1212(switch_to_fullscreen=True)
    with allure.step('Проверка, что промо нет в международном сервисе в мобильной версии'):
        try:
            driver.switch_to.alert.accept()
        except NoAlertPresentException:
            driver.switch_to.default_content()
        game_page.element_invisible(PromoOnboardingLocators.PROMO_ONBOARDING)
