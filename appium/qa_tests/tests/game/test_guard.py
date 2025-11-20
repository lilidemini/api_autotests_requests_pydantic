import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts
from selenium.common.exceptions import ElementClickInterceptedException

from utilities.common.skip_testing_entity import skip_test_for_desktop_int_services
from data.games import GAME_1212_APP_ID
from data.langs_domains import DEFAULT_LANGS
from data.locations import USA_WASHINGTON_FAKEGEO
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames, INT_SERVICES, XSOLLA_AUTH_SERVICES
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.app_page_locators import AppPageLocators, PlayhopAppPageLocators
from locators.catalogue_page_locators import CataloguePageLocators
from locators.game_page_locators import (
    GamePageLocators,
)
from locators.passport_locators import PassportPagesLocators
from mapping.game.guard_mapping import (
    test_play_dialogue_cancel_mapping,
    test_guard_dialogue_service_logo_mapping,
    test_guard_dialogue_unauthorized_and_authorized_mapping,
    test_guard_dialogue_login_button_mapping,
    test_guard_dialogue_login_button_if_not_logined_mapping,
    test_mobile_guard_dialogue_play_with_friends_login_to_invite_mapping,
    test_mobile_guard_dialogue_play_with_friends_invite_link_mapping,
    test_mobile_guard_dialogue_play_with_friends_login_button_mapping,
    test_mobile_guard_dialogue_play_with_friends_invite_button_mapping,
    test_play_dialogue_elements_text_mapping,
    test_guard_elements_new_rating_mapping,
    test_check_skip_guard_flag_mapping,
    test_mobile_open_game_from_similar_games_mapping,
)
from pages.app_pages import AppPage
from pages.base_pages import BasePage
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import (
    GamePage,
    GamePlayPopup,
)
from utilities.game.leaderboard_methods import check_clipboard
from utilities.login.login_user import login_user


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_play_dialogue_cancel_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_play_dialogue_cancel(driver, config, platform):
    skip_test_for_desktop_int_services(driver)

    with allure.step('Открываем страницу игры'):
        url = config.start_url(url=config.PLAY_URL)
        driver.get(config.start_url(url=config.PLAY_URL, params=SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
    with allure.step('Проверка перехода в каталог по кнопке Отмена/Назад в гарде'):
        game_page.play_dialogue = GamePlayPopup(driver)
        game_page.play_dialogue.click_cancel_button()
        assert url not in driver.current_url, f'Не перешли из страницы игры, текущая ссылка все еще {url}'


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_play_dialogue_elements_text_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_play_dialogue_elements_text(driver, config, platform):
    skip_test_for_desktop_int_services(driver)

    soft = SoftAsserts()
    with allure.step('Открываем страницу игры'):
        driver.get(config.start_url(url=config.PLAY_URL))
        game_page = GamePage(driver)
        game_page.guard_dialogue = GamePlayPopup(driver)
    game_page.guard_dialogue.soft_check_elements_on_game_play_popup(soft_assert=soft)
    soft.assert_all()
    with allure.step('Проверяем тексты в гарде'):
        assert (
            game_page.guard_dialogue.get_game_title_text().replace('Игра', '').strip() == 'Chess Kings'
        ), 'Нашли пустой заголовок игры в гарде'
        game_page.guard_dialogue.age_rating = game_page.guard_dialogue.get_age_rating_element()
        assert game_page.guard_dialogue.age_rating.text != '', 'Нашли пустой возрастной рейтинг в гарде'
        publisher_name = game_page.guard_dialogue.get_publisher_name()
        assert publisher_name != '', 'Нашли пустое имя разработчика в гарде'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform, orientation', [('desktop', ''), ('mobile', 'landscape'), ('mobile', 'portrait')])
@allure.severity(severity_level='CRITICAL')
@allure.description(test_guard_elements_new_rating_mapping)
def test_guard_elements_new_rating(driver, config, lang, platform, orientation):
    skip_test_for_desktop_int_services(driver, lang)

    params = {'fakegeo': USA_WASHINGTON_FAKEGEO} if lang == 'en' else None
    with allure.step('Открываем страницу игры'):
        driver.get(config.start_url(lang, url=config.GAME_URL_1212, params=params))
        game_page = GamePage(driver)
        game_page.guard_dialogue = GamePlayPopup(driver)
    game_page.guard_dialogue.check_guard_elements()
    game_page.guard_dialogue.check_new_rating()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_guard_dialogue_service_logo_mapping)
@allure.severity(severity_level='CRITICAL')
def test_guard_dialogue_service_logo(driver, config, platform, opened_game_with_guard_default_lang):
    skip_test_for_desktop_int_services(driver)

    opened_game_with_guard_default_lang.guard_dialogue.click_service_logo_btn()
    with allure.step('Проверка перехода в каталог по лого сервиса в гарде'):
        opened_game_with_guard_default_lang.switch_to_window(-1)
        CataloguePage(driver)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_guard_dialogue_unauthorized_and_authorized_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_guard_dialogue_unauthorized_and_authorized(driver, config, platform):
    skip_test_for_desktop_int_services(driver)

    with allure.step('Открываем страницу игры'):
        driver.get(config.start_url(url=config.EXTERNAL_HOSTING_GAME))
        game_page = GamePage(driver)
        game_page.guard_dialogue = GamePlayPopup(driver)
    with allure.step('Проверка гарда в залогине'):
        login_user(driver)
        game_page.wait_string_in_url(f'/{driver.service_config.paths.app}')
        game_page.guard_dialogue = GamePlayPopup(driver)
        game_page.element_invisible(GamePageLocators.AUTHORIZATION_BUTTON_GENERAL)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_guard_dialogue_login_button_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_guard_dialogue_login_button(driver, config, platform, opened_game_with_guard_default_lang):
    skip_test_for_desktop_int_services(driver)

    opened_game_with_guard_default_lang.guard_dialogue.click_guard_authorization_button()
    with allure.step('Проверка кнопки логина в гарде'):
        opened_game_with_guard_default_lang.switch_to_window(-1)
        if driver.games_service in XSOLLA_AUTH_SERVICES:
            assert 'xsolla' in driver.current_url, 'Не открылась страница xsolla авторизации'
        else:
            assert 'passport' in driver.current_url, 'Не открылась страница passport авторизации'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_guard_dialogue_login_button_if_not_logined_mapping)
@allure.severity(severity_level='CRITICAL')
def test_guard_dialogue_login_button_if_not_logined(driver, config, opened_game_with_guard_default_lang):
    opened_game_with_guard_default_lang.guard_dialogue.click_guard_authorization_button()
    with allure.step('Проверка кнопки логина в гарде'):
        opened_game_with_guard_default_lang.switch_to_window(-1)
        if config.INT_SERVICE:
            driver.close()
        else:
            passport_page = BasePage(driver)
            passport_page.get_visible_element(PassportPagesLocators.PASSPORT_BACK_BUTTON).click()
        opened_game_with_guard_default_lang.switch_to_window(0)
        game_page = GamePage(driver)
        game_page.guard_dialogue = GamePlayPopup(driver)
        game_page.guard_dialogue.get_guard_authorization_button()


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_mobile_guard_dialogue_play_with_friends_login_to_invite_mapping)
@allure.severity(severity_level='CRITICAL')
def test_mobile_guard_dialogue_play_with_friends_login_to_invite(driver, config, lang, opened_1212_game_with_guard):
    login_user(driver, lang=lang)
    with allure.step('Проверка инвайта в блоке "Вызов друзьям" в гарде'):
        guard_dialogue = opened_1212_game_with_guard.guard_dialogue
        guard_dialogue.swipe_curtain()
        guard_dialogue.swipe_to_invite_friends_lb_block()
        button_before = opened_1212_game_with_guard.get_visible_element(
            AppPageLocators.LEADERBOARD_PLAY_WITH_FRIENDS_BUTTON
        )
        before_text = button_before.text
        try:
            button_before.click()
        except ElementClickInterceptedException:
            guard_dialogue.swipe_to_(AppPageLocators.LEADERBOARD_FRIENDS_COVER)
            button_before.click()
        button_after = opened_1212_game_with_guard.get_visible_element(
            AppPageLocators.LEADERBOARD_PLAY_WITH_FRIENDS_BUTTON_CLICKED
        )
        assert before_text != button_after.text, f'Тест кнопки Приглашения "{before_text}" не изменился после клика'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip need mobile game page login
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_mobile_guard_dialogue_play_with_friends_invite_link_mapping)
@allure.severity(severity_level='CRITICAL')
def test_mobile_guard_dialogue_play_with_friends_invite_link(driver, config, lang, opened_1212_game_with_guard):
    login_user(driver, lang=lang)
    with allure.step('Проверка инвайта в блоке "Вызов друзьям" в гарде'):
        opened_1212_game_with_guard.prepare_guard_setting_on_server(config, game_id=GAME_1212_APP_ID, lang=lang)
        guard_dialogue = opened_1212_game_with_guard.guard_dialogue
        guard_dialogue.swipe_curtain()
        guard_dialogue.swipe_to_invite_friends_lb_block()
        button_before = opened_1212_game_with_guard.get_visible_element(
            AppPageLocators.LEADERBOARD_PLAY_WITH_FRIENDS_BUTTON
        )
        before_text = button_before.text
        try:
            button_before.click()
        except ElementClickInterceptedException:
            guard_dialogue.swipe_to_(AppPageLocators.LEADERBOARD_FRIENDS_COVER)
            button_before.click()
        button_after = opened_1212_game_with_guard.get_visible_element(
            AppPageLocators.LEADERBOARD_PLAY_WITH_FRIENDS_BUTTON_CLICKED
        )
        assert before_text != button_after.text, f'Тест кнопки Приглашения "{before_text}" не изменился после клика'
        check_clipboard(driver, config, '?join_leaderboard=')


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # выключили лидерборды для международных сервисов
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_mobile_guard_dialogue_play_with_friends_login_button_mapping)
@allure.severity(severity_level='CRITICAL')
def test_mobile_guard_dialogue_play_with_friends_login_button(driver, config, lang, opened_1212_game_with_guard):
    guard_dialogue = opened_1212_game_with_guard.guard_dialogue
    guard_dialogue.swipe_curtain()
    guard_dialogue.swipe_to_invite_friends_lb_block()
    guard_dialogue.click_lb_login_button()
    with allure.step('Проверка перехода на страницу авторизации из лидерборда'):
        opened_1212_game_with_guard.switch_to_window(-1)
        assert 'passport' in driver.current_url, 'Не открылась страница passport авторизации'
    login_user(driver, lang=lang, full=True)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip need mobile game page login
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_mobile_guard_dialogue_play_with_friends_invite_button_mapping)
@allure.severity(severity_level='CRITICAL')
def test_mobile_guard_dialogue_play_with_friends_invite_button(driver, config, lang, opened_1212_game_with_guard):
    login_user(driver, lang=lang)
    opened_1212_game_with_guard.prepare_guard_setting_on_server(config, game_id=GAME_1212_APP_ID, lang=lang)
    with allure.step('Проверка кнопки логина в лидерборде гарда'):
        guard_dialogue = opened_1212_game_with_guard.guard_dialogue
        guard_dialogue.swipe_curtain()
        guard_dialogue.swipe_to_invite_friends_lb_block()
        button_before = opened_1212_game_with_guard.get_visible_element(
            AppPageLocators.LEADERBOARD_PLAY_WITH_FRIENDS_BUTTON
        )
        before_text = button_before.text
        try:
            button_before.click()
        except ElementClickInterceptedException:
            guard_dialogue.swipe_to_(AppPageLocators.LEADERBOARD_FRIENDS_COVER)
            button_before.click()
        button_after = opened_1212_game_with_guard.get_visible_element(
            AppPageLocators.LEADERBOARD_PLAY_WITH_FRIENDS_BUTTON_CLICKED
        )
        assert before_text != button_after.text, f'Тест кнопки Приглашения "{before_text}" не изменился после клика'
        check_clipboard(driver, config, '?join_leaderboard=')


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip login from UGC
@allure.severity(severity_level='CRITICAL')
def test_mobile_guard_dialogue_authorization_from_ugc_feedback(driver, config, opened_game_with_guard_default_lang):
    guard_dialogue = opened_game_with_guard_default_lang.guard_dialogue
    guard_dialogue.swipe_curtain()
    guard_dialogue.swipe_to_ugc()
    with allure.step('Клик на кнопку логина в блоке с отзывами'):
        opened_game_with_guard_default_lang.element_clickable(AppPageLocators.UGC_AUTHORIZATION_BUTTON).click()
    with allure.step('Переключение на новую вкладку паспорта'):
        opened_game_with_guard_default_lang.switch_to_window(-1)
    login_user(driver, full=True)
    with allure.step('Переключение на предыдущую вкладку игры'):
        opened_game_with_guard_default_lang.switch_to_window(0)
    with allure.step('Проверка страницы игры'):
        guard_dialogue.swipe_curtain()
        guard_dialogue.swipe_to_ugc()
    with allure.step('Проверка отсутствия кнопки логина в блоке с отзывами'):
        opened_game_with_guard_default_lang.element_invisible(AppPageLocators.UGC_AUTHORIZATION_BUTTON)


@pytest.mark.applicable_services(*INT_SERVICES)
@allure.description('Тест на отсутствие блока с отзывами в гарде игры на Playhop в мобильной версии')
@allure.severity(severity_level='CRITICAL')
def test_playhop_mobile_guard_no_feedback_block(driver, config, opened_game_with_guard_default_lang):
    opened_game_with_guard_default_lang.guard_dialogue.swipe_curtain()
    with allure.step('Проверка, что блока с отзывами нет в гарде игры на Playhop'):
        opened_game_with_guard_default_lang.element_invisible(PlayhopAppPageLocators.UGC_AUTHORIZATION_BLOCK)


@pytest.mark.slow
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_check_skip_guard_flag_mapping)
@allure.severity(severity_level='CRITICAL')
def test_check_skip_guard_flag(driver, config):
    skip_guard_flag = {'flags': '{"skip_guard":true}'}
    with allure.step(f'Открытие страницы каталога с флагом {skip_guard_flag}'):
        driver.get(config.start_url(params=skip_guard_flag))
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_for_complete_page_load()
    catalogue_page.open_random_game()
    with allure.step('Переключаемся на новую вкладку с игрой'):
        catalogue_page.switch_to_window(1)
    with allure.step('Если появилась реклама - закрываем ее и инициализируем страницу игру без показа гарда'):
        game_page = GamePage(driver)
        game_page.close_fullscreen_adv_if_presented()
        game_page.element_invisible(GamePageLocators.GUARD_DIALOGUE)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_mobile_open_game_from_similar_games_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('orientation', ['portrait', 'landscape'])
def test_mobile_open_game_from_similar_games(driver, config, lang, orientation, opened_1212_game_with_guard):
    guard_dialogue = GamePlayPopup(driver)
    guard_dialogue.swipe_curtain()
    app_page = AppPage(driver)
    app_page.scroll_to_games_for_you()
    badge_promo = app_page.is_element_visible(CataloguePageLocators.GAME_CARD_WITH_PROMO_BADGE)
    app_page.soft_check_elements_games_for_you_carousel()
    app_page.check_similar_games_title(lang)
    app_page.open_game_from_similar_games()
    with allure.step('Переключение на новую вкладку'):
        app_page.switch_to_window(-1)
        GamePage(driver)
    app_page.check_similar_games_utm_in_url(badge_promo)
