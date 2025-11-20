import pytest
import allure
import time

from locators.catalogue_page_locators import CataloguePageLocators
from data.services_config_data import MAIN_SERVICES, DEFAULT_SERVICE_LIST
from data.accounts.games_account_data import YNDX_WITH_GAMES
from data.accounts.playhop_account_data import XSOLLA_WITH_GAMES
from pages.catalogue.catalogue_pages import CataloguePage
from utilities.login.login_user import login_user
from utilities.metrika.request_and_metrika import get_log_by_regex, count_events_by_regex
from utilities.common.skip_testing_entity import skip_test_by_env
from mapping.metrika.test_catalogue_header_mapping import (
    test_metrika_stcky_header_button_mapping,
    test_metrika_stcky_header_games_mapping,
)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_stcky_header_button_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_stcky_header_button(driver, config, platform):
    skip_test_by_env(
        config,
        ['games-test', 'prestable'],
        reason='Список моих игр в тестовых окружениях может очищаться',
    )
    # TODO: Расширить на все платформы, когда тоггл FEATURETOGGLES-25623 расширят на мобилки
    if driver.games_service not in MAIN_SERVICES and platform == 'mobile':
        pytest.skip('Скип мобильных платформ для всех сервисов, кроме YANDEX и PLAYHOP')
    expected_pattern_catalogue = r'type=show(?=.*\bitem=block\b)(?=.*\bblock=recent_games_compact\b)'
    expected_pattern_button = r'type=click(?=.*\bitem=button\b)(?=.*\bblock=recent_games_compact\b)'
    with allure.step('Открытие каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    with allure.step('Логин пользователем с моими играми'):
        login_user(
            driver,
            yandex_account=YNDX_WITH_GAMES,
            xsolla_account=XSOLLA_WITH_GAMES,
        )
    with allure.step('Скролл каталога'):
        catalogue_page.scroll_screens(1)
    catalogue_page.get_header_element()
    assert get_log_by_regex(
        driver, post_data_pattern=expected_pattern_catalogue
    ), 'Должно отправляться событие "type=show" при скролле каталога'
    catalogue_page.click_my_games_button_in_sticky_header()
    assert get_log_by_regex(
        driver, post_data_pattern=expected_pattern_button
    ), 'Должно отправляться событие "type=click" после клика на кнопку "Мои игры"'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_metrika_stcky_header_games_mapping)
@allure.severity(severity_level='CRITICAL')
def test_metrika_stcky_header_games(driver, config, platform):
    skip_test_by_env(
        config,
        ['games-test', 'prestable'],
        reason='Список моих игр в тестовых окружениях может очищаться',
    )

    expected_pattern_count_games = r'type=show(?=.*item=game)(?=.*block=recent_games_compact)'
    expected_pattern_game_card = r'type=click(?=.*\bitem=game\b)(?=.*\bblock=recent_games_compact\b)'

    # TODO: Расширить на все платформы, когда тоггл FEATURETOGGLES-25623 расширят на мобилки
    if driver.games_service not in MAIN_SERVICES and platform == 'mobile':
        pytest.skip('Скип мобильных платформ для всех сервисов, кроме YANDEX и PLAYHOP')

    with allure.step('Открытие каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    with allure.step('Логин пользователем с моими играми'):
        login_user(
            driver,
            yandex_account=YNDX_WITH_GAMES,
            xsolla_account=XSOLLA_WITH_GAMES,
        )

    with allure.step('Скролл каталога и получение карточек из шапки'):
        catalogue_page.scroll_screens(1)
        my_games_cards = catalogue_page.get_visible_elements(CataloguePageLocators.YOUR_GAME_COMPACT)
        # ограничиваем максимальное количество событий для поиска до 3
        expected_games_count = min(len(my_games_cards), 3)
    with allure.step('Проверка количества событий type=show'):
        time.sleep(10)  # Событие появляется с задержкой
        count_events_by_regex(driver, pattern=expected_pattern_count_games, min_expected_count=expected_games_count)
    catalogue_page.click_game_in_sticky_header()
    assert get_log_by_regex(
        driver, post_data_pattern=expected_pattern_game_card
    ), 'Должно отправляться событие "type=click" после клика на игру из блока "Мои игры"'
