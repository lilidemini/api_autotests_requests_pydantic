import allure
import pytest

from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from utilities.catalogue.utils import get_catalogue_adv_locator
from data.clid_gclid import CLID_VID
from mapping.clid.clid_vid_mapping import test_clid_vid_in_game_mapping, test_clid_vid_in_catalogue_ad_mapping
from utilities.metrika.request_and_metrika import get_specific_console_log
from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST, MAIN_SERVICES
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_clid_vid_in_game_mapping)
@allure.severity(severity_level='CRITICAL')
def test_clid_vid_in_game(driver, config, lang):
    params = {
        'utm_source': 'distrib',
        'utm_medium': 'maximent-wang',
        'clid': CLID_VID,
        'debug-mode': 1,
        **SKIP_SPLASH_SCREEN_WAIT,
    }
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang=lang, url=config.GAME_URL_MINING_EMPIRE_COM, params=params))
        game_page = GamePage(driver)
        # гард в этом тесте оставлен специально, так как без него тест не стабильный
    game_page.close_guard_dialogue()
    get_specific_console_log(driver, expected_log=f'get statId: {CLID_VID}')


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_clid_vid_in_catalogue_ad_mapping)
@allure.severity(severity_level='CRITICAL')
def test_clid_vid_in_catalogue_ad(driver, config, lang):
    params = {'utm_source': 'distrib', 'utm_medium': 'maximent-wang', 'clid': CLID_VID, 'debug-mode': 1}
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=lang, params=params))
        catalogue_page = CataloguePage(driver)
    catalogue_page.scroll_screen_for_ad_block_visible(ad_block_locator=get_catalogue_adv_locator(driver))
    get_specific_console_log(driver, expected_log=f'get statId: {CLID_VID}')
