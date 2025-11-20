import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from locators.adv_locators import InterstitialLocators
from pages.advertisement.fullscreen_adv_page import FullScreenModal
from data.adv_data import InterstitialAdvType
from data.flags import SKIP_GUARD
from data.games import GAME_WITH_ALL_PLATFORMS
from utilities.common.utils import get_expected_lang, locator_compound_builder
from data.services_config_data import MAIN_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from mapping.adv.interstitial_mapping import (
    test_open_ad_on_game_open_mapping,
    test_interstitial_adv_is_presented_mapping,
)
from pages.game_pages import GamePage
from utilities.common.adv_helpers import assert_adv_is_opened


@pytest.mark.sanity
@pytest.mark.not_for_headless
@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@allure.description(test_interstitial_adv_is_presented_mapping)
@pytest.mark.parametrize(
    'platform, orientation',
    [('desktop', ''), ('mobile', 'landscape'), ('mobile', 'portrait')],
    ids=['desktop', 'mobile_landscape', 'mobile_portrait'],
)
@allure.severity(severity_level='CRITICAL')
def test_interstitial_adv_is_presented(driver, config, platform, orientation):
    # этот тест специально оставлен для проверки рекламы на реальных блоках
    visible_modal_window_with_fullscreen_adv = locator_compound_builder(
        locator=InterstitialLocators.MODAL_ADV,
        data_to_add=[
            InterstitialLocators.MODAL_ADV_IS_VISIBLE,
            InterstitialLocators.MODAL_ADV_IS_BLURED,
            InterstitialLocators.MODAL_ADV_FULLSCREEN,
        ],
    )
    lang = get_expected_lang(driver)
    with allure.step('Открытие игры'):
        driver.get(config.start_url(lang=lang, game_id=GAME_WITH_ALL_PLATFORMS, params=SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
    # гард оставлен для проверки interstitial РСЯ на всех платформах
    game_page.close_guard_dialogue()
    adv = FullScreenModal(driver)
    adv_type = adv.get_interstitial_adv_type()
    assert (
        adv_type == InterstitialAdvType.RSYA or adv_type == InterstitialAdvType.PCODE
    ), f'Должны были получить РСЯ рекламу, но получили {adv_type}'
    if not driver.is_mobile:
        soft_assert = SoftAsserts()
        game_page.soft_check_common_elements_on_game_page(soft_assert=soft_assert)
        soft_assert.assert_all()
    game_page.check_mobile_header_not_displayed()
    adv.close_adv_by_type(adv_type)
    with allure.step('Проверка, что фуллскрин реклама закрылась'):
        game_page.element_invisible(visible_modal_window_with_fullscreen_adv)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_open_ad_on_game_open_mapping)
@allure.severity(severity_level='CRITICAL')
def test_open_ad_on_game_open(driver, config, final_search_for_adv_error):
    # этот тест специально оставлен для проверки рекламы на реальных блоках
    with allure.step('Открытие и инициализация страницы игры'):
        game_url = config.AD_CHECK_GAME_URL_OM_NOM_RUN
        driver.get(config.start_url(url=game_url, params=SKIP_SPLASH_SCREEN_WAIT | SKIP_GUARD))
        game_page = GamePage(driver)
    game_page.click_on_the_yandex_interstitial_desktop_ad()
    assert_adv_is_opened(driver, config, game_page)
