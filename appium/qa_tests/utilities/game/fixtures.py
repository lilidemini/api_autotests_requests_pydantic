import random
import time

import allure
import pytest

from data.langs_domains import LANG_EN
from utilities.login.login_user import login_user
from data.adv_data import REWARDED_BLOCK_URL, InternationalAdvTypes
from data.flags import SKIP_GUARD, USA_FAKEGEO, DEBUG_MODE
from data.games import GAME_HEDGIES_APP_ID, GAME_1212_APP_ID
from data.testdata import SKIP_SPLASH_SCREEN_WAIT, APP_ID_STR
from locators.adv_locators import InterstitialLocators, RewardedVideoLocators
from locators.game_page_locators import GamePageElements
from locators.left_menu_page_locators import LeftMenuPageLocators
from pages.advertisement.google_instream_page import GoogleInstream
from pages.catalogue.catalogue_pages import CataloguePage
from pages.error_pages import ErrorPage
from pages.game_pages import GamePage, GamePlayPopup
from pages.promo_pages import PromoOnboarding
from utilities.catalogue.prepare_catalogue import prepare_user_for_currency
from utilities.common.adv_helpers import get_flag_for_test_adv_blocks
from utilities.common.string_methods import merge_flags
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import (
    get_restrictions_404_url_for_locale,
    get_expected_lang,
)
from utilities.game.game_info_methods import get_game_without_rating
from utilities.game.utils import skip_merge_dialogue


@pytest.fixture
def interstitial_promo_onboarding(driver, config, lang, final_search_for_adv_error):
    """
    Фикстура, чтобы открыть игру с готовым Interstitial промо.
    Возвращает инициализированный попап PromoOnboarding().
    """
    url = (
        ServiceURLBuilder(config)
        .set_game_path(APP_ID_STR)
        .add_query_params(
            params={
                'flags': '{"adv-block":{"fullscreen":"none","rewarded":"none","fullscreen_landscape":"none"},"splash_screen_time_limit":1}',
                'debug-mode': 1,
                '_ym_debug': 1,
                **SKIP_GUARD,
            }
        )
        .set_lang_query_params(lang)
        .build()
    )
    driver.get(url)
    return PromoOnboarding(driver)


@pytest.fixture
def rewarded_promo_onboarding(driver, config, lang, final_search_for_adv_error):
    """
    Фикстура, чтобы открыть игру с готовым Rewarded промо.
    Возвращает инициализированный попап PromoOnboarding().
    """
    params = {'flags': REWARDED_BLOCK_URL}
    driver.get(config.start_url(url=config.GAME_URL_HEDGIES, lang=lang, params={**params, **SKIP_GUARD}))
    with allure.step('Инициализация страницы игры'):
        game_page = GamePage(driver)
    game_page.trigger_rewarded_ad()
    with allure.step('Проверка элементов рекламы'):
        game_page.check_app_context(InterstitialLocators.MODAL_AD_CROSS, 1)
        game_page.element_invisible(RewardedVideoLocators.RV_AD_COUNTER, 1)
    with allure.step('Инициализация и переключение на промо'):
        driver.switch_to.default_content()
        return PromoOnboarding(driver)


@pytest.fixture
def opened_1212_game_with_guard(driver, config, lang):
    """
    Фикстура, которая открывает по прямой ссылке игру "1212!" и возвращает инициализированную страницу GamePage()
    В тесте обязательно нужен параметр lang
    """
    params = SKIP_SPLASH_SCREEN_WAIT.copy()
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, url=config.GAME_URL_1212, params=params, metrika_debug=True))
    with allure.step('Инициализация страницы игры'):
        game_page = GamePage(driver)
        game_page.wait_for_game_to_load()
        game_page.guard_dialogue = GamePlayPopup(driver)
    return game_page


@pytest.fixture
def opened_game_with_guard(driver, config, lang):
    """
    Фикстура, которая открывает по прямой ссылке игру Ежики и возвращает инициализированную страницу GamePage()
    В тесте обязательно нужен параметр lang
    """
    params = SKIP_SPLASH_SCREEN_WAIT.copy()
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, game_id=GAME_HEDGIES_APP_ID, params=params, metrika_debug=True))
    with allure.step('Инициализация страницы игры'):
        game_page = GamePage(driver)
        game_page.wait_for_game_to_load()
        game_page.guard_dialogue = GamePlayPopup(driver)
    return game_page


@pytest.fixture
def opened_game_with_guard_default_lang(driver, config):
    """
    Фикстура, которая открывает по прямой ссылке игру Ежики и возвращает инициализированную страницу GamePage()
    Параметр lang определяется методом get_expected_lang
    """
    params = SKIP_SPLASH_SCREEN_WAIT.copy()
    lang = get_expected_lang(driver)
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang=lang, game_id=GAME_HEDGIES_APP_ID, params=params, metrika_debug=True))
    with allure.step('Инициализация страницы игры'):
        game_page = GamePage(driver)
        game_page.wait_for_game_to_load()
        game_page.guard_dialogue = GamePlayPopup(driver)
    return game_page


@pytest.fixture
def opened_game(driver, config, lang, opened_game_with_guard):
    """
    Фикстура, которая открывает по прямой ссылке игру Ежики, кликает на "Играть" в гарде
    и возвращает инициализированную страницу GamePage().
    В тесте обязательно нужен параметр lang
    """
    opened_game_with_guard.close_guard_dialogue()
    return opened_game_with_guard


@pytest.fixture
def opened_game_default_lang(driver, config, opened_game_with_guard_default_lang):
    """
    Фикстура, которая открывает по прямой ссылке игру Ежики, кликает на "Играть" в гарде и
    возвращает инициализированную страницу GamePage(). Параметр lang определяется методом get_expected_lang
    """
    opened_game_with_guard_default_lang.close_guard_dialogue()
    return opened_game_with_guard_default_lang


@pytest.fixture
def opened_game_with_leaderboard(driver, config, lang):
    """
    Фикстура, которая открывает по прямой ссылке игру с лидербордом, кликает на "Играть" в гарде
    и возвращает инициализированную страницу GamePage().
    В тесте обязательно нужен параметр lang
    """
    params = SKIP_SPLASH_SCREEN_WAIT.copy()
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, game_id=GAME_1212_APP_ID, params=params | SKIP_GUARD, metrika_debug=True))
    with allure.step('Инициализация страницы игры'):
        game_page = GamePage(driver)
        game_page.wait_for_game_to_load()
    return game_page


@pytest.fixture
def game_with_sdk(driver, config, opened_game_skip_guard) -> GamePage:
    """
    Фикстура, которая открывает по прямой ссылке игру, кликает на "Играть" в гарде
    После этого возвращается во фрейм игры и инициализирует SDK
    """
    with allure.step('Переключение на фрейм игры'):
        opened_game_skip_guard.switch_to_frame(GamePageElements.GAME_FRAME)
    with allure.step('Инициализация SDK'):
        driver.execute_script("YaGames.init().then(ysdk => window.___yaGamesSDK = ysdk);")
    driver.switch_to.default_content()
    return GamePage(driver)


@pytest.fixture
def opened_game_with_all_adv_types(driver, config, lang):
    """
    Фикстура, которая открывает по прямой ссылке игру, для которой при нажатии на кнопку "Играть"
    появляется фуллскрин реклама. Доступны также стики, а в игре доступна реклама за вознаграждение
    """
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang=lang, url=config.AD_CHECK_GAME_URL_OM_NOM_RUN))
    return GamePage(driver)


@pytest.fixture
@allure.step('Открытие игры со всеми типами рекламы и фейкгео США')
def opened_game_with_all_adv_types_rsya_waterfall(driver, config):
    """
    Фикстура, которая открывает по прямой ссылке игру, со всеми типами рекламы, с фейкгео CША,
    чтобы получить неподбор гугла и водопад на РСЯ
    """
    url_to_go = config.start_url(
        lang=LANG_EN,
        url=config.AD_CHECK_GAME_URL_OM_NOM_RUN,
        params=USA_FAKEGEO | DEBUG_MODE | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
        metrika_debug=True,
    )
    driver.get(url_to_go)
    return GamePage(driver)


@pytest.fixture
def opened_game_with_rw_and_without_fs_ads(driver, config, lang):
    """
    Фикстура, которая открывает по прямой ссылке игру, где отсутствует РСЯ fullscreen реклама, но есть РСЯ rewarded.
    Подходит и для desktop, и для mobile.
    """
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang=lang, url=config.GAME_URL_HEDGIES))
    return GamePage(driver)


@pytest.fixture
def opened_restricted_game(driver, config, lang):
    """
    Фикстура открывает ограниченную на локали игру (получаем 404 ошибку)
    """
    url = get_restrictions_404_url_for_locale(config, lang)
    driver.get(config.start_url(lang, url=url))
    return ErrorPage(driver)


@pytest.fixture
def opened_game_skip_guard(driver, config, lang):
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang=lang,
                game_id=GAME_HEDGIES_APP_ID,
                params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            )
        )
    return GamePage(driver)


@pytest.fixture
def game_by_authorized_user(driver, config, lang):
    """
    Фикстура, которая открывает по прямой ссылке игру Ежики, кликает на "Играть" в гарде и возвращает
    инициализированную страницу GamePage() под авторизованным пользователем.
    В тесте обязательно нужен параметр lang
    """
    prepare_user_for_currency(driver, config, lang, is_login=True)
    with allure.step('Открытие страницы игры'):
        url = config.start_url(lang, game_id=GAME_HEDGIES_APP_ID, params=SKIP_SPLASH_SCREEN_WAIT | SKIP_GUARD)
        driver.get(url)
        game_page = GamePage(driver)
    with allure.step('Закрытие гарда (клик на кнопку "Играть")'):
        skip_merge_dialogue(driver)
    return game_page


@pytest.fixture
def game_id_without_ratings(driver, config, lang):
    with allure.step('Открываем категорию "Новые"'):
        driver.get(config.start_url(lang, url=config.NEW_CATEGORY))
        category = CataloguePage(driver)
    games_ids = category.get_games_app_ids(config)
    return get_game_without_rating(config, games_ids)


@pytest.fixture
def open_random_tag(driver, config, lang):
    """
    Фикстура открывает произвольный тег из сайдбара каталога
    """
    with allure.step('Открываем каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    with allure.step('Открываем рандомный тег из сайдбара'):
        catalogue_page.expand_all_categories_and_tags()
        tags = catalogue_page.get_elements_from_sidebar(LeftMenuPageLocators.TAG)
        chosen_tag = random.choice(tags)
        catalogue_page.scroll_to_web_element(chosen_tag)
        chosen_tag.click()
        time.sleep(1)  # Ждем, пока загрузится тег
        return chosen_tag


@pytest.fixture
def get_rewarded_instream(driver, config):
    """
    Фикстура позволяет получить rewarded instream рекламу в игре "1212!"
    """
    flags_params = {
        'prebid_custom_block': '123',
        'prebid_rewarded_block': '123',
    }
    universal_blocks = get_flag_for_test_adv_blocks(InternationalAdvTypes.INSTREAM_REWARDED)
    full_flags = merge_flags(universal_blocks, flags_params)
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                url=config.GAME_URL_1212,
                params=full_flags | SKIP_GUARD,
            )
        )
        game_page = GamePage(driver)
        game_page.wait_for_game_to_load(timeout=15)
    game_page.click_rewarded_video_1212()
    google_instream = GoogleInstream(driver, timeout=20)
    return google_instream, game_page


@pytest.fixture
def opened_game_skip_guard_default_lang(driver, config, is_login: bool) -> GamePage:
    lang = get_expected_lang(driver)
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(lang=lang, game_id=GAME_HEDGIES_APP_ID, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT)
        )
        if is_login:
            login_user(driver, lang=lang)
    return GamePage(driver)
