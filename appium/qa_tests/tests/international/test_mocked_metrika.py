import json
import time

import allure
import pytest

from data.flags import SKIP_GUARD, NO_INSTREAM_FLAG
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.sticky_banner_locators import StickyBannerLocators
from data.admitad import ADMITAD_WITH_CAMPAIGN_PARAMS, ADMITAD_WITH_CAMPAIGN_METRIKA
from data.adv_data import (
    GOOGLE_GPT_MOCK_PARAM,
    SFS_BLOCK_ID_DATA,
    PREROLL_LOG,
    CATALOGUE_BLOCK_ID_DATA,
)
from data.clid_gclid import CLID
from data.services_config_data import DEFAULT_SERVICE_LIST
from locators.adv_locators import CatalogueAdvLocators, InterstitialLocators
from mapping.international.mocked_metrika_mapping import (
    test_metrika_adv_logs_for_sticky_refresh_mapping,
    test_metrika_adv_sticky_mapping,
    test_metrika_google_interstitial_timeout_mapping,
    test_metrika_adv_fast_scroll_mapping,
    test_catalogue_adv_metrika_mapping,
    test_mobile_metrika_start_fullscreen_metrika_mapping,
    test_metrika_interstitial_preload_mapping,
    test_metrika_adv_response_rewarded_1212_mapping,
    test_ads_update_banners_in_catalogue_mapping,
    test_metrika_prebid_interstitial_mapping,
    test_prebid_stcky_start_auction_event_mapping,
)
from mapping.international.mocked_metrika_mapping import test_metrika_adv_show_mobile_tablet_landscape_mapping
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage
from pages.sticky_banner_desktop_pages import StickyBannerDesktop
from utilities.common.adv_helpers import check_adv_logs_have_expected_adv_block_id
from utilities.common.skip_testing_entity import skip_test_by_env
from utilities.common.utils import error_with_attach
from utilities.metrika.request_and_metrika import (
    get_specific_console_log,
    check_multiple_logs_by_regex,
    get_log_by_regex,
    get_metrika_logs,
    get_filtered_requests_by_regex,
    get_ad_seq_id_adv,
    get_metrika_requests_sent,
)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_metrika_adv_logs_for_sticky_refresh_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_adv_logs_for_sticky_refresh(driver, config):
    adv_type = ['adv_request', 'adv_try_open', 'adv_demand', 'adv_response', 'adv_show']
    expected_log = 'type={}/app_id=153785/tag=sticky'
    wait_time = 20
    params = {
        'flags': json.dumps(
            {
                'adv_sticky_banner_refresh_interval': 30000,
            }
        )
    }
    params.update(GOOGLE_GPT_MOCK_PARAM)
    with allure.step('Открытие страницы игры с Google моками и фейкгео и загрузка страницы'):
        driver.get(
            config.start_url(
                url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
                lang=driver.service_config.default_int_lang,
                params=params | SKIP_GUARD,
            )
        )
        game_page = GamePage(driver)
    game_page.close_any_fullscreen_ad()
    sticky = StickyBannerDesktop(driver)
    sticky.wait_for_sticky_banners_loaded(google_ad=True, mock=True)
    with allure.step(f' Проверяем отправку в метрику событий {adv_type} для sticky'):
        check_multiple_logs_by_regex(driver, pattern=expected_log, events_to_check=adv_type)
    with allure.step(f'Ожидание рефреша стики - ждем минимум {wait_time} сек'):
        time.sleep(wait_time)
    sticky.wait_for_sticky_banners_loaded(google_ad=True, mock=True)
    check_multiple_logs_by_regex(driver, pattern=expected_log, events_to_check=adv_type)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.description(test_metrika_adv_sticky_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'extra_params, extra_fields',
    [[{}, ''], [ADMITAD_WITH_CAMPAIGN_PARAMS, ADMITAD_WITH_CAMPAIGN_METRIKA]],
    ids=['default', 'admitad'],
)
def test_metrika_adv_sticky(driver, config, extra_params, extra_fields, final_search_for_adv_error):
    events = ['adv_request', 'adv_response']
    params = GOOGLE_GPT_MOCK_PARAM | extra_params
    expected_pattern = f'type={{}}/{extra_fields}app_id=180027/tag=sticky'
    with allure.step('Переходим на страницу игры c Google sticky-рекламой (моки и фейкгео)'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.GAME_BATTLE_ROYALE,
                params=params | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
                metrika_debug=True,
            )
        )
        GamePage(driver)
    sticky = StickyBannerDesktop(driver)
    sticky.wait_for_sticky_banners_loaded(google_ad=True, mock=True)
    check_multiple_logs_by_regex(driver, pattern=expected_pattern, events_to_check=events)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.description(test_metrika_google_interstitial_timeout_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_google_interstitial_timeout(driver, config):
    error_message = "Fullscreen ad skipped: too frequent request"
    with allure.step('Открытие страницы игры с Google моками и фейкгео'):
        driver.get(
            config.start_url(
                url=config.GAME_URL_SKY_RACE,
                params=GOOGLE_GPT_MOCK_PARAM | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            )
        )
        game_page = GamePage(driver)
    game_page.wait_and_check_modal_ad(google_ad=True)
    game_page.trigger_interstitial_ad()
    get_specific_console_log(driver, expected_log=error_message)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_metrika_adv_fast_scroll_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_adv_fast_scroll(driver, config):
    env = 'testing' if config.ENV == 'testing' else 'production'
    pattern = (
        '/type=adv_show/tag=catalog/page_number=.*?/provider=prebid.*?'
        f'.*?adv_block_id=.*?{driver.service_config.domain_path}/{env}/desktop/catalog'
    )
    with allure.step('Открытие страницы каталога с Google моками и фейкгео'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang, params=GOOGLE_GPT_MOCK_PARAM))
        catalogue_page = CataloguePage(driver)
    with allure.step('Скролл экранов вниз'):
        catalogue_page.scroll_screens(3)
    with allure.step('Проверка списка блоков рекламы в каталоге'):
        feed_monetization_gpt_list = catalogue_page.get_visible_elements(CatalogueAdvLocators.FEED_MONETIZATION_GPT)
    with allure.step('Скролл до каждого блока рекламы начиная с 1'):
        for elem in feed_monetization_gpt_list:
            catalogue_page.scroll_to_web_element(elem)
    with allure.step(f'Ожидание отправки метрики за {len(feed_monetization_gpt_list)} блоков рекламы'):
        assert get_log_by_regex(driver, pattern, time_between_retries=1), f'Лог {pattern} не был найден в запросах.'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.description(test_catalogue_adv_metrika_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize(
    'extra_params, extra_fields',
    [[{}, ''], [ADMITAD_WITH_CAMPAIGN_PARAMS, ADMITAD_WITH_CAMPAIGN_METRIKA]],
    ids=['default', 'admitad'],
)
def test_catalogue_adv_metrika(driver, config, extra_params, extra_fields):
    params = GOOGLE_GPT_MOCK_PARAM | extra_params
    expected_pattern = f'type={{}}/{extra_fields}tag=catalog/.*?provider=prebid/' + 'adv_block_id=.*?/desktop/catalog'
    events = ['adv_demand', 'adv_request', 'adv_response', 'adv_show']

    with allure.step('Открытие страницы каталога с Google моками и фейкгео'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang, params=params))
        catalogue_page = CataloguePage(driver)
    catalogue_page.check_google_adv_with_retries(block_number=2)
    check_multiple_logs_by_regex(driver, pattern=expected_pattern, events_to_check=events)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_prebid_interstitial_mapping)
def test_metrika_prebid_interstitial(driver, config, platform, final_search_for_adv_error):
    pattern = f'.*?/{platform}/interstitial_banner'
    expected_pattern = '/type={}/tag=interstitial/app_id=153785/.*?provider=prebid_tgo/' + f'adv_block_id={pattern}'
    events = ['adv_demand', 'adv_request', 'adv_response', 'adv_show', 'adv_close']

    with allure.step('Переходим на страницу игры с Interstitial-рекламой (с Google моками и фейкгео)'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
                params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT | GOOGLE_GPT_MOCK_PARAM,
            )
        )
        game_page = GamePage(driver)
    game_page.close_mocked_interstitial()
    check_multiple_logs_by_regex(driver, pattern=expected_pattern, events_to_check=events)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_mobile_metrika_start_fullscreen_metrika_mapping)
@allure.severity(severity_level='CRITICAL')
def test_mobile_metrika_start_fullscreen_metrika(driver, config, final_search_for_adv_error):
    skip_test_by_env(config, ['games-test'], reason='Тестинг всегда содержит testing рекламные блоки')

    log = f'type=adv_show/rclid={CLID}/tag=interstitial/app_id=153785'
    block_id = SFS_BLOCK_ID_DATA
    params = {
        'debug-mode': 1,
        'clid': CLID,
        'flags': json.dumps({'adv_preroll_per_clid': [CLID]}),
    }
    params.update(GOOGLE_GPT_MOCK_PARAM)
    with allure.step('Переходим на страницу игры с рекламой FS (с Google моками и фейкгео)'):
        url_to_go = config.start_url(
            lang=driver.service_config.default_int_lang,
            url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
            params=params | SKIP_GUARD,
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    with allure.step('Проверяем, что interstitial реклама отобразилась'):
        game_page.get_visible_element(InterstitialLocators.FULLSCREEN_ADV_PLACEHOLDER)
    check_adv_logs_have_expected_adv_block_id(driver, log, block_id)
    get_specific_console_log(driver, PREROLL_LOG)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.description(test_metrika_interstitial_preload_mapping)
def test_metrika_interstitial_preload(driver, config, platform, final_search_for_adv_error):
    time_to_wait = 20
    events_to_check = [
        ('adv_try_open', 2),
        ('adv_request', 3),
        ('adv_response', 3),
        ('adv_show', 2),
        ('adv_demand', 2),
        ('adv_close', 2),
    ]
    pattern_for_prebid = 'type={}/.*?tag=interstitial.*?provider=prebid_tgo'
    pattern_for_request_preload = 'type=adv_request.*?tag=interstitial.*?reason=preload/provider=prebid_tgo'
    params = {'flags': json.dumps({'new_adv_interval': 20000} | NO_INSTREAM_FLAG)}

    with allure.step('Переходим на страницу игры с рекламой Interstitial (с Google моками и фейкгео)'):
        url_to_go = config.start_url(
            lang=driver.service_config.default_int_lang,
            url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
            metrika_debug=True,
            params=params | SKIP_GUARD | GOOGLE_GPT_MOCK_PARAM,
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    game_page.wait_and_check_modal_ad(google_ad=True)
    logs = get_metrika_logs(driver)

    time.sleep(time_to_wait)
    game_page.trigger_interstitial_ad()
    game_page.wait_and_check_modal_ad(google_ad=True)
    time.sleep(time_to_wait)
    with allure.step('Проверяем отправку логов предзагрузки'):
        assert get_log_by_regex(
            driver, post_data_pattern=pattern_for_request_preload, logs=logs
        ), f'Лог {pattern_for_request_preload} не был найден в запросах.'
    with allure.step('Проверяем количество нужных логов по паттерну'):
        for log_type, expected_count in events_to_check:
            post_data_pattern = pattern_for_prebid.format(log_type)
            requests_by_pattern = get_filtered_requests_by_regex(driver, post_data_pattern, logs)
            count = len(requests_by_pattern)
            assert count == expected_count, error_with_attach(
                f'Количество логов "{log_type}": {count}. Ожидали увидеть {expected_count}.',
                requests_by_pattern,
            )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_metrika_adv_response_rewarded_1212_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='NORMAL')
def test_metrika_adv_response_rewarded_1212(driver, config, platform, final_search_for_adv_error):
    pattern = f'.*?/{platform}/rewarded_banner'
    expected_pattern = '/type={}/app_id=466242/tag=rewarded/' + f'adv_block_id={pattern}.*?provider=prebid_tgo/'
    events = ['adv_request', 'adv_response']
    params = {
        'flags': json.dumps(
            {
                'splash_screen_time_limit': 1,
                'fullscreen_google_instream_ads': False,
            }
        )
    }
    params.update(GOOGLE_GPT_MOCK_PARAM)
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.GAME_URL_1212_INGAME_CHECKS,
                params=params | SKIP_GUARD,
            )
        )
        game_page = GamePage(driver)
    game_page.click_rewarded_video_1212()
    game_page.close_mocked_rewarded_video_1212()
    check_multiple_logs_by_regex(driver, pattern=expected_pattern, events_to_check=events)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_ads_update_banners_in_catalogue_mapping)
@allure.severity(severity_level='CRITICAL')
def test_ads_update_banners_in_catalogue(driver, config, final_search_for_adv_error):
    skip_test_by_env(config, ['games-test'], reason='Тестинг всегда содержит testing рекламные блоки')
    log_pattern = 'type=adv_show/tag=catalog'
    adv_block_id = CATALOGUE_BLOCK_ID_DATA
    expected_pattern = f'{log_pattern}/.*?provider=prebid/adv_block_id=.*?{adv_block_id}'
    params = {'debug-mode': 1, 'flags': '{"adv_catalog_alternate_logs":true}'}
    params.update(GOOGLE_GPT_MOCK_PARAM)
    lang = driver.service_config.default_int_lang

    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=lang, params=params))
        catalogue_page = CataloguePage(driver)
    catalogue_page.scroll_screen_for_ad_block_visible()
    first_ad_seq_id_value = get_ad_seq_id_adv(
        driver, in_post_data=log_pattern, expected_post_data_pattern=expected_pattern
    )

    catalogue_page.open_random_category()
    catalogue_page.scroll_screen_for_ad_block_visible()
    second_ad_seq_id_value = get_ad_seq_id_adv(
        driver, in_post_data=log_pattern, expected_post_data_pattern=expected_pattern
    )
    with allure.step('Проверка, что значения ad_seq_id в логах стали различны'):
        assert (
            second_ad_seq_id_value != first_ad_seq_id_value
        ), f'Ожидали, что значение {second_ad_seq_id_value} будет отличное от {first_ad_seq_id_value}. Но они одинаковые'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.description(test_metrika_adv_show_mobile_tablet_landscape_mapping)
@pytest.mark.slow
def test_metrika_adv_show_mobile_tablet_landscape(driver, config):
    game_id = 337616
    expected_string = '/mobile/landscape_sticky'  # Лендскейпный блок
    unexpected_string = '/mobile/portrait_sticky'  # Портретный блок
    expected_sticky_count = 3
    sticky_locator = StickyBannerLocators.STICKY_BANNER_GOOGLE_MOCKED_MOBILE_LANDSCAPE
    expected_game_and_tag = f'/app_id={game_id}/tag=sticky'
    expected_adv_show = 'type=adv_show' + expected_game_and_tag
    with allure.step('Переходим на страницу игры со стики-баннерами'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                game_id=game_id,
                params=GOOGLE_GPT_MOCK_PARAM | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            )
        )
        game_page = GamePage(driver)
    logs = get_metrika_logs(driver)
    actual_sticks_count = game_page.get_sticky_banners_count(expected_sticky_count, sticky_locator)
    assert (
        actual_sticks_count == expected_sticky_count
    ), f'Количество стики баннеров не соответствует ожидаемому, ожидали: {expected_sticky_count}, получили: {actual_sticks_count}'
    with allure.step('Проверка отправки adv_show для sticky'):
        adv_show_logs = str(
            get_metrika_requests_sent(
                driver, in_post_data=expected_adv_show, expected_count=actual_sticks_count, logs=logs
            )
        )
    with allure.step(f'Проверяем, что в логах есть {expected_string} и отсутствует {unexpected_string}'):
        assert expected_string in adv_show_logs, f'Не получили {expected_string} блок для лендскейп стики'
        assert (
            unexpected_string not in adv_show_logs
        ), f'Получили портретный block_id {unexpected_string} для лендскейп стики'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_prebid_stcky_start_auction_event_mapping)
@allure.severity(severity_level='CRITICAL')
def test_prebid_stcky_start_auction_event(driver, config, platform):
    expected_message = '[prebid_sticky] startAuction'
    params = {
        'debug-mode': 1,
        'flags': json.dumps(
            {
                'fullscreen_google_instream_ads': False,
            }
        ),
    }
    params.update(GOOGLE_GPT_MOCK_PARAM)
    with allure.step('Переходим на страницу игры'):
        url_to_go = config.start_url(
            lang=driver.service_config.default_int_lang,
            url=config.GAME_URL_MINING_EMPIRE_COM,
            params=params | SKIP_GUARD,
        )
        driver.get(url_to_go)
        GamePage(driver)
    get_specific_console_log(driver, expected_log=expected_message)
