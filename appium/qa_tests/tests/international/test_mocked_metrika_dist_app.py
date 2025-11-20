import allure
import pytest

from locators.adv_locators import InterstitialLocators
from locators.sticky_banner_locators import StickyBannerLocators
from pages.advertisement.fullscreen_adv_page import FullScreenModal
from pages.dist_app_page import DistAppPage
from utilities.common.utils import insert_data_into_locator
from utilities.metrika.request_and_metrika import check_multiple_logs_by_regex
from data.adv_data import ADSENSE_GPT_MOCK_PARAM, ADSENSE_STICKY_BLOCK_ID, InterstitialAdvType
from data.services_config_data import DISTRIB_SERVICES


@pytest.mark.applicable_services(*DISTRIB_SERVICES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@allure.description('Метрика стики рекламы на урезанной dist-app странице')
def test_mobile_metrika_adsense_stky_on_reduced_dist_app(driver, config, final_search_for_adv_error):
    events_to_check = ['adv_request', 'adv_response', 'adv_try_open', 'adv_show', 'adv_demand']
    expected_pattern = 'type={}/app_id=182464/tag=sticky.*?provider=adsense'
    with allure.step('Переходим на страницу игры с рекламой FS'):
        url_to_go = config.start_url(
            lang=driver.service_config.default_int_lang,
            url=config.DIST_APP_DISTRIBUTION_GAME,
            params={'debug-mode': 1} | ADSENSE_GPT_MOCK_PARAM,
        )
        driver.get(url_to_go)
        game_page = DistAppPage(driver)
    adv = FullScreenModal(driver)
    adv_type = adv.get_interstitial_adv_type()
    assert adv_type == InterstitialAdvType.ADSENSE, f'Должны были получить Adsense рекламу, но получили {adv_type}'
    adv.close_adv_by_type(adv_type)
    with allure.step('Проверяем, что стики отображаются'):
        game_page.get_visible_element(
            insert_data_into_locator(
                StickyBannerLocators.STICKY_BANNER_ADSENSE_BLOCK,
                ADSENSE_STICKY_BLOCK_ID['portrait'][driver.games_service],
            )
        )
    check_multiple_logs_by_regex(driver, pattern=expected_pattern, events_to_check=events_to_check)


@pytest.mark.applicable_services(*DISTRIB_SERVICES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@allure.description('Метрика интерстишл рекламы на урезанной dist-app странице')
def test_mobile_metrika_adsense_interstitial_on_reduced_dist_app(driver, config, final_search_for_adv_error):
    events_to_check = ['adv_request', 'adv_response', 'adv_try_open', 'adv_show', 'adv_demand', 'adv_close']
    expected_pattern = 'type={}/tag=interstitial.*?provider=adsense_responsive'
    with allure.step('Переходим на страницу игры с рекламой FS'):
        url_to_go = config.start_url(
            lang=driver.service_config.default_int_lang,
            url=config.DIST_APP_DISTRIBUTION_GAME,
            params={'debug-mode': 1} | ADSENSE_GPT_MOCK_PARAM,
        )
        driver.get(url_to_go)
        game_page = DistAppPage(driver)
    with allure.step('Проверяем, что interstitial adsense отобразился'):
        adv = FullScreenModal(driver)
        adv_type = adv.get_interstitial_adv_type()
        assert adv_type == InterstitialAdvType.ADSENSE, f'Должны были получить Adsense рекламу, но получили {adv_type}'
    with allure.step('Закрытие interstitial adsense'):
        adv.close_adv_by_type(adv_type)
    with allure.step('Проверяем, что не отображается adsense fullscreen'):
        game_page.element_invisible(InterstitialLocators.ADSENSE_FULLSCREEN_ADV)
    check_multiple_logs_by_regex(driver, pattern=expected_pattern, events_to_check=events_to_check)
