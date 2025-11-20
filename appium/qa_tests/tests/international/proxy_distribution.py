import json

import allure
import pytest

from data.adv_data import (
    RISKY_DISTRIBUTION_PARAMS_WITH_CLID,
    DISTRIBUTION_PARAMS,
    DISTRIBUTION_BLOCK_ID,
    RISKY_DISTRIBUTION_BLOCK_ID,
    LOG_FOR_DISTRIBUTION_CATALOG,
    LOG_FOR_RISKY_DISTRIBUTION_CATALOG,
    LOG_FOR_DISTRIBUTION_INTERSTITIAL,
    LOG_FOR_RISKY_DISTRIBUTION_INTERSTITIAL,
    LOG_FOR_DISTRIBUTION_STICKY,
    LOG_FOR_RISKY_DISTRIBUTION_STICKY,
    LOG_FOR_DISTRIBUTION_REWARDED,
    LOG_FOR_RISKY_DISTRIBUTION_REWARDED,
)
from data.flags import SKIP_GUARD
from data.langs_domains import LANG_EN
from data.services_config_data import ServiceNames, MAIN_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT, DISTRIBUTION_SAMPLES, PARTNERS_SAMPLES
from data.user_agents.transsion_ua import TRANSSION_USER_AGENT_MOBILE
from locators.adv_locators import InterstitialLocators
from locators.sticky_banner_locators import StickyBannerLocators
from mapping.international.proxy_distribution_mapping import (
    test_distribution_block_in_catalogue_mapping,
    test_distribution_block_in_game_interstitial_adv_mapping,
    test_distribution_block_in_game_stcky_adv_mapping,
    test_distribution_block_in_game_rewarded_adv_mapping,
    test_uaas_usersplit_get_in_samples_mapping,
    test_mobile_transsion_partner_not_in_samples_mapping,
    test_uaas_usersplit_not_get_in_samples_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage
from pages.sticky_banner_desktop_pages import StickyBannerDesktop
from pages.sticky_banner_mobile_pages import StickyBannerMobile
from utilities.catalogue.utils import open_catalogue_page_by_place
from utilities.common.adv_helpers import check_adv_logs_have_expected_adv_block_id
from utilities.common.utils import set_user_agent
from utilities.distribution.utils import delete_exp_cookies, get_sample_console_info, update_iframe_url
from utilities.metrika.request_and_metrika import get_specific_console_log


@pytest.mark.applicable_services(*MAIN_SERVICES)  # на 20 доменах нет дистрибуции
@pytest.mark.not_for_headless
@allure.description(test_distribution_block_in_catalogue_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'distr_params, expected_log, distribution_type',
    [
        (DISTRIBUTION_PARAMS, LOG_FOR_DISTRIBUTION_CATALOG, DISTRIBUTION_BLOCK_ID),
        (RISKY_DISTRIBUTION_PARAMS_WITH_CLID, LOG_FOR_RISKY_DISTRIBUTION_CATALOG, RISKY_DISTRIBUTION_BLOCK_ID),
    ],
    ids=['utm_distrib', 'risky_distribution'],
)
def test_distribution_block_in_catalogue(
    driver, config, final_search_for_adv_error, distr_params, expected_log, distribution_type, platform
):
    catalogue_distribution_block = f'/{distribution_type}/{platform}/catalog'
    place = 'main_feed'

    catalogue_page = open_catalogue_page_by_place(
        driver, config, place, lang=driver.service_config.default_int_lang, params=distr_params
    )

    catalogue_page.check_google_adv_with_retries(block_number=2)
    catalogue_page.check_adv_block_placement_in_feed(place)

    check_adv_logs_have_expected_adv_block_id(
        driver, expected_log_type=expected_log, expected_adv_block_id=catalogue_distribution_block
    )


@pytest.mark.applicable_services(*MAIN_SERVICES)  # на 20 доменах нет дистрибуции
@pytest.mark.not_for_headless
@allure.description(test_distribution_block_in_game_interstitial_adv_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'distr_params, expected_log, distribution_type',
    [
        (DISTRIBUTION_PARAMS, LOG_FOR_DISTRIBUTION_INTERSTITIAL, DISTRIBUTION_BLOCK_ID),
        (RISKY_DISTRIBUTION_PARAMS_WITH_CLID, LOG_FOR_RISKY_DISTRIBUTION_INTERSTITIAL, RISKY_DISTRIBUTION_BLOCK_ID),
    ],
    ids=['utm_distrib', 'risky_distribution'],
)
def test_distribution_block_in_game_interstitial_adv(
    driver, config, platform, final_search_for_adv_error, distr_params, expected_log, distribution_type
):
    distribution_interstitial = f'/{distribution_type}/{platform}/interstitial_banner'
    params = {
        **distr_params,
        'flags': json.dumps({'fullscreen_google_instream_ads': False}),
    }
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.GAME_URL_MINING_EMPIRE_COM,
                params={**params, **SKIP_GUARD},
            )
        )
        game_page = GamePage(driver)
    with allure.step('Проверка отображения interstitial рекламы'):
        game_page.get_visible_element(InterstitialLocators.FULLSCREEN_ADV_CLOSE_BUTTON_GOOGLE, timeout=15)
    check_adv_logs_have_expected_adv_block_id(
        driver, expected_log_type=expected_log, expected_adv_block_id=distribution_interstitial
    )


@pytest.mark.applicable_services(*MAIN_SERVICES)  # на 20 доменах нет дистрибуции
@pytest.mark.not_for_headless
@allure.description(test_distribution_block_in_game_stcky_adv_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'platform, sticky_class, locator, game_id, sticky_type',
    [
        ('desktop', StickyBannerDesktop, None, 166420, 'sticky_right_sidebar'),
        (
            'mobile',
            StickyBannerMobile,
            StickyBannerLocators.STICKY_BANNER_GOOGLE_MOBILE_PORTRAIT,
            166420,
            'portrait_sticky_high',
        ),
        (
            'mobile',
            StickyBannerMobile,
            StickyBannerLocators.STICKY_BANNER_GOOGLE_MOBILE_LANDSCAPE_UPPER,
            194543,
            'landscape_sticky',
        ),
        (
            'mobile',
            StickyBannerMobile,
            StickyBannerLocators.STICKY_BANNER_GOOGLE_MOBILE_LANDSCAPE,
            99195,
            'landscape_sticky',
        ),
    ],
    ids=['desktop', 'mobile_portrait', 'mobile_landscape_above', 'mobile_landscape_below'],
)
@pytest.mark.parametrize(
    'distr_params, expected_log, distribution_type',
    [
        (DISTRIBUTION_PARAMS, LOG_FOR_DISTRIBUTION_STICKY, DISTRIBUTION_BLOCK_ID),
        (RISKY_DISTRIBUTION_PARAMS_WITH_CLID, LOG_FOR_RISKY_DISTRIBUTION_STICKY, RISKY_DISTRIBUTION_BLOCK_ID),
    ],
    ids=['utm_distrib', 'risky_distribution'],
)
def test_distribution_block_in_game_stcky_adv(
    driver,
    config,
    final_search_for_adv_error,
    distr_params,
    expected_log,
    distribution_type,
    platform,
    sticky_class,
    locator,
    game_id,
    sticky_type,
):
    expected_adv_block_id = f'/{distribution_type}/{platform}/{sticky_type}'
    expected_log = expected_log.format(game_id)
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                game_id=game_id,
                params={**distr_params, **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT},
            )
        )
        GamePage(driver)
    sticky = sticky_class(driver)
    sticky_wait_params = {'google_ad': True}
    if driver.is_mobile:
        sticky_wait_params.update({'specific_google_locator': locator})
    sticky.wait_for_sticky_banners_loaded(**sticky_wait_params)

    check_adv_logs_have_expected_adv_block_id(
        driver, expected_log_type=expected_log, expected_adv_block_id=expected_adv_block_id
    )


@pytest.mark.applicable_services(*MAIN_SERVICES)  # на 20 доменах нет дистрибуции
@pytest.mark.not_for_headless
@allure.description(test_distribution_block_in_game_rewarded_adv_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'distr_params, expected_log, distribution_type',
    [
        (DISTRIBUTION_PARAMS, LOG_FOR_DISTRIBUTION_REWARDED, DISTRIBUTION_BLOCK_ID),
        (RISKY_DISTRIBUTION_PARAMS_WITH_CLID, LOG_FOR_RISKY_DISTRIBUTION_REWARDED, RISKY_DISTRIBUTION_BLOCK_ID),
    ],
    ids=['utm_distrib', 'risky_distribution'],
)
@pytest.mark.slow
def test_distribution_block_in_game_rewarded_adv(
    driver, config, platform, final_search_for_adv_error, distr_params, expected_log, distribution_type
):
    distribution_rewarded = f'/{distribution_type}/{platform}/rewarded_banner'
    params = {
        **distr_params,
        **SKIP_SPLASH_SCREEN_WAIT,
        **SKIP_GUARD,
    }
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(lang=driver.service_config.default_int_lang, url=config.GAME_URL_1212, params=params)
        )
        game_page = GamePage(driver)
    game_page.trigger_rewarded_ad()
    game_page.try_to_catch_international_rewarded_block_1212()
    check_adv_logs_have_expected_adv_block_id(
        driver, expected_log_type=expected_log, expected_adv_block_id=distribution_rewarded
    )


@pytest.mark.applicable_services(*MAIN_SERVICES)  # на 20 доменах нет дистрибуции
@allure.severity(severity_level='CRITICAL')
@allure.description(test_uaas_usersplit_get_in_samples_mapping)
def test_uaas_usersplit_get_in_samples(driver, config):
    expected_log = 'distribTestIds exist'
    with allure.step('Стираем куку экспериментов и открываем каталог'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang))
        delete_exp_cookies(driver)
        driver.refresh()
        CataloguePage(driver)
    get_sample_console_info(driver, samples=DISTRIBUTION_SAMPLES)
    get_specific_console_log(driver, expected_log=expected_log)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # transsion only in yandex
@allure.severity(severity_level='CRITICAL')
@allure.description(test_mobile_transsion_partner_not_in_samples_mapping)
def test_mobile_transsion_partner_not_in_samples(driver, config):
    with allure.step('Открываем каталог под UA Transsion'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang))
        delete_exp_cookies(driver)
        set_user_agent(config, driver, TRANSSION_USER_AGENT_MOBILE)
        driver.refresh()
        CataloguePage(driver)
    get_sample_console_info(driver, samples=DISTRIBUTION_SAMPLES)
    get_specific_console_log(driver, expected_log='distribTestIds not exist')

    get_sample_console_info(driver, samples=PARTNERS_SAMPLES)
    get_specific_console_log(driver, expected_log='distribTestIds exist')


@pytest.mark.applicable_services(ServiceNames.PLAYHOP)
@pytest.mark.parametrize('lang', [LANG_EN])
@allure.description(test_uaas_usersplit_not_get_in_samples_mapping)
@allure.severity(severity_level='CRITICAL')
def test_uaas_usersplit_not_get_in_samples(driver, lang, config, open_distribution_catalogue):
    expected_log = 'distribTestIds not exist'
    url_to_replace = config.start_url(lang=lang)
    with allure.step('Стираем куку экспериментов и открываем каталог Sport-express'):
        delete_exp_cookies(driver)
        driver.refresh()
        update_iframe_url(driver, url_to_replace)
        CataloguePage(driver)
    get_sample_console_info(driver, samples=DISTRIBUTION_SAMPLES)
    get_specific_console_log(driver, expected_log=expected_log)
