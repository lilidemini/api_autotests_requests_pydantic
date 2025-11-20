import json
import time

import allure
import pytest
from selenium.common.exceptions import TimeoutException

from data.adv_data import GOOGLE_TEST_CATALOGUE_DESKTOP_BLOCK, InterstitialAdvType, InternationalAdvTypes
from data.flags import SKIP_GUARD
from data.langs_domains import LANG_EN
from data.locations import USA_WASHINGTON_FAKEGEO
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames, MAIN_SERVICES, NON_GEO_RESTRICTED_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.adv_locators import RewardedVideoLocators, InterstitialLocators
from mapping.international.proxy_metrika_mapping import (
    test_gtag_metrika_catalogue_mapping,
    test_gtag_metrika_game_mapping,
    test_metrika_rewarded_waterfall_to_prebid_mapping,
    test_ru_only_metrika_adv_distr_id_mapping,
    test_metrika_interstitial_instream_mapping,
    test_metrika_rewarded_instream_mapping,
    test_metrika_rewarded_waterfall_instream_to_yandex_mapping,
    test_metrika_auction_init_interstitial_prebid_ad_mapping,
    test_adv_stcky_refresh_mapping,
)
from pages.advertisement.google_instream_page import GoogleInstream
from pages.game_pages import GamePage
from utilities.common.utils import error_with_attach
from utilities.common.adv_helpers import get_flag_for_test_adv_blocks
from utilities.common.string_methods import merge_flags
from utilities.metrika.request_and_metrika import (
    get_metrika_logs,
    get_specific_request,
    get_request_sent_with_retries,
    check_adv_logs_for_additional_data,
    check_multiple_logs_by_regex,
    get_log_by_regex,
    get_specific_console_log,
    get_ad_seq_id_adv,
)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_gtag_metrika_catalogue_mapping)
@allure.severity(severity_level='CRITICAL')
def test_gtag_metrika_catalogue(driver, config):
    expected_request = 'https://www.googletagmanager.com/gtag/js'
    expected_status_code = 200
    params = {
        'flags': json.dumps(
            {
                'prebid_custom_block': GOOGLE_TEST_CATALOGUE_DESKTOP_BLOCK,
                'fullscreen_google_instream_ads': False,
            }
        )
    }
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang, params=params))
    response = get_request_sent_with_retries(driver, expected_request_url=expected_request)
    with allure.step(f'Проверка, что запрос найден и содержит код ответа {expected_status_code}'):
        assert response, f'Запрос, содержащий "{expected_request}", не был найден в логах после 3 попыток.'
        actual_status_code = response.get('status', None)
        assert actual_status_code == expected_status_code, error_with_attach(
            f'Ожидаемый статус код запроса {expected_request} был {expected_status_code}, фактический: {actual_status_code}',
            response,
        )


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_auction_init_interstitial_prebid_ad_mapping)
def test_metrika_auction_init_interstitial_prebid_ad(driver, config, platform, final_search_for_adv_error):
    expected_message = '"MESSAGE:" "Emitting event for: auctionInit"'
    with allure.step('Переходим на страницу игры с рекламой FS'):
        params = {'debug-mode': 78}
        full_params = get_flag_for_test_adv_blocks(InternationalAdvTypes.INTERSTITIAL)
        full_params.update(params)
        url_to_go = config.start_url(
            lang=driver.service_config.default_int_lang,
            url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
            params=full_params | SKIP_GUARD,
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    game_page.wait_and_check_modal_ad(google_ad=True)
    get_specific_console_log(driver, expected_message)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@allure.description(test_gtag_metrika_game_mapping)
@allure.severity(severity_level='CRITICAL')
def test_gtag_metrika_game(driver, config):
    expected_request = 'https://www.googletagmanager.com/gtag/js'
    expected_status_code = 200
    params = {'flags': json.dumps({'fullscreen_google_instream_ads': False})}
    with allure.step('Открытие страницы каталога'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                game_id=166420,
                params=params,
            )
        )
    response = get_request_sent_with_retries(driver, expected_request_url=expected_request)
    with allure.step(f'Проверка, что запрос найден и содержит код ответа {expected_status_code}'):
        assert response, f'Запрос, содержащий "{expected_request}", не был найден в логах после 3 попыток.'
        actual_status_code = response.get('status', None)
        assert actual_status_code == expected_status_code, error_with_attach(
            f'Ожидаемый статус код запроса {expected_request} был {expected_status_code}, фактический: {actual_status_code}',
            response,
        )


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@pytest.mark.not_for_headless
@pytest.mark.slow
@allure.description(test_metrika_rewarded_waterfall_to_prebid_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_rewarded_waterfall_to_prebid(driver, config):
    expected_provider = 'provider=prebid_tgo'
    logs_to_find = [('adv_show', expected_provider), ('adv_rewarded', expected_provider)]

    with allure.step('Открытие игры'):
        params = {
            'prebid_rewarded_block': '123',
            'fullscreen_google_instream_ads': False,
        }
        universal_blocks = get_flag_for_test_adv_blocks(InternationalAdvTypes.INTERSTITIAL)
        full_params = merge_flags(universal_blocks, params)
        url_to_go = config.start_url(
            lang=driver.service_config.default_int_lang,
            url=config.GAME_URL_1212,
            params=full_params | SKIP_GUARD,
            metrika_debug=True,
        )
        driver.get(url_to_go)
        game_page = GamePage(driver)
    game_page.click_rewarded_video_1212()
    with allure.step('Проверка, что обычная google rewarded реклама не отображается'):
        game_page.element_invisible(RewardedVideoLocators.RV_INTERNATIONAL_FRAME, timeout=7)
        game_page.wait_element_not_to_appear(RewardedVideoLocators.RV_GOOGLE_ADV_ACCEPT_SOUND)
        game_page.wait_element_not_to_appear(RewardedVideoLocators.RV_GOOGLE_COUNTER_1212)
    with allure.step('Ждем отображения google interstitial рекламы (без таймера)'):
        try:
            # возможна более долгая загрузка рекламы из-за замены блока prebid_rewarded_block
            game_page.get_visible_element(InterstitialLocators.FULLSCREEN_PREBID_FRAME, timeout=23)
            game_page.get_visible_element(InterstitialLocators.FULLSCREEN_ADV_CLOSE_BUTTON_GOOGLE, timeout=10).click()
        except TimeoutException:
            pytest.fail('Неподбор ожидаемой google interstitial (проверить скриншот - показаны РСЯ, промо или ничего)')
    check_adv_logs_for_additional_data(driver, event_param_list=logs_to_find, tag_type='rewarded')


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip пока неактуально для Плейхопа
@allure.severity(severity_level='NORMAL')
@allure.description(test_ru_only_metrika_adv_distr_id_mapping)
def test_ru_only_metrika_adv_distr_id(driver, config):
    game_id = '153785'
    with allure.step('Открытие страницы игры c RU прокси и fakegeo США'):
        driver.get(
            config.start_url(
                lang=LANG_EN,
                game_id=game_id,
                params={'fakegeo': USA_WASHINGTON_FAKEGEO, **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT},
            )
        )
        GamePage(driver)
    with allure.step('Получение запроса ads/meta из логов и проверка distr-id в нем'):
        log = get_specific_request(driver, in_url='ads/meta')
        with allure.step('Проверка наличия "distr-id" в запросе "ads/meta"'):
            assert f'distr-id={game_id}' in log['url'], error_with_attach(
                f'Ожидаемое значение "distr-id={game_id}" не было найдено в логе', log
            )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_metrika_interstitial_instream_mapping)
@pytest.mark.slow
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
def test_metrika_interstitial_instream(driver, config, final_search_for_adv_error):
    new_instream_show_interval = 10
    flags_params = {
        'adv_interstitial_google_instream_show_interval': new_instream_show_interval * 1000,
        'new_adv_interval': new_instream_show_interval * 1000,
        'splash_screen_time_limit': 1,
    }
    universal_blocks = get_flag_for_test_adv_blocks(InternationalAdvTypes.INSTREAM)
    full_flags = merge_flags(universal_blocks, flags_params)
    expected_pattern = '/type={}/.*?tag=interstitial/.*?provider=google_instream/'
    adv_type = ['adv_request', 'adv_try_open', 'adv_response', 'adv_demand', 'adv_show', 'adv_close']

    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
                params=full_flags | SKIP_GUARD,
                metrika_debug=True,
            )
        )
        game_page = GamePage(driver)
    type_of_adv = game_page.close_any_fullscreen_ad()
    assert (
        type_of_adv != InterstitialAdvType.INSTREAM
    ), 'Получили Google Instream рекламу на старте, произошло что-то нехорошее'
    with allure.step('Вызываем Interstitial рекламу, ожидаем Google Instream'):
        time.sleep(new_instream_show_interval)
        game_page.trigger_interstitial_ad()
        instream_adv = GoogleInstream(driver)
    with allure.step('Ждем, пока счетчик сменится на Skip ad'):
        instream_adv.wait_countdown_and_close()
    check_multiple_logs_by_regex(driver, pattern=expected_pattern, events_to_check=adv_type)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_metrika_rewarded_instream_mapping)
@pytest.mark.slow
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
def test_metrika_rewarded_instream(driver, config, final_search_for_adv_error):
    google_instream_preload_patterns = [
        '/type=adv_request/.*?tag=interstitial/.*?reason=preload/.*?provider=google_instream/',
        '/type=adv_response/.*?tag=interstitial/.*?reason=success/.*?provider=google_instream/',
    ]
    expected_pattern = '/type={}/.*?tag=rewarded/.*?provider=google_instream/'
    adv_type = ['adv_show', 'adv_close', 'adv_rewarded', 'adv_waterfall']

    expected_pattern_for_instream_interstitial = '/type={}/.*?tag=interstitial/.*?provider=google_instream/'
    adv_type_for_second_rewarded = ['adv_request', 'adv_response']
    flags_params = {
        'prebid_custom_block': '123',
        'prebid_rewarded_block': '123',
        'adv_rewarded_google_instream_show_interval': 30000,
    }
    universal_blocks = get_flag_for_test_adv_blocks(InternationalAdvTypes.INSTREAM_REWARDED)
    full_params = merge_flags(universal_blocks, flags_params)
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.GAME_URL_1212,
                params=full_params | SKIP_GUARD,
                metrika_debug=True,
            )
        )
        game_page = GamePage(driver)
    game_page.click_rewarded_video_1212()
    logs = get_metrika_logs(driver)
    for pattern in google_instream_preload_patterns:
        log_by_regex = get_log_by_regex(driver, pattern, logs=logs)
        assert log_by_regex, f'Лог {pattern} не был найден в запросах.'
    google_instream = GoogleInstream(driver, timeout=20)
    google_instream.wait_countdown_and_close()
    driver.switch_to.default_content()
    check_multiple_logs_by_regex(driver, pattern=expected_pattern, events_to_check=adv_type)
    game_page.click_rewarded_video_1212()
    GoogleInstream(driver, timeout=20)
    check_multiple_logs_by_regex(
        driver, pattern=expected_pattern_for_instream_interstitial, events_to_check=adv_type_for_second_rewarded
    )


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_metrika_rewarded_waterfall_instream_to_yandex_mapping)
@pytest.mark.slow
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
def test_metrika_rewarded_waterfall_instream_to_yandex(driver, config, final_search_for_adv_error):
    prebid_patterns = [
        '/type=adv_request/.*?tag=rewarded/.*?reason=preload/.*?provider=prebid_tgo/',
        '/type=adv_request/.*?tag=rewarded/.*?reason=waterfall/.*?provider=prebid_tgo/',
        '/type=adv_response_empty/.*?tag=rewarded/.*?reason=waterfall/.*?provider=prebid_tgo/',
    ]
    expected_pattern_for_prebid = '/type={}/.*?tag=rewarded/.*?provider=prebid_tgo/'
    adv_type_for_prebid = ['adv_demand', 'adv_waterfall', 'adv_try_open', 'adv_error']

    google_instream_patterns = [
        '/type=adv_request/.*?tag=interstitial/.*?reason=preload/.*?provider=google_instream/',
        '/type=adv_waterfall/.*?tag=rewarded/.*?reason=waterfall/.*?provider=google_instream/',
        '/type=adv_error/.*?tag=interstitial/.*?provider=google_instream/',
    ]

    expected_pattern_for_yandex = '/type={}/.*?tag=rewarded/.*?provider=yandex/'
    adv_type_for_yandex = ['adv_waterfall', 'adv_request', 'adv_response', 'adv_show', 'adv_close', 'adv_rewarded']

    flags_params = {
        'prebid_custom_block': '123',
        'prebid_rewarded_block': '123',
        'fullscreen_google_instream_ads_custom_block': '123/123/123',
        'adv_rewarded_google_instream_show_interval': 30000,
        'splash_screen_time_limit': 1,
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
    game_page.click_rewarded_video_1212()
    with allure.step('Ожидаем появления РСЯ ревардед рекламы'):
        game_page.get_visible_element(RewardedVideoLocators.RV_YANDEX_BANNER, 40)
    game_page.wait_rewarded_video_button()
    game_page.close_rewarded_video_button_1212()
    logs = get_metrika_logs(driver)
    with allure.step('Проверяем цепочку логов для пребида (вместе с прелоудом)'):
        for pattern in prebid_patterns:
            assert get_log_by_regex(driver, pattern, logs=logs), f'Лог {pattern} не был найден в запросах.'
        check_multiple_logs_by_regex(
            driver, pattern=expected_pattern_for_prebid, events_to_check=adv_type_for_prebid, logs=logs
        )
    with allure.step('Проверяем цепочку логов для инстрима (вместе с прелоудом'):
        for pattern in google_instream_patterns:
            assert get_log_by_regex(driver, pattern, logs=logs), f'Лог {pattern} не был найден в запросах.'
    with allure.step('Проверяем цепочку логов для яндекса'):
        check_multiple_logs_by_regex(
            driver, pattern=expected_pattern_for_yandex, events_to_check=adv_type_for_yandex, logs=logs
        )


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@allure.description(test_adv_stcky_refresh_mapping)
@pytest.mark.slow
@pytest.mark.parametrize(
    'platform, orientation, games_id',
    [
        ('desktop', '', 99195),
        ('mobile', 'portrait', 99195),
        ('mobile', 'landscape', 99195),
        ('mobile', 'landscape', 194543),
    ],
)
def test_adv_stcky_refresh(driver, config, platform, games_id, orientation, final_search_for_adv_error):
    flags_params = {'adv_sticky_banner_refresh_interval': 10000}
    wait_timeout = 65 if not config.INT_SERVICE else 15
    expected_event = f'type=adv_show/app_id={games_id}/tag=sticky'
    universal_blocks = get_flag_for_test_adv_blocks(InternationalAdvTypes.STICKY)
    full_flags = merge_flags(universal_blocks, flags_params) if config.INT_SERVICE else universal_blocks
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang, game_id=games_id, params=full_flags | SKIP_GUARD
            )
        )
        GamePage(driver)
    first_sticky_ad_seq_id = get_ad_seq_id_adv(driver, in_post_data=expected_event)
    with allure.step(f'Ждем в игре {wait_timeout} секунд'):
        time.sleep(wait_timeout)
    second_sticky_ad_seq_id = get_ad_seq_id_adv(driver, in_post_data=expected_event)
    assert (
        second_sticky_ad_seq_id != first_sticky_ad_seq_id
    ), f'Ожидали, что значение {second_sticky_ad_seq_id} будет отличное от {first_sticky_ad_seq_id}. Но они одинаковые'
