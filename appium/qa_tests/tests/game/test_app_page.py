import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from selenium.common.exceptions import ElementClickInterceptedException

from data.accounts.games_account_data import YNDX_DEFAULT_ACCOUNT, YNDX_LEADERBOARD_ACCOUNT
from data.games import (
    TEST_GAME_ID,
    EXAMPLE_GAME_ID,
    GAME_1212_APP_ID,
    GAME_96458_INSTRUCTION_APP_PAGE,
    GAME_96458_DESCRIPTION_APP_PAGE,
)
from data.langs_domains import DEFAULT_LANGS_WITH_RTL, DEFAULT_LANGS
from data.page_elements import ABOUT_GAME, HOW_TO_PLAY
from data.services_config_data import ServiceNames, MAIN_SERVICES, DEFAULT_SERVICE_LIST
from locators.app_page_locators import AppPageLocators
from locators.catalogue_page_locators import CataloguePageLocators
from locators.game_page_locators import GamePageElements
from mapping.game.app_page_mapping import (
    test_app_page_elements_mapping,
    test_app_page_screenshots_buttons_mapping,
    test_close_button_mapping,
    test_login_group_leaderboard_mapping,
    test_group_leaderboard_mapping,
    test_authorized_group_leaderboard_mapping,
    test_leaderboard_open_from_game_menu_mapping,
    test_app_preview_video_loaded_mapping,
    test_check_app_page_elements_mapping,
    test_mobile_app_page_elements_mapping,
    test_common_leaderboard_authorized_with_leaderboard_mapping,
    test_common_leaderboard_unauthorized_with_leaderboard_mapping,
    test_open_game_from_similar_games_mapping,
    test_check_scroll_similar_games_in_guard_mapping,
    test_check_reviews_summary_in_guard_mapping,
)
from pages.app_pages import AppPage
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage, GamePlayPopup
from utilities.api_helpers.base_client import APIHelper
from utilities.api_helpers.helpers import get_auth_cookies
from utilities.api_helpers.leaderboards_autotests_handlers import LeaderboardsAutotestsAPIHelper
from utilities.catalogue.utils import get_expected_url_by_places
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import error_with_attach, get_expected_lang
from utilities.game.leaderboard_methods import get_leaderboard_data
from utilities.login.login_user import login_user


@pytest.mark.sanity
@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_app_page_elements_mapping)
@allure.severity(severity_level='CRITICAL')
def test_app_page_elements(driver, config, lang):
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, app_param=GAME_1212_APP_ID))
        app_page = AppPage(driver)
    soft = SoftAsserts()
    app_page.soft_check_elements_on_app_page(soft_assert=soft)
    actual_description_title = app_page.get_description_title_text()
    soft.assert_true(
        actual_description_title == ABOUT_GAME[lang],
        f'Ожидали увидеть заголовок {ABOUT_GAME[lang]}, получили {actual_description_title}',
    )
    actual_description = app_page.get_description_text()
    soft.assert_true(
        actual_description == GAME_96458_DESCRIPTION_APP_PAGE[driver.games_service][lang],
        f'Ожидали текст {GAME_96458_DESCRIPTION_APP_PAGE[driver.games_service][lang]} получили {actual_description}',
    )
    actual_instruction_title = app_page.get_instruction_title_text()
    soft.assert_true(
        actual_instruction_title == HOW_TO_PLAY[lang],
        f'Ожидали увидеть заголовок {HOW_TO_PLAY[lang]}, получили {actual_instruction_title}',
    )
    actual_instruction_text = app_page.get_instruction_text()
    soft.assert_true(
        actual_instruction_text == GAME_96458_INSTRUCTION_APP_PAGE[driver.games_service][lang],
        f'Ожидали текст {GAME_96458_INSTRUCTION_APP_PAGE[driver.games_service][lang]} получили {actual_instruction_text}',
    )
    soft.assert_true(app_page.get_game_media_content_elements(), 'Медиа-контент пустой')
    soft.assert_all()
    app_page.get_game_media_content_elements()[0].click()
    app_page.get_visible_elements(AppPageLocators.APP_MODAL_CARD_FULLSCREEN)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_mobile_app_page_elements_mapping)
@allure.severity(severity_level='CRITICAL')
def test_mobile_app_page_elements(driver, config, lang):
    """Find elements on gamepage"""
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, app_param=GAME_1212_APP_ID))
        app_page = AppPage(driver)
    soft = SoftAsserts()
    app_page.soft_check_elements_on_app_page(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_app_page_screenshots_buttons_mapping)
@allure.severity(severity_level='CRITICAL')
def test_app_page_screenshots_buttons(driver, config, lang):
    """Find elements on gamepage"""
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, app_param=182665))
        app_page = AppPage(driver)
        app_page.get_visible_element(GamePageElements.GAME_SCREENSHOT)
    with allure.step('Проверка кнопок прокрутки слайдера со скриншотами'):
        right_button = app_page.get_visible_element(GamePageElements.GAME_SCREEN_BUTTON_RIGHT)
        right_button.click()
        left_button = app_page.get_visible_element(GamePageElements.GAME_SCREEN_BUTTON_LEFT)
        for i in range(5):
            try:
                left_button.click()
                break
            except ElementClickInterceptedException as ae:
                if i == 4 and ae:
                    raise ae
                left_button = app_page.get_visible_element(GamePageElements.GAME_SCREEN_BUTTON_LEFT)
        app_page.get_visible_element(GamePageElements.GAME_SCREEN_BUTTON_RIGHT)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@allure.description(test_close_button_mapping)
@allure.severity(severity_level='CRITICAL')
def test_close_button(driver, config):
    with allure.step('Открытие страницы игры'):
        lang = get_expected_lang(driver)
        driver.get(config.start_url(lang, app_param=TEST_GAME_ID))
        app_page = AppPage(driver)
    app_page.close_app_modal()
    expected_url = config.MAIN_URL if lang == 'ru' else config.MAIN_URL_COM
    with allure.step('Проверка URL страницы каталога'):
        CataloguePage(driver)
        assert (
            expected_url in driver.current_url
        ), f'Ожидаемый url {expected_url} не совпал с фактическим {driver.current_url}'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # выключили лидерборды для международных сервисов
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_login_group_leaderboard_mapping)
@allure.severity(severity_level='NORMAL')
def test_login_group_leaderboard(driver, lang, config):
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, app_param=165392))
        app_page = AppPage(driver)
        app_page.scroll_down()
    app_page.click_leaderboard_login()
    login_user(driver, lang=lang)
    with allure.step('Проверка логина через лидерборд'):
        driver.get(config.start_url(lang, app_param=165392))
        app_page = AppPage(driver)
        app_page.scroll_down()
        app_page.get_visible_element(AppPageLocators.LEADERBOARD_INVITE_HEADER)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # выключили лидерборды для международных сервисов
@allure.description(test_group_leaderboard_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_group_leaderboard(driver, lang, config):
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, app_param=165392))
        app_page = AppPage(driver)
        app_page.scroll_down()
    with allure.step('Проверка текста приглашения в лидерборде в разлогине'):
        invite_txt = app_page.get_visible_element(AppPageLocators.LEADERBOARD_INVITE_HEADER, 10)
        app_page.element_clickable(AppPageLocators.LEADERBOARD_LOGIN_BUTTON)
        assert invite_txt.text, 'Не нашли текст приглашения в лидерборде'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # выключили лидерборды для международных сервисов
@allure.description(test_authorized_group_leaderboard_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_authorized_group_leaderboard(driver, lang, config):
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, app_param=165392))
        app_page = AppPage(driver)
        app_page.scroll_down()
    app_page.click_leaderboard_login()
    login_user(driver, lang=lang)
    driver.get(config.start_url(lang, app_param=165392))
    app_page = AppPage(driver)
    with allure.step('Проверка текста приглашения в лидерборде в залогине'):
        app_page.scroll_to_see(AppPageLocators.LEADERBOARD_INVITE_HEADER)
        invite_txt = app_page.get_visible_element(AppPageLocators.LEADERBOARD_INVITE_HEADER, 10)
        app_page.element_clickable(AppPageLocators.LEADERBOARD_INVITE_BUTTON)
        assert invite_txt.text, 'Не нашли текст приглашения в лидерборде'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # выключили лидерборды для международных сервисов
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_leaderboard_open_from_game_menu_mapping)
@allure.severity(severity_level='NORMAL')
def test_leaderboard_open_from_game_menu(driver, config, lang, opened_game_with_leaderboard):
    opened_game_with_leaderboard.click_menu_button()
    opened_game_with_leaderboard.challenge_friends_from_play_menu()
    opened_game_with_leaderboard.check_app_context(AppPageLocators.LEADERBOARD_TITLE)
    opened_game_with_leaderboard.leaderboard_elements_ex()


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # выключили лидерборды для международных сервисов
@allure.description(test_common_leaderboard_unauthorized_with_leaderboard_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
def test_common_leaderboard_unauthorized_with_leaderboard(driver, lang, config):
    game_id = 296390
    if 'games-prestable' in config.MAIN_URL or 'games-test' in config.MAIN_URL:
        with allure.step('Добавление пользователя в лидерборд'):
            helper = LeaderboardsAutotestsAPIHelper(config)
            table_id = helper.get_leaderboards(game_id)
            helper.post_user_leaderboards_score(login=YNDX_DEFAULT_ACCOUNT.login, score=8000, table_id=table_id)
    with allure.step('Открытие игры через /#app='):
        driver.get(config.start_url(lang, app_param=game_id))
        app_page = AppPage(driver)
    with allure.step('Получение топ-10 списка игроков из лидерборда'):
        app_page.get_visible_element(AppPageLocators.LEADERBOARD_TABLE)
        app_page.scroll_down()
        get_leaderboard_data(driver)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # выключили лидерборды для международных сервисов
@allure.description('Проверка отсутствия таблицы со списком игроков')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_common_leaderboard_unauthorized_without_leaderboard(driver, lang, config):
    if 'games-prestable' in config.MAIN_URL or 'games-test' in config.MAIN_URL:
        with allure.step('Очистка лидерборда'):
            helper = LeaderboardsAutotestsAPIHelper(config)
            table_id = helper.get_leaderboards(289666)
            helper.delete_leaderboard_users(table_id=table_id)
    with allure.step('Открытие игры'):
        driver.get(config.start_url(url=config.GAME_URL_EMPTY_LEADERBOARD, lang=lang, draft=True))
        game_page = GamePage(driver)
    GamePlayPopup(driver)
    game_page.open_info_page()
    with allure.step('Проверка отсутствия таблицы со списком игроков'):
        game_page.element_invisible(AppPageLocators.LEADERBOARD_TABLE)
        game_page.scroll_down()
    with allure.step('Проверка наличия блока пустого лидерборда'):
        empty_leaderboard = game_page.get_visible_element(AppPageLocators.LEADERBOARD_EMPTY)
        assert empty_leaderboard.text != '', 'Текст в блоке отсутствует'
    with allure.step('Проверка наличия кнопки "Играть"'):
        play_button_text = game_page.get_visible_element(AppPageLocators.PLAY_BUTTON, parent_element=empty_leaderboard)
        assert play_button_text.text != '', 'Текст кнопки "Играть" отсутствует'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # выключили лидерборды на других сервисах
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_common_leaderboard_authorized_with_leaderboard_mapping)
@allure.severity(severity_level='NORMAL')
def test_common_leaderboard_authorized_with_leaderboard(driver, lang, config):
    game_id = GAME_1212_APP_ID
    account = YNDX_LEADERBOARD_ACCOUNT
    if 'games-prestable' in config.MAIN_URL or 'games-test' in config.MAIN_URL:
        with allure.step('Добавление пользователя в лидерборд'):
            helper = LeaderboardsAutotestsAPIHelper(config)
            table_id = helper.get_leaderboards(game_id)
            helper.post_user_leaderboards_score(login=account.login, score=10000, table_id=table_id)
    with allure.step('Открытие игры через /#app='):
        driver.get(config.start_url(lang, app_param=game_id))
        app_page = AppPage(driver)
    with allure.step('Проверка наличия таблицы со списком игроков'):
        app_page.get_visible_element(AppPageLocators.LEADERBOARD_TABLE)
    app_page.click_leaderboard_login()
    login_user(driver, yandex_account=account)
    if 'games-prestable' in config.MAIN_URL or 'games-test' in config.MAIN_URL:
        with allure.step('Обновление настроек гарда на тестингах'):
            cookies = get_auth_cookies(driver)
            helper = APIHelper(config)
            helper.post_sdk_v1_player_private_info(cookies, game_id, lang=lang, guard=True)
    with allure.step('Открытие игры через /#app='):
        driver.get(config.start_url(lang, app_param=GAME_1212_APP_ID))
        app_page = AppPage(driver)
        app_page.scroll_down()
    leaderboard_data = get_leaderboard_data(driver)
    index = int(len(leaderboard_data) / 2)
    with allure.step(f'Проверка наличия {account.username} в списке игроков'):
        assert account.username in leaderboard_data, error_with_attach(
            f'{account.username} нет в списке топ-10 игроков из лидерборда', leaderboard_data
        )
    with allure.step(f'Проверка нахождения {account.username} на строке {index + 1}'):
        assert leaderboard_data[index] == account.username, f'{account.username} нет на строке {index + 1}'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # выключили лидерборды для международных сервисов
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Проверка отсутствия таблицы со списком игроков')
@allure.severity(severity_level='NORMAL')
def test_common_leaderboard_authorized_without_leaderboard(driver, lang, config):
    if 'games-prestable' in config.MAIN_URL or 'games-test' in config.MAIN_URL:
        with allure.step('Очистка лидерборда'):
            helper = LeaderboardsAutotestsAPIHelper(config)
            table_id = helper.get_leaderboards(289666)
            helper.delete_leaderboard_users(table_id=table_id)
    with allure.step('Открытие игры'):
        driver.get(config.start_url(url=config.GAME_URL_EMPTY_LEADERBOARD, lang=lang, draft=True))
        game_page = GamePage(driver)
    tabs = driver.window_handles
    game_page.guard_dialogue = GamePlayPopup(driver)
    game_page.open_info_page()
    with allure.step('Проверка отсутствия таблицы со списком игроков'):
        game_page.element_invisible(AppPageLocators.LEADERBOARD_TABLE)
    game_page.guard_dialogue.click_lb_login_button()
    with allure.step('Открылась новая вкладка'):
        game_page.new_window_opened(tabs, timeout=5)
    with allure.step('Переключение на новую вкладку'):
        game_page.switch_to_window(-1)
    login_user(driver, lang=lang, full=True)
    with allure.step('Проверка наличия блока пустого лидерборда'):
        empty_leaderboard = game_page.get_visible_element(AppPageLocators.LEADERBOARD_EMPTY)
        assert empty_leaderboard.text != '', 'Текст в блоке отсутствует'
    with allure.step('Проверка наличия кнопки "Играть"'):
        play_button_text = game_page.get_visible_element(AppPageLocators.PLAY_BUTTON, parent_element=empty_leaderboard)
        assert play_button_text.text != '', 'Текст кнопки "Играть" отсутствует'


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Tests search with one symbol and 400 error page')
@allure.severity(severity_level='NORMAL')
def test_search_query_param_cut_straight_app_link(driver, config, lang):
    driver.add_autotests_user_agent_postfix('EXPECTED_ERROR_CALL')
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang, url=config.SEARCH_URL, params={'query': 'x', 'header': 'no'}, app_param=EXAMPLE_GAME_ID
            )
        )
        AppPage(driver)
    with allure.step('Проверка отображения параметров в URL при открытии прямой ссылки на страницу игры'):
        current_url = driver.current_url
        assert 'query=' not in current_url, f'В текущей ссылке браузера не должно быть query, получили: "{current_url}"'
        assert 'header=no' in current_url, f'В ссылке браузера не нашли ожидаемый параметр header=no: "{current_url}"'


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('place', ['main_feed', 'search_page', 'developer_page', 'profile_page'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_app_preview_video_loaded_mapping)
@allure.severity(severity_level='NORMAL')
def test_app_preview_video_loaded(driver, lang, config, place, platform):
    with allure.step('Открытие модалки игры через /#app='):
        base_url = get_expected_url_by_places(config, place, lang)
        driver.get(ServiceURLBuilder(config, url=base_url).set_fragment(f'app={GAME_1212_APP_ID}').build())
        app_page = AppPage(driver)
    with allure.step('Поиск карточки с видео (всегда первая)'):
        video_preview = app_page.get_visible_element(AppPageLocators.APP_MODAL_CARD)
    with allure.step('Проверка, что спиннер загрузки скрылся спустя 10 секунд'):
        app_page.element_invisible(AppPageLocators.APP_MODAL_CARD_SPINNER, timeout=10, parent_element=video_preview)
    with allure.step('Проверка, что видео на карточке загрузится'):
        app_page.get_present_element(AppPageLocators.APP_MODAL_CARD_VIDEO, parent_element=video_preview)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_check_app_page_elements_mapping)
@allure.severity(severity_level='CRITICAL')
def test_check_app_page_elements(driver, config, lang, opened_1212_game_with_guard):
    with allure.step('Проверка наличия кнопки "Подробнее об игре" с переходом в app_page'):
        app_page = opened_1212_game_with_guard.open_info_page()
        soft = SoftAsserts()
        app_page.soft_check_elements_on_app_page(soft_assert=soft)
        soft.assert_all()
        app_page.check_rating_elements(lang)
    with allure.step('Проверка локализованного слова "Игра" для российской локализации'):
        if lang == 'ru' and driver.is_mobile:
            assert 'Игра' in app_page.get_game_title_text(), 'Слово "Игра" отсутствует в заголовке страницы'
    with allure.step('Закрытие информационной страницы и переход в игру'):
        app_page.close_app_modal()
        opened_1212_game_with_guard.close_guard_dialogue()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@allure.severity(severity_level='CRITICAL')
@allure.description(test_open_game_from_similar_games_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_open_game_from_similar_games(driver, config, lang, opened_game_skip_guard):
    app_page = opened_game_skip_guard.open_info_page()
    app_page.scroll_to_games_for_you()
    badge_promo = app_page.is_element_visible(CataloguePageLocators.GAME_CARD_WITH_PROMO_BADGE)
    app_page.soft_check_elements_games_for_you_carousel()
    app_page.check_similar_games_title(lang)
    app_page.open_game_from_similar_games()
    with allure.step('Переключение на новую вкладку'):
        app_page.switch_to_window(-1)
        GamePage(driver)
    app_page.check_similar_games_utm_in_url(badge_promo)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_check_scroll_similar_games_in_guard_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_check_scroll_similar_games_in_guard(driver, config, lang, opened_game_skip_guard):
    app_page = opened_game_skip_guard.open_info_page()
    app_page.scroll_to_games_for_you()
    arrow_locator = AppPageLocators.SIMILAR_GAMES_ARROW
    app_page.click_arrow_carousel(arrow_locator, 'Right')
    app_page.click_arrow_carousel(arrow_locator, 'Left')


@pytest.mark.applicable_services(ServiceNames.PLAYHOP, ServiceNames.ALLWEBGAMES)  # На момент написания теста блок
# отзывов генерится только на Playhop и Allwebgames. Отзывы обновляются каждые 90 дней
@allure.severity(severity_level='CRITICAL')
@allure.description(test_check_reviews_summary_in_guard_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_check_reviews_summary_in_guard(driver, config, platform):
    is_review_visible = False
    games_to_check = [
        config.GAME_URL_1212,
        config.GAME_URL_HEDGIES,
        config.GAME_URL_BUBBLE_AROUND,
        config.GAME_URL_BLOCK_PUZZLE,
    ]
    for game in games_to_check:
        with allure.step(f'Переходим на страницу игры {game}'):
            driver.get(config.start_url(url=game))
            game_page = GamePage(driver)
        game_page.open_info_page()
        app_page = AppPage(driver)
        is_review_visible = app_page.check_visible_players_say_block(game)
        if is_review_visible:
            break
    assert is_review_visible, 'Блок Игроки говорят не найден ни в одной из проверенных игр'


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description('Отсутствие ссылок для io-игр на страницах инфомарции об игре')
@allure.severity(severity_level='CRITICAL')
def test_check_no_links_for_io_games(driver, config):
    lang = get_expected_lang(driver)
    with allure.step('Открытие игры'):
        driver.get(config.start_url(url=config.GAME_IO, lang=lang))
        game_page = GamePage(driver)
    app_page = GamePlayPopup(driver)
    game_page.open_info_page()
    with allure.step('Получаем контент описания и проверяем, что он не содержит ссылок'):
        game_description = app_page.get_present_element(AppPageLocators.DESCRIPTION_SECTION).get_attribute('outerHTML')
        assert '<a href=' not in game_description, 'Ссылки на io-игры найдены на странице'
