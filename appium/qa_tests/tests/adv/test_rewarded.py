import allure
import pytest

from data.langs_domains import DEFAULT_LANGS
from data.services_config_data import MAIN_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.adv_locators import RewardedVideoLocators, InterstitialLocators
from mapping.adv.rewarded_mapping import (
    test_ad_rewarded_1212_mapping,
    test_yandex_rewarded_ad_for_game_without_fullscreen_mapping,
)
from pages.game_pages import GamePage


@pytest.mark.sanity
@pytest.mark.not_for_headless
@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@allure.description(test_ad_rewarded_1212_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
def test_ad_rewarded_1212(driver, config, platform, final_search_for_adv_error):
    with allure.step('Переходим на страницу игры'):
        driver.get(config.start_url(url=config.GAME_URL_1212_INGAME_CHECKS, params=SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
    # гард оставлен для проверки Rewarded РСЯ на всех платформах
    # этот тест специально оставлен для проверки рекламы на реальных блоках
    game_page.close_guard_dialogue()
    game_page.click_rewarded_video_1212()
    game_page.check_app_context(InterstitialLocators.MODAL_AD_CROSS_UNITED, 1)
    game_page.wait_rewarded_video_button()
    game_page.close_rewarded_video_button_1212()
    assert game_page.get_gifts_blocks_list_1212(), 'Подарок не был получен после просмотра ревардед рекламы'


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('SDK методы: после удаления контейнера с рекламой вызов ревардеда возвращает статус "opened"')
@allure.severity(severity_level='CRITICAL')
def test_adv_game_disappeared_container_on_start(driver, lang, config, game_with_sdk):
    assert game_with_sdk.remove_yandex_video_container(), 'Скрипт удаления контейнера ревардед рекламы РСЯ не сработал'
    result, error = game_with_sdk.show_rewarded_video()
    assert result == 'opened', (
        f'После удаления контейнера рекламы скрипт вызова ревардед рекламы showRewardedVideo '
        f'должен вернуть статус opened, но получили: {result}'
    )


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(
    'SDK методы: повторный показ рекламы после удаления контейнера с рекламой вызывает ошибку '
    '"Another ad already opened" (тест будет переписан после изменения реализации)'
)
@allure.severity(severity_level='CRITICAL')
def test_adv_game_disappeared_container_after_show(driver, lang, config, game_with_sdk):
    expected_error = 'Another ad already opened'

    result, error = game_with_sdk.show_rewarded_video()
    assert (
        result == 'opened'
    ), f'Cкрипт вызова ревардед рекламы showRewardedVideo должен вернуть статус opened, но получили: {result}'
    assert game_with_sdk.remove_yandex_video_container(), 'Скрипт удаления контейнера ревардед рекламы РСЯ не сработал'
    result, error = game_with_sdk.show_rewarded_video()
    assert error is not None, 'Не получили ожидаемую ошибку после вызова window.___yaGamesSDK.adv.showRewardedVideo'
    assert expected_error in str(
        error
    ), f'Полученная ошибка не содержит "{expected_error}", фактический результат: "{error}"'


@pytest.mark.applicable_services(*MAIN_SERVICES)  # договорились тестировать РСЯ рекламу только на основных доменах
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_yandex_rewarded_ad_for_game_without_fullscreen_mapping)
@allure.severity(severity_level='CRITICAL')
def test_yandex_rewarded_ad_for_game_without_fullscreen(
    driver, lang, config, platform, opened_game_skip_guard, final_search_for_adv_error
):
    locator = RewardedVideoLocators.RV_MODAL_REWARDED if driver.is_mobile else RewardedVideoLocators.RV_PCODE_AD_COUNTER
    opened_game_skip_guard.trigger_rewarded_ad()
    opened_game_skip_guard.assert_adv_is_presented(locator=locator)
