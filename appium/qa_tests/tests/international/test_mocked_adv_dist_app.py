import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.adv_data import GOOGLE_GPT_MOCK_PARAM, ADSENSE_STICKY_BLOCK_ID, ADSENSE_GPT_MOCK_PARAM, InterstitialAdvType
from data.services_config_data import NON_GEO_RESTRICTED_SERVICES, DISTRIB_SERVICES
from locators.sticky_banner_locators import StickyBannerLocators
from mapping.international.mocked_dist_app_adv_mapping import test_dist_app_page_displaying_ads_mapping
from pages.advertisement.fullscreen_adv_page import FullScreenModal
from pages.dist_app_page import DistAppPage
from pages.sticky_banner_desktop_pages import StickyBannerDesktop
from pages.sticky_banner_mobile_pages import StickyBannerMobile
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import insert_data_into_locator


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@allure.description(test_dist_app_page_displaying_ads_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_dist_app_page_displaying_ads(driver, config, platform):
    with allure.step(f'Открываем страницу /{driver.service_config.paths.dist_app}'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.DIST_APP_AD_CHECK_GAME,
                params=GOOGLE_GPT_MOCK_PARAM,
            )
        )
        dist_app_page = DistAppPage(driver)
    soft = SoftAsserts()
    dist_app_page.common_soft_check_elements_dist_app_page(soft_assert=soft)
    soft.assert_all()
    dist_app_page.wait_and_check_modal_ad(google_ad=True)
    with allure.step('Инициализация стики-баннеров'):
        sticky = StickyBannerDesktop(driver) if platform == 'desktop' else StickyBannerMobile(driver)
    sticky.wait_for_sticky_banners_loaded(google_ad=True, mock=True)


@pytest.mark.applicable_services(*DISTRIB_SERVICES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'orientation, game_id, expected_block_count',
    [('portrait', '182464', 1), ('landscape', '289722', 1), ('landscape', '290392', 2)],
)
@allure.description('Отображение стики рекламы')
def test_mobile_stcky_adv_view_reduced_dist_app(
    driver, config, final_search_for_adv_error, orientation, game_id, expected_block_count
):
    with allure.step('Переходим на страницу игры со sticky-рекламой'):
        url_to_go = (
            ServiceURLBuilder(config)
            .set_lang_query_params(driver.service_config.default_int_lang)
            .set_game_path(game_id, is_dist_app=True)
            .add_query_params(params=ADSENSE_GPT_MOCK_PARAM)
            .build()
        )
        driver.get(url_to_go)
        dist_app_page = DistAppPage(driver)
    adv = FullScreenModal(driver)
    adv_type = adv.get_interstitial_adv_type()
    assert adv_type == InterstitialAdvType.ADSENSE, f'Должны были получить Adsense рекламу, но получили {adv_type}'
    adv.close_adv_by_type(adv_type)
    with allure.step('Проверяем, что отобразилась sticky-реклама'):
        block_id = ADSENSE_STICKY_BLOCK_ID[orientation][driver.games_service]
        sticky_main_block_locator = insert_data_into_locator(StickyBannerLocators.STICKY_BANNER_ADSENSE_BLOCK, block_id)
        sticky_blocks = dist_app_page.get_visible_elements(sticky_main_block_locator, 20)
        assert (
            len(sticky_blocks) == expected_block_count
        ), f'Ожидали кол-во блоков - {expected_block_count}, а пришло {len(sticky_blocks)}'
