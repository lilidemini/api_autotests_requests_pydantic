import allure
import pytest

from utilities.currency.full_buy import set_user_homeland
from utilities.currency.utils import change_user_balance
from data.flags import SKIP_GUARD
from data.games import GAME_COFFEE_ID
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from utilities.metrika.request_and_metrika import get_request_sent_with_retries
from locators.game_page_locators import GamePageLocators
from pages.base_pages import BasePage


@allure.step('Пропускаем диалог мержа сохранений')
def skip_merge_dialogue(driver):
    game_page = BasePage(driver)
    game_page.check_app_context(GamePageLocators.MERGE_DIALOG_OPTION_BUTTON_UNITED)
    if driver.find_elements(*GamePageLocators.MERGE_DIALOG_OPTION_BUTTON_UNITED):
        driver.find_elements(*GamePageLocators.MERGE_DIALOG_OPTION_BUTTON_UNITED)[0].click()


@allure.step('Проверка в фуллскрине игра или нет')
def check_fullscreen(driver, is_fullscreen=True):
    opened_in_fullscreen = (
        True if driver.execute_script("var element = document.fullscreenElement; return element") else False
    )
    assert is_fullscreen == opened_in_fullscreen, (
        f'Expected window to be '
        f'{"NOT " if not is_fullscreen else ""}'
        f'in fullscreen mode, but it was '
        f'{"NOT " if not opened_in_fullscreen else ""}'
        f'in fullscreen mode'
    )


@allure.step('Открываем по порядку игры из списка: {games}')
def play_some_games(driver, config, lang, games):
    for game in games:
        driver.get(config.start_url(lang=lang, game_id=game, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        wait_game_added_to_my_games(driver)


@allure.step('Ожидание добавления игры в Мои игры')
def wait_game_added_to_my_games(driver):
    """
    По этому запросу мы дожидаемся добавления игры в Мои игры.
    Если ответ от ручки recent_games так и не пришел, фейлим тест
    """
    expected_request, expected_code = '/recent-games', 204
    response = get_request_sent_with_retries(
        driver, expected_request_url=expected_request, sleep_time=0.1, retries=50, expected_code=expected_code
    )
    if not response:
        pytest.fail(f'Не получили ответ от ручки API ({expected_request}), обозначающий добавление игры в Мои игры')


@allure.step('Выключить всплывающие окна')
def disable_unexpected_alert(driver):
    script = (
        'Page.addScriptToEvaluateOnNewDocument',
        {'source': """ window.alert = () => {}; window.confirm = () => true; window.prompt = () => null; """},
    )
    if driver.is_local_run:
        driver.execute_cdp_cmd(*script)
    else:
        driver.send(*script)


@allure.step('Открытие игры кофе и подготовка пользователя')
def open_game_coffee_and_prepare_user(driver, config, lang, country_code=None, currency_amount=None):
    from pages.game_coffee_page import GameCoffeePage

    with allure.step('Открываем страницу игры'):
        driver.get(
            config.start_url(game_id=GAME_COFFEE_ID, draft=True, lang=lang, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT)
        )
    with allure.step(f'Выставляем пользователю страну {country_code}'):
        if country_code:
            set_user_homeland(driver=driver, config=config, homeland=country_code)
    with allure.step(f'Пополняем баланс пользователя на {currency_amount} коинов'):
        if currency_amount:
            change_user_balance(driver, config, is_login=False, currency_amount=currency_amount)
    game_page = GameCoffeePage(driver)
    game_page.wait_for_game_to_load(timeout=7)
    return game_page
