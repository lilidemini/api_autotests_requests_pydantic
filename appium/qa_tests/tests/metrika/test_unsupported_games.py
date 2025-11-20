import allure
import pytest

from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import MAIN_SERVICES, ServiceNames
from locators.game_page_locators import GamePageElements
from mapping.metrika.unsupported_games_mapping import (
    test_unavailable_game_on_platform_mapping,
)
from pages.base_pages import BasePage
from utilities.metrika.request_and_metrika import get_log_by_regex


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform, game_id', [('desktop', 277779), ('mobile', 96468), ('mobile_ios', 196268)])
@allure.description(test_unavailable_game_on_platform_mapping)
@allure.severity(severity_level='CRITICAL')
def test_unavailable_game_on_platform(driver, lang, config, platform, game_id):
    bundle = 'mobile' if driver.is_mobile else 'desktop'
    pattern = f'/type=conversion/page=game_page/.*?/item=game_page_visit_unsupported_platform/.*?/bundle={bundle}/'
    with allure.step(f'Открываем версию недоступной игры на платформе {platform}'):
        driver.get(config.start_url(lang, game_id=game_id))
    with allure.step('Проверка наличия блока предупреждающего о том, что игра не поддерживается на текущем устройстве'):
        unavailable_game_page = BasePage(driver)
        unavailable_game_page.get_visible_element(GamePageElements.UNAVAILABLE_GAME_DESCRIPTION)
    assert get_log_by_regex(
        driver, pattern
    ), f'Не получилось найти лог game_page_visit_unsupported_platform для платформы {platform} и игры {game_id}'
