import time

import allure
import pytest

from utilities.experimental_features.partner_events_utils import disable_partner_tooltip
from data.accounts.games_account_data import YNDX_WITH_GAMES
from data.accounts.playhop_account_data import XSOLLA_ADD_GAMES, XSOLLA_WITH_GAMES
from data.games import FIRST_GAME_TO_DELETE, SECOND_GAME_TO_DELETE, EXAMPLE_GAMES
from data.flags import SKIP_GUARD
from data.langs_domains import DEFAULT_LANGS, DEFAULT_LANGS_WITH_RTL
from data.page_elements import DEAL_BADGE_TEXT
from data.profile import YOUR_GAME_BLOCK
from data.services_config_data import DEFAULT_SERVICE_LIST, DISTRIB_SERVICES, ServiceNames
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.catalogue_page_locators import CataloguePageLocators
from locators.game_page_locators import GamePageLocators
from locators.profile_page_locators import GamesProfilePageLocators, ProfilePageLocators
from mapping.catalogue.your_games_mapping import (
    test_add_game_to_my_games_catalogue_mapping,
    test_mobile_delete_game_from_my_games_catalogue_mapping,
    test_add_several_games_to_profile_your_games_mapping,
    test_mobile_hiding_your_games_section_mapping,
    test_recent_games_display_after_login_mapping,
    test_recent_games_display_in_change_state_mapping,
    test_delete_all_games_from_your_games_in_the_profile_mapping,
    test_delete_one_game_from_your_games_in_the_profile_mapping,
    test_no_game_rating_in_my_games_mapping,
    test_displaying_badge_promo_in_my_games_mapping,
    test_check_scroll_in_my_games_carousel_mapping,
)
from pages.base_pages import BasePage
from pages.catalogue.catalogue_pages import CataloguePage
from pages.game_pages import GamePage
from pages.profile_pages import ProfilePage
from utilities.catalogue.prepare_catalogue import hide_shortcut_popup, skip_no_ads
from utilities.common.utils import insert_data_into_locator, get_expected_lang
from utilities.game.utils import wait_game_added_to_my_games
from utilities.login.login_user import login_user
from utilities.common.skip_testing_entity import skip_test_by_env


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('is_login', [True, False])
@allure.description(test_add_game_to_my_games_catalogue_mapping)
@allure.severity(severity_level='NORMAL')
def test_add_game_to_my_games_catalogue(driver, config, platform, is_login, request):
    game_name, lang = '1212!', get_expected_lang(driver)
    game_url, catalogue_url = config.start_url(
        lang=lang, url=config.GAME_URL_1212, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT
    ), config.start_url(lang=lang)

    with allure.step('Открытие каталога'):
        driver.get(catalogue_url)
        catalogue_page = CataloguePage(driver)
    if is_login:
        account = request.getfixturevalue('temporary_account')
        login_user(driver, yandex_account=account, xsolla_account=XSOLLA_ADD_GAMES)
        catalogue_page.get_visible_element(CataloguePageLocators.HEADER_USER_PIC)
        if catalogue_page.is_element_present(CataloguePageLocators.PLAYED_GAME_HEADER, timeout=2.0):
            catalogue_page.delete_your_game_without_confirm(lang=lang)
    with allure.step('Проверка отсутствия блока "Мои игры"'):
        catalogue_page.element_invisible(CataloguePageLocators.PLAYED_GAME_HEADER)
    with allure.step(f'Открытие игры {game_name}'):
        driver.get(game_url)
        GamePage(driver)
        wait_game_added_to_my_games(driver)
    with allure.step('Открытие главной каталога'):
        driver.get(catalogue_url)
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Проверка URL у игры {game_name} из блока "Мои игры"'):
        your_game_titles_url = catalogue_page.get_your_game_urls()[0]
        assert catalogue_page.clean_compare(
            your_game_titles_url, game_url
        ), f'URL первой игры {game_name} в блоке "Мои игры" каталога не совпадает с ожидаемым'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.slow
@allure.description(test_mobile_delete_game_from_my_games_catalogue_mapping)
@allure.severity(severity_level='NORMAL')
def test_mobile_delete_game_from_my_games_catalogue(driver, config, lang):
    game_url_1212 = config.start_url(lang, url=config.GAME_URL_1212, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT)
    game_url_hedgies = config.start_url(lang, url=config.GAME_URL_HEDGIES, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT)
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = BasePage(driver)
    with allure.step('Проверка отсутствия блока "Мои игры"'):
        catalogue_page.element_invisible(CataloguePageLocators.PLAYED_GAME_HEADER)
    with allure.step('Открытие игры "1212!"'):
        driver.get(game_url_1212)
        GamePage(driver)
    with allure.step('Открытие игры "Ежики!"'):
        driver.get(game_url_hedgies)
        GamePage(driver).element_invisible(GamePageLocators.SPLASHSCREEN_GAME_ICON, timeout=15)
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    your_game_titles_text_before = len(catalogue_page.get_your_game_titles())
    catalogue_page.delete_your_games(lang)
    your_game_titles_text_after = len(catalogue_page.get_your_game_titles())
    with allure.step('Проверка удаления игры из блока "Мои игры"'):
        assert (
            your_game_titles_text_after == your_game_titles_text_before - 1
        ), 'Блок "Мои игры" должен содержать на 1 игру меньше'
    with allure.step('Проверка удаления игры из блока "Мои игры" после обновления страницы'):
        driver.refresh()
        catalogue_page = CataloguePage(driver)
        your_game_titles_text_refresh = len(catalogue_page.get_your_game_titles())
        assert (
            your_game_titles_text_refresh == your_game_titles_text_after
        ), 'Блок "Мои игры" после обновления страницы не должен содержать удаленных игр'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_mobile_hiding_your_games_section_mapping)
@allure.severity(severity_level='NORMAL')
def test_mobile_hiding_your_games_section(driver, lang, config):
    driver.get(config.start_url(lang))
    hide_shortcut_popup(driver)
    with allure.step('Пропустить рекламу'):
        skip_no_ads(driver)
    driver.get(config.start_url(lang))
    with allure.step('Открытие рекомендованной игры'):
        catalogue_page = CataloguePage(driver)
        catalogue_page.click_recomended_game()
    with allure.step('Переключение на вкладку с рекомендованной игрой'):
        catalogue_page.switch_to_window(-1)
    driver.refresh()  # Рефреш добавлен, чтобы применилась мобильная эмуляция
    game_page = GamePage(driver)
    if driver.games_service not in DISTRIB_SERVICES:
        game_page.close_guard_dialogue()
    with allure.step('Клик на браузерную кнопку "Назад"'):
        driver.back()
    with allure.step('Переключение на страницу каталога'):
        catalogue_page.switch_to_window(0)
        catalogue_page = CataloguePage(driver)
    catalogue_page.delete_your_game_without_confirm(lang)
    catalogue_page.element_invisible(
        CataloguePageLocators.PLAYED_FEED, timeout=5
    ), 'Секция "Мои игры" видна после удаления всех игр и ожидания 5 сек'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_recent_games_display_after_login_mapping)
@allure.severity(severity_level='NORMAL')
def test_recent_games_display_after_login(driver, config, lang, platform):
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    profile_page.check_no_games_in_the_my_games_section()
    login_user(driver, lang=lang, yandex_account=YNDX_WITH_GAMES)
    profile_page.check_recent_games_block_is_not_empty()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang, expected_name_button', [('ru', 'Готово'), ('en', 'Done')])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_recent_games_display_in_change_state_mapping)
@allure.severity(severity_level='NORMAL')
def test_recent_games_display_in_change_state(driver, config, lang, platform, expected_name_button):
    with allure.step('Открытие страницы профиля в залогине'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        login_user(driver, lang=lang, yandex_account=YNDX_WITH_GAMES)
        profile_page = ProfilePage(driver)
        disable_partner_tooltip(driver, lang=lang)
    profile_page.check_recent_games_block_is_not_empty()
    with allure.step('Клик по кнопке "Изменить" в блоке "Ваши игры" на странице профиля'):
        state_button = profile_page.get_visible_element(ProfilePageLocators.PROFILE_RECENT_GAMES_STATE_BUTTON)
        state_button_text = state_button.text
        state_button.click()
        current_name_button_text = profile_page.get_visible_element(
            ProfilePageLocators.PROFILE_RECENT_GAMES_STATE_BUTTON
        ).text
    with allure.step(f'Проверка, что название кнопки {state_button_text} сменилось на {expected_name_button}'):
        assert (
            current_name_button_text == expected_name_button
        ), f'Ожидали, что после клика - название кнопки {state_button_text} сменится на {expected_name_button}'
    with allure.step('Проверка, что на карточках сыгранных игр появились крестики'):
        profile_page.check_delete_button_visible_on_games_card_block()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('games_to_delete', [[FIRST_GAME_TO_DELETE, SECOND_GAME_TO_DELETE]], ids=['two_games'])
@allure.description(test_delete_one_game_from_your_games_in_the_profile_mapping)
def test_delete_one_game_from_your_games_in_the_profile(
    driver, config, lang, platform, games_to_delete, auth_profile_with_prepared_games
):
    auth_profile_with_prepared_games.click_edit_button_on_your_games_block()
    auth_profile_with_prepared_games.check_delete_button_visible_on_games_card_block()
    auth_profile_with_prepared_games.click_delete_game_btn_on_expected_game(SECOND_GAME_TO_DELETE)
    time.sleep(0.5)  # Поставил из-за того, что есть временный лаг какой-то
    auth_profile_with_prepared_games.click_edit_button_on_your_games_block()
    with allure.step('Обновляем страницу и проверяем что игра до сих пор не отображается'):
        driver.refresh()
        auth_profile_with_prepared_games.element_invisible(
            insert_data_into_locator(GamesProfilePageLocators.NEEDED_GAME_CARD, SECOND_GAME_TO_DELETE)
        )
    with allure.step('Переходим на страницу каталога и проверяем что игра НЕ отображается в блоке "Мои игры"'):
        driver.get(config.start_url(lang=lang))
        auth_profile_with_prepared_games.element_invisible(
            insert_data_into_locator(CataloguePageLocators.YOUR_GAMES_NEEDED_GAME_CARD, SECOND_GAME_TO_DELETE), 10
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_add_several_games_to_profile_your_games_mapping)
@allure.severity(severity_level='NORMAL')
def test_add_several_games_to_profile_your_games(driver, config, lang, platform):
    game_url_1212 = config.start_url(lang, url=config.GAME_URL_1212, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT)
    game_url_hedgies = config.start_url(lang, url=config.GAME_URL_HEDGIES, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT)
    with allure.step('Открытие игры 1212!'):
        driver.get(game_url_1212)
        GamePage(driver).element_invisible(GamePageLocators.SPLASHSCREEN_GAME_ICON, timeout=15)
        wait_game_added_to_my_games(driver)
    with allure.step('Открытие игры Ежики'):
        driver.get(game_url_hedgies)
        GamePage(driver).element_invisible(GamePageLocators.SPLASHSCREEN_GAME_ICON, timeout=15)
        wait_game_added_to_my_games(driver)
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
    with allure.step('Проверка игры в блоке "Мои игры" на странице профиля'):
        profile_page = ProfilePage(driver)
        profile_your_games = profile_page.get_visible_element(
            GamesProfilePageLocators.PROFILE_RECENT_GAMES_WIDGET_TITLE
        ).text
        assert (
            profile_your_games == YOUR_GAME_BLOCK[lang]
        ), f'Название заголовка {YOUR_GAME_BLOCK[lang]} не совпало. Получили - {profile_your_games}'
    with allure.step('Проверка названий добавленных игр в блоке "Мои игры" на странице профиля'):
        your_game_titles_text = profile_page.get_your_game_titles(profile_page=True)
        assert (
            your_game_titles_text[0] == EXAMPLE_GAMES[lang][0]
        ), f'У первой игры неверное название, ожидали {EXAMPLE_GAMES[lang][0]}, получили - {your_game_titles_text[0]}'
        assert (
            your_game_titles_text[1] == EXAMPLE_GAMES[lang][1]
        ), f'У второй игры неверное название, ожидали {EXAMPLE_GAMES[lang][1]}, получили - {your_game_titles_text[1]}'
    with allure.step('Проверка URL всех игр в блоке "Мои игры" на странице профиля'):
        your_game_titles_urls = profile_page.get_your_game_urls(profile_page=True)
        assert profile_page.clean_compare(
            your_game_titles_urls[0], game_url_hedgies
        ), f'URL первой игры {EXAMPLE_GAMES[lang][0]} в блоке "Мои игры" каталога не совпадает с ожидаемым'
        assert profile_page.clean_compare(
            your_game_titles_urls[1], game_url_1212
        ), f'URL второй игры {EXAMPLE_GAMES[lang][1]} в блоке "Мои игры" каталога не совпадает с ожидаемым'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('games_to_delete', [[FIRST_GAME_TO_DELETE, SECOND_GAME_TO_DELETE]], ids=['two_games'])
@allure.description(test_delete_all_games_from_your_games_in_the_profile_mapping)
def test_delete_all_games_from_your_games_in_the_profile(
    driver, config, lang, platform, games_to_delete, auth_profile_with_prepared_games
):
    auth_profile_with_prepared_games.click_edit_button_on_your_games_block()
    for game in games_to_delete:
        auth_profile_with_prepared_games.click_delete_game_btn_on_expected_game(game_id=game)
    with allure.step('Проверяем что игры не отображаются и что отображается заглушка'):
        auth_profile_with_prepared_games.get_visible_element(
            GamesProfilePageLocators.PROFILE_RECENT_GAMES_EMPTY_SECTION
        )
        auth_profile_with_prepared_games.get_visible_element(GamesProfilePageLocators.GO_TO_GAMES_LINK)
        for game in games_to_delete:
            auth_profile_with_prepared_games.element_invisible(
                insert_data_into_locator(GamesProfilePageLocators.NEEDED_GAME_CARD, game)
            )
    with allure.step('Переходим на страницу каталога и проверяем что блок "Мои игры" не отображается'):
        driver.get(config.start_url(lang=lang))
        auth_profile_with_prepared_games.element_invisible(CataloguePageLocators.PLAYED_GAME)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.description(test_no_game_rating_in_my_games_mapping)
def test_no_game_rating_in_my_games(driver, config, platform):
    driver.get(config.start_url())
    login_user(driver, yandex_account=YNDX_WITH_GAMES)
    with allure.step('Открытие страницы каталога'):
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка, что у карточек "Моих игр" нет игрового рейтинга'):
        played_games = catalogue_page.get_visible_elements(CataloguePageLocators.YOUR_GAME_CARD)
        for game in played_games[:10]:  # проверяем первые 10 игр для неизбыточности теста и его длительности
            catalogue_page.element_invisible(CataloguePageLocators.GAME_CARD_QUALITY_BADGE, parent_element=game)
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    with allure.step('Проверка, что у Моих игр нет игрового рейтинга в профиле'):
        profile_page.wait_element_not_to_appear(CataloguePageLocators.GAME_CARD_QUALITY_BADGE, check_time=4)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # only Yandex scenario
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@allure.description(test_displaying_badge_promo_in_my_games_mapping)
def test_displaying_badge_promo_in_my_games(driver, config, lang, platform):
    with allure.step('Открытие страницы "Скидки и акции"'):
        driver.get(config.start_url(lang, url=config.PROMOS_URL))
        catalogue_page = CataloguePage(driver)
    game_title = catalogue_page.click_promo_card_and_get_title(lang)
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        driver.refresh()
    with allure.step(f'Поиск игры {game_title} в блоке "Мои игры"'):
        game_card_locator = insert_data_into_locator(
            CataloguePageLocators.YOUR_GAMES_NEEDED_GAME_CARD_TITLE, game_title
        )
        game_card = catalogue_page.get_visible_element(game_card_locator)
    with allure.step(f'Проверка, что для игры {game_title} показывается бейдж "Акция"'):
        badge_locator = insert_data_into_locator(CataloguePageLocators.GAME_CARD_BADGE, DEAL_BADGE_TEXT[lang])
        badge = catalogue_page.get_visible_element(badge_locator, parent_element=game_card)
        expected_name_badge = DEAL_BADGE_TEXT[lang]
    with allure.step(f'Проверка, что для локали {lang} название у бейджа - {expected_name_badge}'):
        assert (
            badge.text == expected_name_badge
        ), f'Текущее название у бейджа в {lang} локали - {badge.text}, ожидали - {expected_name_badge}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_check_scroll_in_my_games_carousel_mapping)
def test_check_scroll_in_my_games_carousel(driver, config):
    skip_test_by_env(
        config,
        ['games-test', 'prestable'],
        reason='список моих игр в тестовых окружениях может очищаться (карусель со стрелками не отображается, если в блоке недостаточно карточек игр)',
    )
    driver.get(config.start_url())
    login_user(driver, yandex_account=YNDX_WITH_GAMES, xsolla_account=XSOLLA_WITH_GAMES)
    with allure.step('Открытие страницы каталога'):
        catalogue_page = CataloguePage(driver)
    catalogue_page.get_your_games_feed()
    arrow_locator = CataloguePageLocators.PLAYED_GAME_ARROW
    catalogue_page.click_arrow_carousel(arrow_locator, 'Right')
    catalogue_page.click_arrow_carousel(arrow_locator, 'Left')
