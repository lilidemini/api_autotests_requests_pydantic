import allure
import pytest

from utilities.common.skip_testing_entity import skip_test_by_env
from locators.catalogue_page_locators import CataloguePageLocators
from data.accounts.games_account_data import YNDX_WITH_EVENTS
from data.langs_domains import LANG_RU
from utilities.login.login_user import login_user
from mapping.game_events_mapping import test_game_events_metrika_mapping
from utilities.metrika.request_and_metrika import extract_redir_data_from_url, check_multiple_logs_by_regex
from pages.catalogue.catalogue_pages import CataloguePage
from data.services_config_data import ServiceNames


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_game_events_metrika_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_game_events_metrika(driver, config, platform):
    skip_test_by_env(config, ['games-test', 'prestable'], reason='Достаточно проверять на продовых стендах')
    expected_pattern = '/type={}/page=main/block=events/item=game/.*card=event/'
    expected_dict = {'block': 'events', 'card': 'event', 'listType': 'events'}

    with allure.step('Открытие страницы каталога с блоком ивентов'):
        driver.get(config.start_url())
        login_user(driver, lang=LANG_RU, yandex_account=YNDX_WITH_EVENTS)
        driver.get(config.start_url(params={'flags': '{"show_game_events":true}'}, metrika_debug=True))
        catalogue_page = CataloguePage(driver)
        assert catalogue_page.is_element_visible(
            CataloguePageLocators.GAME_EVENTS_BLOCK
        ), 'Не получили блок ивентов. Проверьте наличие блока (по скриншоту, например).'
    with allure.step('Открываем игру из ивентного блока'):
        catalogue_page.get_visible_element(CataloguePageLocators.GAME_EVENTS_PLAY_BUTTON).click()
    check_multiple_logs_by_regex(driver, pattern=expected_pattern, events_to_check=['show', 'click'])
    with allure.step('Переключение на страницу открытой игры'):
        catalogue_page.switch_to_window(-1)
        redir_data = extract_redir_data_from_url(driver.current_url)
        for key, value in expected_dict.items():
            assert redir_data.get(key) == value, f'По ключу {key} не получили значение {value} в redir-data'
