import allure
import pytest

from data.services_config_data import DISTRIB_SERVICES
from pages.advertisement.fullscreen_adv_page import FullScreenModal
from pages.dist_app_page import DistAppPage


@pytest.mark.applicable_services(*DISTRIB_SERVICES)
@pytest.mark.not_for_headless
@allure.description('Переход по интерстишл рекламе')
@allure.severity(severity_level='CRITICAL')
def test_mobile_adsense_interstitial_click_on_reduced_dist_app(driver, config, final_search_for_adv_error):
    with allure.step('Переходим на страницу игры с рекламой FS'):
        url_to_go = config.start_url(
            lang=driver.service_config.default_int_lang,
            url=config.DIST_APP_DISTRIBUTION_GAME,
            params={'flags': '{"splash_screen_time_limit":1}'},
        )
        driver.get(url_to_go)
        DistAppPage(driver)
    FullScreenModal(driver).click_on_the_adsense_interstitial_ad(config)
