import allure
import pytest

from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from pages.game_pages import GamePage
from utilities.common.local_storage import LocalStorage
from utilities.metrika.request_and_metrika import wait_metrika_request_sent


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Открытие промо-игры и проверка UTM-метки и yclid')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_game_promo_catalog_utm_with_yclid(driver, config, platform, lang):
    query_params = {'utm_source': 'game_promo_catalog', 'yclid': '11234567'}
    expected_utm = f'utm_source={query_params["utm_source"]}'
    expected_yclid = f'yclid={query_params["yclid"]}'
    with allure.step('Открытие игры с тестовым yclid и utm_source'):
        driver.get(config.start_url(game_id=96751, lang=lang, params=query_params | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
        game_page.wait_for_complete_page_load()
    with allure.step('Проверка, что в URL прописывается yclid и utm_source'):
        game_page.wait_string_in_url(expected_utm, timeout=5)
        game_page.wait_string_in_url(expected_yclid)
    with allure.step('Проверка записи yclid и utm_source в local storage/cookie'):
        assert (
            LocalStorage(driver).get('yandexGames_adv_clid') == expected_yclid
        ), f'В local storage должен быть записан ключ yandexGames_adv_clid со значением {expected_yclid}!'
    with allure.step(f'Проверка, что "{expected_utm}" отправляется в метрику'):
        wait_metrika_request_sent(driver, in_post_data=expected_utm)
