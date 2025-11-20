import allure
import pytest

from utilities.common.utils import get_expected_lang
from utilities.catalogue.utils import open_game_from_search_result
from utilities.common.utils import get_rsya_adv_mocks_dict
from data.flags import SKIP_GUARD
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from pages.game_pages import GamePage
from data.langs_domains import DEFAULT_LANGS, LANG_EN
from data.services_config_data import MAIN_SERVICES
from mapping.metrika.game_adv_rewarded_mapping import (
    test_metrika_1212_rewarded_mapping,
    test_metrika_rewarded_event_fields_mapping,
)
from utilities.metrika.request_and_metrika import (
    check_multiple_logs_by_regex,
    checks_expected_fields_in_log_not_empty,
    get_log_by_regex,
)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_metrika_1212_rewarded_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
def test_metrika_1212_rewarded(driver, config, lang, final_search_for_adv_error):
    events_to_check = [
        'adv_request',
        'adv_response',
        'adv_demand',
        'adv_try_open',
        'adv_show',
        'adv_rewarded',
        'adv_close',
    ]

    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                url=config.GAME_URL_1212_INGAME_CHECKS,
                lang=lang,
                params=SKIP_SPLASH_SCREEN_WAIT | SKIP_GUARD | get_rsya_adv_mocks_dict(),
            )
        )
        game_page = GamePage(driver)
    game_page.click_rewarded_video_1212()
    game_page.wait_until_rewarded_ends(context=True)
    game_page.close_rewarded_video_button_1212()
    check_multiple_logs_by_regex(driver, pattern='type={}.*?tag=rewarded', events_to_check=events_to_check)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@allure.description(test_metrika_rewarded_event_fields_mapping)
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
def test_metrika_rewarded_event_fields(driver, config, final_search_for_adv_error):
    lang = get_expected_lang(driver)
    game_title = 'Geometry Dash' if lang == LANG_EN else 'Геометрия даш'
    pattern = '/type=adv_show/tag=rewarded/.*reason=onspot/provider=yandex/.*advtype=yandex/'

    game_page = open_game_from_search_result(
        driver, config, game_title=game_title, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT
    )
    game_page.wait_and_check_modal_ad()
    game_page.trigger_rewarded_ad()

    adv_show_event = get_log_by_regex(driver, post_data_pattern=pattern)
    log_postdata = adv_show_event.get('postData', str())

    checks_expected_fields_in_log_not_empty(fields_to_check=('request_id', 'rtx_reqid'), log_data=log_postdata)
