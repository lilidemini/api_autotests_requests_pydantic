import json
import time

import allure
import pytest
from selenium.common.exceptions import TimeoutException

from data.adv_data import (
    UTM_PARENT_API,
    UTM_PLAYGAMA,
    COC_COC_CLID,
    GOOGLE_STICKY_LANDSCAPE_BELOW_COORD,
    GOOGLE_STICKY_LANDSCAPE_ABOVE_COORD,
    GOOGLE_STICKY_PORTRAIT_BELOW_COORD,
    ADV_UNIVERSAL_BLOCKS,
    InterstitialAdvType,
    InternationalAdvTypes,
    GOOGLE_STICKY_DESKTOP_RIGHT_COORD,
    GOOGLE_STICKY_DESKTOP_LEFT_COORD,
)
from data.clid_gclid import (
    BEELINE_CLID,
)
from data.flags import SKIP_GUARD
from data.games import GAME_HEDGIES_APP_ID
from data.langs_domains import LANG_EN
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames, MAIN_SERVICES, NON_GEO_RESTRICTED_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from data.user_agents.partners_ua import BEELINE_UA
from locators.adv_locators import RewardedVideoLocators, InterstitialLocators
from locators.game_page_locators import GamePageLocators
from locators.promo_locators import PromoOnboardingLocators
from locators.sticky_banner_locators import StickyBannerLocators
from locators.external_elements_locators import ExternalElementsLocators
from mapping.international.proxy_game_adv_mapping import (
    test_ad_rewarded_1212_mapping,
    test_delayed_display_of_ad_controls_mapping,
    test_sticky_adv_is_clickable_and_redirect_to_new_tab_mapping,
    test_interstitial_ad_with_no_adv_mapping,
    test_interstitial_ad_is_visible_mapping,
    test_mobile_stcky_adv_is_clickable_and_redirect_to_new_tab_mapping,
    test_no_adv_with_partner_utm_mapping,
    test_no_interstitial_and_stcky_adv_for_account_without_ads_mapping,
    test_interstitial_instream_go_to_advertisers_website_mapping,
    test_interstitial_waterfall_instream_mapping,
    test_interstitial_prebid_timeout_between_show_mapping,
    test_interstitial_instream_timeout_between_show_mapping,
    test_ad_rewarded_instream_go_to_advertisers_website_mapping,
    test_ad_rewarded_instream_1212_mapping,
    test_ad_rewarded_instream_waterfall_to_prebid_mapping,
    test_ad_rewarded_instream_waterfall_to_yandex_mapping,
    test_ad_rewarded_instream_waterfall_to_promo_mapping,
    test_mobile_prebid_portrait_stcky_is_visible_with_different_heights_mapping,
    test_google_stcks_are_visible_mobile_tablet_landscape_mapping,
    test_mobile_promo_stcky_click_with_different_heights_mapping,
    test_promo_stcky_click_mapping,
)
from pages.advertisement.fullscreen_adv_page import FullScreenModal
from pages.advertisement.google_instream_page import GoogleInstream
from pages.game_pages import GamePage
from pages.promo_pages import PromoOnboarding
from pages.sticky_banner_desktop_pages import StickyBannerDesktop
from pages.sticky_banner_mobile_pages import StickyBannerMobile
from utilities.common.adv_helpers import assert_adv_is_opened, get_flag_for_test_adv_blocks
from utilities.metrika.request_and_metrika import get_log_by_regex
from utilities.common.string_methods import merge_flags
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import (
    set_user_agent,
)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.proxy_adv_sanity
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_ad_rewarded_1212_mapping)
@allure.severity(severity_level='CRITICAL')
def test_ad_rewarded_1212(driver, config, platform, final_search_for_adv_error):
    # этот тест специально оставлен для проверки на реальных блоках rewarded
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.GAME_URL_1212,
                params=SKIP_SPLASH_SCREEN_WAIT,
            )
        )
        game_page = GamePage(driver)
    # гард оставлен специально, чтобы тестировать межнар rewarded с гардом
    game_page.close_guard_dialogue()
    game_page.click_rewarded_video_1212()
    game_page.try_to_catch_international_rewarded_block_1212()
    game_page.close_international_rewarded_video_button()
    assert game_page.get_gifts_blocks_list_1212(), 'Подарок не был получен после просмотра ревардед рекламы'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.description(test_delayed_display_of_ad_controls_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_delayed_display_of_ad_controls(driver, config, platform, final_search_for_adv_error):
    close_button_locator = InterstitialLocators.FULLSCREEN_ADV_CLOSE_BUTTON_GOOGLE
    close_button_hidden_locator = InterstitialLocators.FULLSCREEN_ADV_CLOSE_BUTTON_GOOGLE_HIDDEN
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
                params=get_flag_for_test_adv_blocks(InternationalAdvTypes.INTERSTITIAL),
            )
        )
        game_page = GamePage(driver)
    # гард оставлен специально, чтобы тестировать межнар interstitial с гардом
    game_page.close_guard_dialogue()
    with allure.step('Ожидаем видимый плейсхолдер, спиннер и невидимую кнопку закрытия'):
        game_page.get_visible_element(locator=InterstitialLocators.FULLSCREEN_ADV_PLACEHOLDER, timeout=20)
        game_page.get_visible_element(locator=close_button_hidden_locator)
    with allure.step('Ожидаем, что появилась кнопка закрытия - крестик'):
        try:
            game_page.get_visible_element(locator=InterstitialLocators.FULLSCREEN_PREBID_FRAME, timeout=15)
            game_page.element_clickable(locator=close_button_locator, timeout=5).click()
        except TimeoutException:
            with allure.step('Не смогли кликнуть на крестик'):
                ad_modal = (
                    InterstitialLocators.MODAL_AD_PCODE if platform == 'mobile' else InterstitialLocators.MODAL_ADV_YNDX
                )
                game_page.get_visible_element(locator=ad_modal)
                pytest.fail('Получили рекламу Яндекс')


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # disable_ads login только для яндекс
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.parametrize('lang', [LANG_EN])
@pytest.mark.parametrize(
    'platform, game_id, orientation',
    [
        ('desktop', '153785', ''),
        ('mobile', '274415', 'landscape'),
        ('mobile', '194543', 'landscape'),
        ('mobile', '99195', 'landscape'),
        ('mobile', '99195', 'portrait'),
        ('mobile', '186877', 'portrait'),
    ],
    ids=[
        'desktop',
        'mobile_landscape_right',
        'mobile_landscape_top',
        'mobile_landscape_down',
        'mobile_portrait_down',
        'mobile_portrait_top',
    ],
)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_no_interstitial_and_stcky_adv_for_account_without_ads_mapping)
def test_no_interstitial_and_stcky_adv_for_account_without_ads(
    driver, config, lang, login_and_disable_ads, platform, game_id, orientation
):
    with allure.step('Переходим на страницу игры'):
        driver.get(config.start_url(lang=lang, game_id=game_id, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
    with allure.step('Инициализация страницы игры'):
        game_page = GamePage(driver)
    game_page.check_no_sticky_is_displayed()
    game_page.no_fullscreen_adv_is_displayed()
    with allure.step('Ждем, что игра загрузилась без лишних кликов, спиннер - как индикатор загруженной игры'):
        game_page.element_invisible(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_SPINNER, timeout=15)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.proxy_adv_sanity
@allure.severity(severity_level='CRITICAL')
@allure.description(test_sticky_adv_is_clickable_and_redirect_to_new_tab_mapping)
@pytest.mark.parametrize(
    'lang, stcky_position',
    [
        (LANG_EN, GOOGLE_STICKY_DESKTOP_RIGHT_COORD),
        ('es', GOOGLE_STICKY_DESKTOP_RIGHT_COORD),
        ('de', GOOGLE_STICKY_DESKTOP_RIGHT_COORD),
        ('ar', GOOGLE_STICKY_DESKTOP_LEFT_COORD),
    ],
    ids=['stcky_right_en', 'stcky_right_es', 'stcky_right_de', 'stcky_left_ar'],
)
def test_sticky_adv_is_clickable_and_redirect_to_new_tab(
    driver, config, final_search_for_adv_error, lang, stcky_position
):
    # этот тест специально оставлен для проверки на реальных блоках стик
    with allure.step('Переходим на страницу игры со sticky-рекламой'):
        url_to_go = config.start_url(lang=lang, game_id=GAME_HEDGIES_APP_ID)
        driver.get(url_to_go)
        game_page = GamePage(driver)
    # гард оставлен специально, чтобы тестировать межнар стики с гардом
    game_page.close_guard_dialogue()
    with allure.step('Проверяем, что отобразилась sticky-реклама Google'):
        sticky = StickyBannerDesktop(driver)
        sticky.wait_for_sticky_banners_loaded(google_ad=True)
        sticky.check_sticky_not_empty()
        sticky.check_sticky_banners_position(sticky.sticky_banners, *stcky_position, max_allow_distance=5)
    sticky.click_sticky_with_retries_and_check_adv_tab(config)


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.proxy_adv_sanity
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'orientation, game_id, locator, stcky_position, max_allow_distance',
    [
        (
            'portrait',
            166420,
            StickyBannerLocators.STICKY_BANNER_GOOGLE_MOBILE_PORTRAIT,
            GOOGLE_STICKY_PORTRAIT_BELOW_COORD,
            16,
        ),
        (
            'landscape',
            255242,
            StickyBannerLocators.STICKY_BANNER_GOOGLE_MOBILE_LANDSCAPE,
            GOOGLE_STICKY_LANDSCAPE_BELOW_COORD,
            5,
        ),
        (
            'landscape',
            194543,
            StickyBannerLocators.STICKY_BANNER_GOOGLE_MOBILE_LANDSCAPE_UPPER,
            GOOGLE_STICKY_LANDSCAPE_ABOVE_COORD,
            5,
        ),
    ],
    ids=['portrait-stcky_below', 'landscape-stcky_below', 'landscape-stcky_above'],
)
@allure.description(test_mobile_stcky_adv_is_clickable_and_redirect_to_new_tab_mapping)
def test_mobile_stcky_adv_is_clickable_and_redirect_to_new_tab(
    driver, config, final_search_for_adv_error, orientation, game_id, locator, stcky_position, max_allow_distance
):
    # этот тест специально оставлен для проверки на реальных блоках стик
    with allure.step('Переходим на страницу игры со sticky-рекламой'):
        url_to_go = config.start_url(lang=driver.service_config.default_int_lang, game_id=game_id)
        driver.get(url_to_go)
        game_page = GamePage(driver)
    # гард оставлен специально, чтобы тестировать межнар стики с гардом
    game_page.close_guard_dialogue()
    game_page.close_ad_or_continue()
    with allure.step('Проверяем, что отобразилась sticky-реклама Google'):
        sticky = StickyBannerMobile(driver)
        sticky.wait_for_sticky_banners_loaded(google_ad=True, specific_google_locator=locator)
        sticky.check_sticky_banners_position(
            sticky.sticky_banners, *stcky_position, max_allow_distance=max_allow_distance
        )
    sticky.click_sticky_with_retries_and_check_adv_tab(config)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.proxy_adv_sanity
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_interstitial_ad_is_visible_mapping)
def test_interstitial_ad_is_visible(
    driver, config, platform, final_search_for_adv_error
):  # этот тест выбран, для тестирования реальных блоков
    lang = driver.service_config.default_int_lang
    with allure.step('Переходим на страницу игры с рекламой FS'):
        url_to_go = config.start_url(
            lang=lang, url=config.AD_CHECK_GAME_URL_OM_NOM_RUN, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    game_page.wait_and_check_modal_ad(google_ad=True)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # onboarding only in yandex
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_interstitial_ad_with_no_adv_mapping)
def test_interstitial_ad_with_no_adv(driver, config, platform):
    with allure.step('Переходим на страницу игры с prebid interstitial'):
        flags_params = json.dumps(
            {
                'prebid_custom_block': '123',
                'fullscreen_google_instream_ads': False,
                'adv-blocks': {'desktop': {'fullscreen': 'R-A-123456'}, 'mobile': {'fullscreen': 'R-A-123456'}},
                'splash_screen_time_limit': 1,
            }
        )
        url_to_go = config.start_url(
            lang=driver.service_config.default_int_lang,
            url=config.GAME_URL_SKY_RACE,
            params={'flags': flags_params, **SKIP_GUARD},
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    game_page.no_fullscreen_adv_is_displayed()
    with allure.step('Проверка, что отобразилось промо'):
        game_page.get_visible_element(PromoOnboardingLocators.PROMO_ONBOARDING)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # партнерский UTM только для Yandex и Playhop
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_no_adv_with_partner_utm_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('params', [UTM_PARENT_API, UTM_PLAYGAMA, COC_COC_CLID])
def test_no_adv_with_partner_utm(driver, config, final_search_for_adv_error, platform, params):
    with allure.step('Переходим на страницу игры с рекламой FS'):
        url_to_go = config.start_url(
            url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
            params=params | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            lang=driver.service_config.default_int_lang,
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    game_page.no_fullscreen_adv_is_displayed()
    with allure.step('Отсутствие стики'):
        game_page.element_invisible(StickyBannerLocators.STICKY_BANNER)
        game_page.element_invisible(GamePageLocators.HEADER_DISABLE_ADV_BUTTON)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description('Отсутствие рекламы для клида и UA Beeline')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'platform, ua',
    [
        ('desktop', BEELINE_UA['BEELINE_DESKTOP']),
        ('mobile', BEELINE_UA['BEELINE_MOBILE']),
    ],
    ids=['desktop', 'mobile'],
)
def test_no_adv_for_beeline(driver, config, final_search_for_adv_error, platform, ua):
    with allure.step('Переходим на страницу игры с рекламой FS'):
        url_to_go = config.start_url(
            url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
            params={'clid': BEELINE_CLID, **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT},
            lang=driver.service_config.default_int_lang,
        )
        set_user_agent(config, driver, ua)
        driver.get(url_to_go)
        game_page = GamePage(driver)
    game_page.no_fullscreen_adv_is_displayed()
    with allure.step('Отсутствие стики'):
        game_page.element_invisible(StickyBannerLocators.STICKY_BANNER)
        game_page.element_invisible(GamePageLocators.HEADER_DISABLE_ADV_BUTTON)


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@allure.description(test_interstitial_instream_go_to_advertisers_website_mapping)
@pytest.mark.slow
@pytest.mark.proxy_adv_sanity
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
def test_interstitial_instream_go_to_advertisers_website(driver, config, final_search_for_adv_error):
    # этот тест выбран для тестирования инстрима на реальном блоке
    new_instream_show_interval = 10
    flags_params = {
        'adv_interstitial_google_instream_show_interval': new_instream_show_interval * 1000,
        'new_adv_interval': new_instream_show_interval * 1000,
        'splash_screen_time_limit': 1,
    }
    instream_params = json.dumps(flags_params)

    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.BUBBLE_CLASSIC,
                params={'flags': instream_params, **SKIP_GUARD},
            )
        )
        game_page = GamePage(driver)
    type_of_adv = game_page.close_any_fullscreen_ad()
    assert (
        type_of_adv != InterstitialAdvType.INSTREAM
    ), 'Получили Google Instream рекламу на старте, произошло что-то нехорошее'
    with allure.step('Вызываем Interstitial рекламу, ожидаем Google Instream'):
        time.sleep(new_instream_show_interval + 1.5)  # добавил чуть бОльшее ожидание для надежности
        game_page.trigger_interstitial_ad()
        instream_adv = GoogleInstream(driver)
    with allure.step('Нажимаем на кнопку перехода на сайт рекламодателя'):
        instream_adv.click_button()
        assert_adv_is_opened(driver, config, game_page)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # проверяем водопад только на основных сервисах
@allure.description(test_interstitial_waterfall_instream_mapping)
@pytest.mark.slow
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'flags_to_add, expected_adv',
    [
        (
            {'prebid_custom_block': ADV_UNIVERSAL_BLOCKS[InternationalAdvTypes.INTERSTITIAL]['desktop']},
            InterstitialAdvType.GOOGLE,
        ),
        ({'prebid_custom_block': '1312312313'}, InterstitialAdvType.RSYA),
        (
            {
                'prebid_custom_block': '1312312313',
                'adv-block': {'fullscreen': 'none', 'rewarded': 'none', 'fullscreen_landscape': 'none'},
            },
            InterstitialAdvType.PROMO,
        ),
    ],
    ids=['to_prebid', 'to_rsya', 'to_promo'],
)
def test_interstitial_waterfall_instream(driver, config, final_search_for_adv_error, flags_to_add, expected_adv):
    if expected_adv == InterstitialAdvType.PROMO and driver.is_int_service:
        pytest.skip('Промо есть только на Яндекс.Играх')

    new_instream_show_interval = 10
    flags_params = {
        'adv_interstitial_google_instream_show_interval': new_instream_show_interval * 1000,
        'new_adv_interval': new_instream_show_interval * 1000,
        'adv_google_interstitial_retries': 10,
        'fullscreen_google_instream_ads': True,
        'fullscreen_google_instream_ads_custom_block': '123213',
        'splash_screen_time_limit': 1,
    }
    if flags_to_add:
        flags_params.update(flags_to_add)
    waterfall_params = json.dumps(flags_params)
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
                params={'flags': waterfall_params, **SKIP_GUARD},
            )
        )
        game_page = GamePage(driver)
    with allure.step(f'Вызываем Interstitial рекламу, ожидаем водопад на {expected_adv}'):
        game_page.trigger_interstitial_ad()
        type_of_adv = FullScreenModal(driver).get_interstitial_adv_type()
        assert type_of_adv == expected_adv, f'Ожидали водопад на {expected_adv} рекламу, но получили: {type_of_adv}'


@pytest.mark.applicable_services(*MAIN_SERVICES)  # проверяем водопад только на основных сервисах
@allure.description(test_interstitial_prebid_timeout_between_show_mapping)
@pytest.mark.slow
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
def test_interstitial_prebid_timeout_between_show(driver, config, final_search_for_adv_error):
    new_adv_show_interval = 20
    flags_params = {
        'adv_interstitial_prebid_tgo_show_timeout': new_adv_show_interval * 1000 * 2,
        'new_adv_interval': new_adv_show_interval * 1000,
        'fullscreen_google_instream_ads': False,
    }
    params = get_flag_for_test_adv_blocks(InternationalAdvTypes.INTERSTITIAL)
    merged_params = merge_flags(params, flags_params)
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
                params=merged_params | SKIP_GUARD,
            )
        )
        game_page = GamePage(driver)
    adv_type = game_page.close_any_fullscreen_ad()
    assert adv_type == InterstitialAdvType.GOOGLE, f'Не получили prebid-рекламу, полученный тип {adv_type}'
    time.sleep(new_adv_show_interval)
    with allure.step('Вызываем Interstitial рекламу, ожидая водопад на РСЯ или Промо'):
        game_page.trigger_interstitial_ad()
        type_of_adv = game_page.close_any_fullscreen_ad()
        assert type_of_adv in [
            InterstitialAdvType.RSYA,
            InterstitialAdvType.PROMO,
        ], f'Ожидали получить рекламу РСЯ или Промо, но получили: {type_of_adv}'
    time.sleep(new_adv_show_interval)
    with allure.step('Вызываем Interstitial рекламу'):
        game_page.trigger_interstitial_ad()
        type_of_adv = game_page.close_any_fullscreen_ad()
        assert type_of_adv == InterstitialAdvType.GOOGLE, f'Не получили prebid-рекламу, полученный тип {adv_type}'
    assert adv_type == InterstitialAdvType.GOOGLE, f'Не получили prebid-рекламу, полученный тип {adv_type}'


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились, что хватит проверки только на MAIN сервисах
@allure.description(test_interstitial_instream_timeout_between_show_mapping)
@pytest.mark.slow
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
def test_interstitial_instream_timeout_between_show(driver, config, final_search_for_adv_error):
    new_adv_show_interval = 20
    instream_delay = 15
    flags_params = {
        'adv_interstitial_google_instream_show_timeout': new_adv_show_interval * 1000 * 2.5,
        'new_adv_interval': new_adv_show_interval * 1000,
    }
    universal_blocks = get_flag_for_test_adv_blocks(InternationalAdvTypes.INSTREAM, InternationalAdvTypes.INTERSTITIAL)
    full_flags = merge_flags(universal_blocks, flags_params)
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.BUBBLE_CLASSIC,
                params=full_flags,
            )
        )
        game_page = GamePage(driver)
    time.sleep(instream_delay)
    # гард в этом тесте нужен
    game_page.close_guard_dialogue()
    type_of_adv = game_page.close_any_fullscreen_ad()
    assert type_of_adv == InterstitialAdvType.INSTREAM, f'Не получили instream рекламу, полученный тип {type_of_adv}'
    time.sleep(new_adv_show_interval)
    with allure.step('Вызываем Interstitial рекламу, ожидая prebid'):
        game_page.trigger_interstitial_ad()
    type_of_adv = game_page.close_any_fullscreen_ad()
    assert type_of_adv == InterstitialAdvType.GOOGLE, f'Не получили prebid рекламу, полученный тип {type_of_adv}'
    time.sleep(new_adv_show_interval)
    with allure.step('Вызываем Interstitial рекламу, ожидая instream'):
        game_page.trigger_interstitial_ad()
    type_of_adv = FullScreenModal(driver).get_interstitial_adv_type()
    assert type_of_adv == InterstitialAdvType.INSTREAM, f'Не получили instream рекламу, полученный тип {type_of_adv}'


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились, что хватит проверки только на MAIN сервисах
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_ad_rewarded_instream_1212_mapping)
@allure.severity(severity_level='CRITICAL')
def test_ad_rewarded_instream_1212(driver, config, final_search_for_adv_error, get_rewarded_instream):
    google_instream, game_page = get_rewarded_instream
    google_instream.wait_countdown_and_close()
    driver.switch_to.default_content()
    assert game_page.get_gifts_blocks_list_1212(), 'Не смогли получить награду! Проверь руками!'


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились, что хватит проверки только на MAIN сервисах
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_ad_rewarded_instream_go_to_advertisers_website_mapping)
@allure.severity(severity_level='CRITICAL')
def test_ad_rewarded_instream_go_to_advertisers_website(
    driver, config, final_search_for_adv_error, get_rewarded_instream
):
    google_instream, game_page = get_rewarded_instream
    google_instream.click_universal_block_adv()
    assert_adv_is_opened(driver, config, game_page)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились, что хватит проверки только на MAIN сервисах
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_ad_rewarded_instream_waterfall_to_prebid_mapping)
@allure.severity(severity_level='CRITICAL')
def test_ad_rewarded_instream_waterfall_to_prebid(driver, config, final_search_for_adv_error):
    rewarded_attempts = 2
    flags_params = {
        'prebid_rewarded_block': '123',
        'fullscreen_google_instream_ads_custom_block': '123/123/123',
        'adv_rewarded_google_instream_show_interval': 30000,
    }
    universal_blocks = get_flag_for_test_adv_blocks(InternationalAdvTypes.INTERSTITIAL)
    merged_params = merge_flags(universal_blocks, flags_params)
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.GAME_URL_1212,
                params=merged_params | SKIP_GUARD,
                metrika_debug=True,
            )
        )
        game_page = GamePage(driver)
    with allure.step('Вызываем ревардед и ждем появления пребид рекламы (2 раза подряд)'):
        for _ in range(rewarded_attempts):
            game_page.click_rewarded_video_1212()
            game_page.get_visible_element(InterstitialLocators.FULLSCREEN_PREBID_FRAME, 30)
            game_page.element_clickable(InterstitialLocators.FULLSCREEN_ADV_CLOSE_BUTTON_GOOGLE).click()
            assert game_page.get_gifts_blocks_list_1212(), 'Не смогли получить награду! Проверь руками!'
            driver.switch_to.default_content()


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились, что хватит проверки только на MAIN сервисах
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_ad_rewarded_instream_waterfall_to_yandex_mapping)
@allure.severity(severity_level='CRITICAL')
def test_ad_rewarded_instream_waterfall_to_yandex(driver, config, final_search_for_adv_error):
    rewarded_attempts = 2
    flags_params = {
        'prebid_rewarded_block': '123',
        'prebid_custom_block': '123',
        'fullscreen_google_instream_ads_custom_block': '123/123/123',
        'adv_rewarded_google_instream_show_interval': 30000,
    }
    params = json.dumps(flags_params)
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.GAME_URL_1212,
                params={'flags': params, **SKIP_GUARD},
                metrika_debug=True,
            )
        )
        game_page = GamePage(driver)
    with allure.step('Вызываем ревардед и ждем появления РСЯ ревардед рекламы (2 раза подряд)'):
        for _ in range(rewarded_attempts):
            game_page.click_rewarded_video_1212()
            game_page.get_visible_element(RewardedVideoLocators.RV_YANDEX_BANNER, 30)
            game_page.wait_rewarded_video_button()
            game_page.close_rewarded_video_button_1212()
            assert game_page.get_gifts_blocks_list_1212(), 'Не смогли получить награду! Проверь руками!'
            driver.switch_to.default_content()


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # на playhop нет промо
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_ad_rewarded_instream_waterfall_to_promo_mapping)
@allure.severity(severity_level='CRITICAL')
def test_ad_rewarded_instream_waterfall_to_promo(driver, config, final_search_for_adv_error):
    rewarded_attempts = 2
    flags_params = {
        'prebid_rewarded_block': '123',
        'prebid_custom_block': '123',
        'fullscreen_google_instream_ads_custom_block': '123/123/123',
        'adv-block': {'rewarded': 'R-A-123456'},
        'adv_rewarded_google_instream_show_interval': 30000,
    }
    params = json.dumps(flags_params)
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.GAME_URL_1212,
                params={'flags': params, **SKIP_GUARD},
                metrika_debug=True,
            )
        )
        game_page = GamePage(driver)
    with allure.step('Вызываем ревардед и ждем появления промо ревардед рекламы (2 раза подряд)'):
        for _ in range(rewarded_attempts):
            game_page.click_rewarded_video_1212()
            game_page.get_visible_element(PromoOnboardingLocators.PROMO_ONBOARDING, 30)
            promo = PromoOnboarding(driver)
            promo.close_rewarded_onboarding()
            promo.element_invisible(InterstitialLocators.MODAL_AD_CROSS, 1)
            assert game_page.get_gifts_blocks_list_1212(), 'Не смогли получить награду! Проверь руками!'
            driver.switch_to.default_content()


@pytest.mark.applicable_services(*MAIN_SERVICES)  # решено не проверять на 20 доменах
@pytest.mark.not_for_headless
@pytest.mark.parametrize(
    'device_type, expected_heights',
    [('mobile_mini', [50, 56]), ('mobile', [100, 112])],
    ids=['mobile_mini', 'mobile'],
)
@allure.description(test_mobile_prebid_portrait_stcky_is_visible_with_different_heights_mapping)
@allure.severity(severity_level='CRITICAL')
def test_mobile_prebid_portrait_stcky_is_visible_with_different_heights(
    driver, config, device_type, expected_heights, final_search_for_adv_error
):
    expected_pattern = 'type=adv_show/app_id=166420/tag=sticky/.*?provider=google'
    with allure.step('Переходим на страницу игры'):
        url_to_go = config.start_url(
            lang=driver.service_config.default_int_lang,
            url=config.GAME_URL_MINING_EMPIRE_COM,
            params=get_flag_for_test_adv_blocks(InternationalAdvTypes.STICKY) | SKIP_GUARD,
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    game_page.close_any_fullscreen_ad()
    sticky = StickyBannerMobile(driver)
    sticky.wait_for_sticky_banners_loaded(google_ad=True)
    with allure.step('Проверяем наличие логов для prebid sticky'):
        assert get_log_by_regex(driver, expected_pattern), f'Лог {expected_pattern} не был найден в запросах.'
    game_page.check_container_height_stcky(expected_heights=expected_heights)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # решили не проверять планшеты на 20 доменах
@pytest.mark.not_for_headless
@allure.severity(severity_level='NORMAL')
@allure.description(test_google_stcks_are_visible_mobile_tablet_landscape_mapping)
def test_google_stcks_are_visible_mobile_tablet_landscape(driver, config, final_search_for_adv_error):
    """Тест проверяет отображение стики баннеров в планшетной верстке.
    В названии sticky заменил на stkcs, так как слово sticky, предположительно, некий триггер,
    который влияет на отображаемую вёрстку (в данном случае, вместо планшетной включалась десктопная"""
    game_id = 337616
    with allure.step('Переходим на страницу игры со стики-баннерами'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                game_id=game_id,
                params=get_flag_for_test_adv_blocks(InternationalAdvTypes.STICKY) | SKIP_GUARD,
            )
        )
        GamePage(driver)
    with allure.step('Проверяем наличие стики-контейнеров и контента внутри них в игре'):
        locator = StickyBannerLocators.STICKY_BANNER_GOOGLE_MOCKED_MOBILE_LANDSCAPE
        sticky = StickyBannerMobile(driver)
        sticky.wait_for_sticky_banners_loaded(google_ad=True, specific_google_locator=locator)
        sticky_content = driver.find_elements(*locator)
        assert len(sticky_content) == 3, f'Ожидали 3 стики-баннера, а получили {len(sticky_content)}.'
    with allure.step('Проверяем, что контент стиков отображается на экране'):
        for sticky in sticky_content:
            assert (
                sticky.is_displayed()
            ), 'В контейнере стики-баннера нет контента. Рекомендуется изучить логи на наличие no_content'


@pytest.mark.parametrize(
    'platform , expected_heights',
    [
        ('mobile_mini', [50, 56]),
        ('mobile', [100, 112]),
    ],
    ids=[
        'mobile_mini',
        'mobile',
    ],
)
@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_mobile_promo_stcky_click_with_different_heights_mapping)
def test_mobile_promo_stcky_click_with_different_heights(driver, config, platform, expected_heights):
    flags_params = {'adv_types_disabled': 4, 'splash_screen_time_limit': 1}
    flags_params.update({'adv_sticky.promo.enabled': True})  # убрать при раскатке на тачи
    params = {
        'gptAdvMock': '{"emptyTimes":100,"renderTimeMs":100}',
        'flags': json.dumps(flags_params),
    }
    # флаги нужны для показа промо и чтобы не мешался фуллскрин
    expected_url = config.TOP_GAMES_TAG_COM if driver.games_service == ServiceNames.YANDEX else config.MAIN_URL

    with allure.step('Переходим на страницу игры с рекламой FS и sticky'):
        driver.get(
            config.start_url(
                url=config.GAME_URL_MINING_EMPIRE_COM,
                params=params | SKIP_GUARD,
                lang=driver.service_config.default_int_lang,
            )
        )
        game_page = GamePage(driver)
        game_page.wait_for_game_to_load(timeout=15)
    with allure.step('Проверяем, что блок отображается'):
        game_page.element_invisible(StickyBannerLocators.STICKY_BANNER_GOOGLE_SPINNER, 45)
        promo_banner = game_page.get_visible_element(
            StickyBannerLocators.STICKY_BANNER_PROMO_HORIZONTAL_PORTRAIT, timeout=10
        )
        game_page.check_container_height_stcky(expected_heights=expected_heights)
    with allure.step('Кликаем в блок'):
        promo_banner.click()
    game_page.wait_new_tab_opened_with_expected_url(expected_url)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_promo_stcky_click_mapping)
def test_promo_stcky_click(driver, config):
    flags_params = {'adv_types_disabled': 4}
    params = {
        'gptAdvMock': '{"emptyTimes":100,"renderTimeMs":100}',
        'flags': json.dumps(flags_params),
    }
    # флаги нужны для показа промо и чтобы не мешался фуллскрин
    expected_url = config.TOP_GAMES_TAG_COM if driver.games_service == ServiceNames.YANDEX else config.MAIN_URL
    # в случае запусков с флагами "очищаем" эталонный URL
    expected_url = ServiceURLBuilder(config, url=expected_url).remove_all_query_params().build()

    with allure.step('Переходим на страницу игры с рекламой FS и sticky'):
        driver.get(
            config.start_url(
                url=config.GAME_URL_MINING_EMPIRE_COM,
                params=params,
                lang=driver.service_config.default_int_lang,
            )
        )
        game_page = GamePage(driver)
    # гард оставлен специально, без него тест не стабильный
    game_page.close_guard_dialogue()
    with allure.step('Проверяем что блок с промо показывается и кликаем на него'):
        game_page.element_invisible(StickyBannerLocators.STICKY_BANNER_GOOGLE_SPINNER, 45)
        promo_banner = game_page.get_visible_element(StickyBannerLocators.STICKY_BANNER_PROMO_VERTICAL)
        promo_banner.click()
    game_page.wait_new_tab_opened_with_expected_url(expected_url)
