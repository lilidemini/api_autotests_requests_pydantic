import allure
import pytest

from utilities.common.utils import error_with_attach
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import ServiceNames
from locators.adv_locators import InterstitialLocators
from mapping.metrika.onboarding_promo_mapping import (
    test_metrika_interstitial_promo_onboarding_show_mapping,
    test_metrika_interstitial_promo_onboarding_close_mapping,
    test_metrika_interstitial_provider_promo_onboarding_mapping,
    test_metrika_rewarded_promo_onboarding_close_mapping,
    test_metrika_rewarded_promo_onboarding_show_mapping,
)
from utilities.metrika.request_and_metrika import (
    wait_metrika_request_sent,
    get_specific_request,
)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip promo
@allure.description(test_metrika_interstitial_promo_onboarding_show_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
def test_metrika_interstitial_promo_onboarding_show(driver, config, lang, interstitial_promo_onboarding):
    wait_metrika_request_sent(driver, in_url='game_promo_open')


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip promo
@pytest.mark.not_for_headless
@allure.description('Событие shorcut_promo_click при клике в кнопку выноса ярлыка в interstitial promo')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
def test_mobile_metrika_interstitial_promo_onboarding_click_on_add_shortcut_button(
    driver, config, lang, interstitial_promo_onboarding
):
    interstitial_promo_onboarding.click_onboarding_btn()
    wait_metrika_request_sent(driver, in_url='shorcut_promo_click')


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip promo
@allure.description(test_metrika_interstitial_promo_onboarding_close_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='NORMAL')
def test_metrika_interstitial_promo_onboarding_close(driver, config, lang, platform, interstitial_promo_onboarding):
    interstitial_promo_onboarding.close_onboarding()
    wait_metrika_request_sent(driver, in_url='game_promo_close')


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip пока что нет promo на плейхопе
@allure.severity(severity_level='NORMAL')
@allure.description(test_metrika_interstitial_provider_promo_onboarding_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_metrika_interstitial_provider_promo_onboarding(driver, config, lang, interstitial_promo_onboarding):
    excepted_value = 'reason=waterfall'
    expected_provider = 'provider=promo'
    with allure.step(f'Получение запроса {expected_provider} из логов'):
        log = get_specific_request(driver, in_post_data=expected_provider)
    with allure.step(f'Проверка наличия события "{excepted_value}" для {expected_provider}'):
        found_log = str(log.get('postData', str()))
        assert excepted_value in found_log, error_with_attach(
            f'Ожидали получить "{excepted_value}" для {expected_provider}, но его не было в логе', found_log
        )


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip promo
@allure.description(test_metrika_rewarded_promo_onboarding_show_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
def test_metrika_rewarded_promo_onboarding_show(driver, config, lang, rewarded_promo_onboarding):
    wait_metrika_request_sent(driver, in_url='game_promo_open')


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip promo
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_rewarded_promo_onboarding_close_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_rewarded_promo_onboarding_close(driver, config, lang, platform, rewarded_promo_onboarding):
    rewarded_promo_onboarding.close_rewarded_onboarding()
    rewarded_promo_onboarding.element_invisible(InterstitialLocators.MODAL_AD_CROSS, 1)
    if not driver.is_mobile:  # На тачах не приходит метрика, задача GAMES-28905
        wait_metrika_request_sent(driver, in_url='close_button_click')


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip promo
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Событие shorcut_promo_click при клике в кнопку выноса ярлыка в rewarded promo')
@allure.severity(severity_level='CRITICAL')
def test_mobile_metrika_rewarded_promo_onboarding_click_on_add_shortcut_button(
    driver, config, lang, rewarded_promo_onboarding
):
    rewarded_promo_onboarding.click_onboarding_btn()
    wait_metrika_request_sent(driver, in_url='shorcut_promo_click')
