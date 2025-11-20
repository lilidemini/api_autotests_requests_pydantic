import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.langs_domains import DEFAULT_LANGS

from data.services_config_data import DEFAULT_SERVICE_LIST
from mapping.game.info_page_mapping import test_game_info_popup_elements_mapping


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_game_info_popup_elements_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='NORMAL')
def test_game_info_popup_elements(driver, config, lang, platform, opened_game_with_leaderboard):
    app_page = opened_game_with_leaderboard.open_info_page()
    soft = SoftAsserts()
    app_page.soft_check_elements_on_game_info_popup(soft_assert=soft)
    app_page.soft_check_navigation_elements_on_game_info_popup(soft_assert=soft)
    soft.assert_all()
