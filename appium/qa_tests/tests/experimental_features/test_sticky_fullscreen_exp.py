import json
import allure
import pytest

from data.flags import SKIP_GUARD
from data.services_config_data import DEFAULT_SERVICE_LIST, MAIN_SERVICES
from data.adv_data import GOOGLE_GPT_MOCK_PARAM

from pages.game_pages import GamePage
from pages.sticky_banner_desktop_pages import StickyBannerDesktop
from utilities.common.utils import get_rsya_adv_mocks_dict

"""В данном модуле размещены тесты на проверку экспериментальной фичи по отображению стики-баннеров в фулскрине на десктопе"""

EXP_FLAG = {'show_sticky_in_fullscreen_game_mode': True}


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@allure.description('Отображение рекламы в фулскрине')
def test_check_sticky_is_visible_in_fullscreen_mode(driver, config, final_search_for_adv_error):
    params = get_rsya_adv_mocks_dict().copy()
    params['flags'] = json.dumps(EXP_FLAG)
    with allure.step(
        'Переходим на страницу игры со sticky-рекламой (с вечным баннером - при падении проверять без него)'
    ):
        url_to_go = config.start_url(url=config.GAME_BATTLE_ROYALE, params={**params, **SKIP_GUARD})
        driver.get(url_to_go)
        game_page = GamePage(driver)
    with allure.step('Проверяем, что в фулскрине стики-баннеры продолжают отображаться'):
        game_page.click_fullscreen_button()
        sticky = StickyBannerDesktop(driver)
        sticky.wait_for_sticky_banners_loaded()
    with allure.step(
        'Проверяем, что при выходе из полноэкранного режима отображается реклама sticky и она кликабельна'
    ):
        game_page.click_fullscreen_button()
        sticky.wait_for_sticky_banners_loaded()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.slow
@allure.severity(severity_level='NORMAL')
@allure.description('Отображение стики-рекламы в фулскрине')
def test_sticky_is_visible_in_fullscreen_mode(driver, config, final_search_for_adv_error):
    params = GOOGLE_GPT_MOCK_PARAM.copy()
    params['flags'] = json.dumps(EXP_FLAG)

    with allure.step('Переходим на страницу игры со sticky-рекламой с Google моками и фейкгео'):
        url_to_go = config.start_url(
            lang=driver.service_config.default_int_lang, url=config.GAME_BATTLE_ROYALE, params={**params, **SKIP_GUARD}
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    with allure.step('Проверяем, что в фулскрине стики-баннеры продолжают отображаться'):
        game_page.click_fullscreen_button()
        sticky = StickyBannerDesktop(driver)
        sticky.wait_for_sticky_banners_loaded(google_ad=True, mock=True)
    with allure.step(
        'Проверяем, что при выходе из полноэкранного режима отображается реклама sticky и она кликабельна'
    ):
        game_page.click_fullscreen_button()
        sticky.wait_for_sticky_banners_loaded(google_ad=True, mock=True)
