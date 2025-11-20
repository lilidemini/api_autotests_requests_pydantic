import allure
import pytest

from data.langs_domains import LANG_EN
from utilities.catalogue.utils import open_game_from_search_result
from utilities.metrika.request_and_metrika import (
    checks_expected_fields_in_log_not_empty,
    get_log_by_regex,
)
from data.adv_data import (
    PREROLL_LOG,
    PREROLL_BLOCK_ID_DESKTOP,
    PREROLL_BLOCK_ID_LANDSCAPE,
    PREROLL_BLOCK_ID_PORTRAIT,
)
from data.flags import SKIP_GUARD
from data.games import GAME_FOR_PREROLL_TEST_ID
from data.clid_gclid import CLID
from data.services_config_data import ServiceNames, MAIN_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.adv_locators import InterstitialLocators
from mapping.metrika.game_adv_interstitial_mapping import (
    test_metrika_sent_event_interstitial_mapping,
    test_metrika_preroll_for_eu_resident_mapping,
    test_metrika_no_preroll_for_non_eu_resident_mapping,
    test_metrika_yandex_interstitial_timeout_mapping,
    test_metrika_interstitial_event_fields_mapping,
    test_metrika_rsya_interstitial_params_mapping,
)
from pages.advertisement.fullscreen_adv_page import FullScreenModal
from pages.game_pages import GamePage
from utilities.metrika.request_and_metrika import (
    get_specific_request,
    get_metrika_values_from_post_data_log,
    check_multiple_logs_by_regex,
    get_specific_console_log,
    get_console_logs,
)
from utilities.common.utils import error_with_attach, get_rsya_adv_mocks_dict, get_expected_lang


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform, params', [('desktop', SKIP_GUARD), ('mobile', {})], ids=['desktop', 'mobile'])
@allure.description(test_metrika_sent_event_interstitial_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_sent_event_interstitial(driver, config, final_search_for_adv_error, platform, params):
    events_to_check = ['adv_try_open', 'adv_demand', 'adv_request', 'adv_response', 'adv_show', 'adv_close']
    params = params | get_rsya_adv_mocks_dict()
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(url=config.AD_CHECK_GAME_URL_OM_NOM_RUN, params=params, metrika_debug=True))
        game_page = GamePage(driver)
    if driver.is_mobile:
        # тут гард оставлен специально
        game_page.close_guard_dialogue()
    game_page.wait_and_check_modal_ad()
    check_multiple_logs_by_regex(driver, pattern='type={}.*?tag=interstitial', events_to_check=events_to_check)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # only in yandex check
@pytest.mark.not_for_headless
@allure.description(test_metrika_preroll_for_eu_resident_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'platform, orientation, expected_adv_block_id',
    [
        ('desktop', '', PREROLL_BLOCK_ID_DESKTOP),
        ('mobile', 'landscape', PREROLL_BLOCK_ID_LANDSCAPE),
        ('mobile', 'portrait', PREROLL_BLOCK_ID_PORTRAIT),
    ],
    ids=['desktop', 'mobile-landscape', 'mobile-portrait'],
)
def test_metrika_preroll_for_eu_resident(
    driver,
    config,
    open_game_with_preroll_interstitial,
    final_search_for_adv_error,
    platform,
    orientation,
    expected_adv_block_id,
):
    with allure.step('Проверка отображения interstitial рекламы'):
        fullscreen_adv = FullScreenModal(driver)
        adv_type = fullscreen_adv.get_interstitial_adv_type()
        expected_adv_type = fullscreen_adv.get_expected_rsya_adv_type()
        assert adv_type == expected_adv_type, f'Ожидали получить {expected_adv_type} рекламу, но получили {adv_type}'
    with allure.step('Получение запроса type=adv_show/tag=interstitial из логов'):
        log = get_specific_request(
            driver, in_post_data=f'type=adv_show/tag=interstitial/app_id={GAME_FOR_PREROLL_TEST_ID}'
        )

    with allure.step(f'Проверка, что в найденном логе значение adv_block_id равно {expected_adv_block_id}'):
        post_data_log = log.get('postData', str())
        found_adv_block_ids = get_metrika_values_from_post_data_log(post_data_log, 'adv_block_id')
        assert any(
            found_adv_block_id == expected_adv_block_id for found_adv_block_id in found_adv_block_ids
        ), error_with_attach(
            f'Среди значений adv_block_id должен быть блок c id {expected_adv_block_id}. '
            f'Но мы нашли следующие значения: {found_adv_block_ids}',
            post_data_log,
        )

    get_specific_console_log(driver, expected_log=PREROLL_LOG)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # only in yandex check
@pytest.mark.not_for_headless
@allure.description(test_metrika_no_preroll_for_non_eu_resident_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_no_preroll_for_non_eu_resident(driver, config, final_search_for_adv_error):
    forbidden_adv_block_id = [PREROLL_BLOCK_ID_DESKTOP, 'R-I-2163377-47']
    expected_service = 'yandex'
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.make_url(
                config.GAME_BUBBLE_HIT,
                params={'debug-mode': 1, **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT},
                custom_tld='com',
            )
        )
        game_page = GamePage(driver)

    with allure.step('Проверка отображения interstitial рекламы'):
        game_page.get_visible_element(InterstitialLocators.MODAL_AD, timeout=10)
    with allure.step('Получение запроса type=adv_show/tag=interstitial из логов'):
        log = get_specific_request(driver, in_post_data='type=adv_show/tag=interstitial')
        post_data_log = log.get('postData', str())

    found_adv_block_ids = get_metrika_values_from_post_data_log(post_data_log, 'adv_block_id')
    with allure.step(f'Проверка, что в найденном логе значения adv_block_id не равны {forbidden_adv_block_id}'):
        assert all(
            found_adv_block_id not in forbidden_adv_block_id for found_adv_block_id in found_adv_block_ids
        ), error_with_attach(
            f'Среди значений adv_block_id не должно быть блоков c id {forbidden_adv_block_id}. '
            f'Но мы нашли следующие значения: {found_adv_block_ids}. ',
            post_data_log,
        )

    found_services = get_metrika_values_from_post_data_log(post_data_log, 'service')
    with allure.step(f'Проверка, что в найденном логе значения service равны {expected_service}'):
        assert all(found_service == expected_service for found_service in found_services), error_with_attach(
            f'Все значения service ожидались "{expected_service}". Но мы нашли следующие значения: {found_services}. ',
            post_data_log,
        )

    console_logs = get_console_logs(driver)
    with allure.step(f'В логах должна отсутствовать запись "{PREROLL_LOG}"'):
        assert all(
            PREROLL_LOG not in str(log) for log in console_logs
        ), f'В логах игры нерезидента ЕС была найдена запись "{PREROLL_LOG}", которой не должно было быть.'


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_metrika_yandex_interstitial_timeout_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_yandex_interstitial_timeout(driver, config):
    error_message = "Fullscreen ad skipped: too frequent request"
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
                params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT | get_rsya_adv_mocks_dict(),
            )
        )
        game_page = GamePage(driver)
    game_page.wait_and_check_modal_ad()
    game_page.trigger_interstitial_ad()
    get_specific_console_log(driver, expected_log=error_message)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_metrika_interstitial_event_fields_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_interstitial_event_fields(driver, config):
    lang = get_expected_lang(driver)
    game_title = 'Geometry Dash' if lang == LANG_EN else 'Геометрия даш'
    pattern = '/type=adv_show/tag=interstitial/.*reason=onspot/provider=yandex/.*advtype=yandex/'

    game_page = open_game_from_search_result(
        driver, config, game_title=game_title, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT
    )
    game_page.wait_and_check_modal_ad()

    adv_show_event = get_log_by_regex(driver, post_data_pattern=pattern)
    log_postdata = adv_show_event.get('postData', str())

    checks_expected_fields_in_log_not_empty(fields_to_check=('request_id', 'rtx_reqid'), log_data=log_postdata)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # параметры отправляются только на Яндексе
@pytest.mark.not_for_headless
@allure.description(test_metrika_rsya_interstitial_params_mapping)
@pytest.mark.parametrize(
    'url_param, expected_log',
    [('clid', 'game-distrib-stat-id'), ('deviceid', 'google_aid')],
    ids=['game-distrib-stat-id', 'google_aid'],
)
@allure.severity(severity_level='CRITICAL')
def test_metrika_rsya_interstitial_params(driver, config, url_param, expected_log):
    with allure.step(f'Открываем страницу игры c {url_param} в URL'):
        driver.get(
            config.start_url(
                url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
                params={url_param: CLID, **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT, **get_rsya_adv_mocks_dict()},
            )
        )
        game_page = GamePage(driver)
    with allure.step(f'Закрываем рекламу и проверяем отправку {expected_log}'):
        game_page.wait_and_check_modal_ad()
        log = get_specific_request(driver, in_url=f'{expected_log}={CLID}')
        assert f'{expected_log}={CLID}' in log['url'], error_with_attach(
            f'Ожидаемое значение "{expected_log}={CLID}" не было найдено в логе', log
        )
