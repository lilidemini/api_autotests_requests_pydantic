import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.flags import SKIP_GUARD
from locators.adv_locators import PopupAdvLocators
from pages.app_pages import AppPage
from data.games import DELETED_APP_ID_404, HIDDEN_DUE_TO_LOCALIZATION_APP_ID
from data.langs_domains import INT_LANGS
from data.services_config_data import DEFAULT_SERVICE_LIST, MAIN_SERVICES, NON_GEO_RESTRICTED_SERVICES, ServiceNames
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.catalogue_page_locators import CataloguePageLocators
from mapping.international.proxy_module_mapping import (
    test_try_to_close_gdpr_on_game_page_mapping,
    test_try_to_close_gdpr_on_catalog_mapping,
    test_accept_gdpr_on_game_page_mapping,
    test_accept_gdpr_on_catalog_mapping,
    test_404_by_restrictions_page_mapping,
    test_eu_only_404_page_similar_games_mapping,
    test_eu_only_displaying_age_badge_profile_mapping,
    test_404_by_deleted_game_mapping,
    test_check_app_page_elements_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.catalogue.gdpr_pages import GamesGoogleGdpr
from pages.error_pages import ErrorPage
from pages.game_pages import GamePage, GamePlayPopup, GameMenuPopup
from pages.profile_pages import ProfilePage
from utilities.common.utils import is_middle_layer


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_accept_gdpr_on_catalog_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_accept_gdpr_on_catalog(driver, config, platform):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang))
    with allure.step('Проверка что GDPR плашка отобразилась'):
        gdpr = GamesGoogleGdpr(driver)
    with allure.step('Принимаем GDPR плашку и проверяем, что она исчезла'):
        gdpr.accept_google_gdpr()
    with allure.step('Проверяем что после закрытия элементы каталога доступны'):
        catalogue_page = CataloguePage(driver)
    with allure.step('Открываем любую игру в каталоге и переключаемся на открытую вкладку'):
        game_card = driver.find_elements(*CataloguePageLocators.GAME_CARD)
        game_card[0].click()
        catalogue_page.switch_to_window(1)
    with allure.step('Проверяем что плашка GDPR не отображается'):
        assert not driver.find_gdpr_consent(), 'GDPR плашка появилась повторно'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_accept_gdpr_on_game_page_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_accept_gdpr_on_game_page(driver, config, platform):
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang, url=config.GAME_URL_1212, params=SKIP_SPLASH_SCREEN_WAIT
            )
        )
    with allure.step('Проверка что GDPR плашка отобразилась'):
        gdpr = GamesGoogleGdpr(driver)
    gdpr.accept_google_gdpr()
    GamePage(driver)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_try_to_close_gdpr_on_catalog_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_try_to_close_gdpr_on_catalog(driver, config, platform):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang))
    with allure.step('Проверка что GDPR плашка отобразилась'):
        gdpr = GamesGoogleGdpr(driver)
    gdpr.try_to_click_miss_gdpr()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_try_to_close_gdpr_on_game_page_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_try_to_close_gdpr_on_game_page(driver, config, platform):
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang, url=config.GAME_URL_1212, params=SKIP_SPLASH_SCREEN_WAIT
            )
        )
    with allure.step('Проверка что GDPR плашка отобразилась'):
        gdpr = GamesGoogleGdpr(driver)
    gdpr.try_to_click_miss_gdpr(game_page=True)


@pytest.mark.applicable_services(ServiceNames.PLAYHOP)  # раскатана только на playhop
@allure.description('Проверка GPP плашки')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
def test_usa_only_check_gpp_popup(driver, config, platform):
    lang = driver.service_config.default_int_lang
    with allure.step('Переходим на страницу игры'):
        url_to_go = config.start_url(url=config.GAME_WITHOUT_FS, lang=lang, params=SKIP_SPLASH_SCREEN_WAIT | SKIP_GUARD)
        driver.get(url_to_go)
        game_page = GamePage(driver)
        game_page.wait_for_game_to_load(timeout=20)
    game_page.click_gpp_button()
    with allure.step('Проверка, что открылся диалог GPP'):
        game_page.get_visible_element(PopupAdvLocators.GPP_POPUP_DIALOG)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка гарда с рейтингом')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform, orientation', [('desktop', ''), ('mobile', 'landscape'), ('mobile', 'portrait')])
def test_elements_game_guard_rating(driver, config, platform, orientation):
    with allure.step('Открываем страницу игры'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang, url=config.GAME_URL_1212))
        game_page = GamePage(driver)
    with allure.step('Инициализируем гард'):
        game_page.guard_dialogue = GamePlayPopup(driver)
    game_page.guard_dialogue.check_guard_elements()
    game_page.guard_dialogue.check_new_rating()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Отображение хедера в игре')
@allure.severity(severity_level='CRITICAL')
def test_game_page_header(driver, config, platform):
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(driver.service_config.default_int_lang, url=config.GAME_URL_1212))
        game_page = GamePage(driver)
        soft = SoftAsserts()
        game_page.soft_check_common_elements_on_game_page(soft_assert=soft)
        soft.assert_all()
    with allure.step('Проверка, что в хедере есть логотип сервиса'):
        game_page.get_visible_element(game_page.service_button_locator)
    if not driver.is_mobile:
        if not is_middle_layer(driver):
            with allure.step('Проверка, что в хедере есть название игры'):
                assert game_page.get_header_game_title_text() != '', 'В хедере нет имени игры'
                # если название слишком длинное, то оно будет обрезаться многоточием
        game_page.check_header_balance()


@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@allure.description('Проверка меню в игре')
@allure.severity(severity_level='CRITICAL')
def test_eu_only_menu_game_description_rating(driver, config):
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(driver.service_config.default_int_lang, url=config.GAME_WITH_HIGH_INTERNATIONAL_RATING_URL)
        )
        game_page = GamePage(driver)
        game_page.guard_dialogue = GamePlayPopup(driver)
    guard_developer_name = game_page.guard_dialogue.get_publisher_name()
    game_page.close_guard_dialogue()
    game_page.click_menu_button()
    game_page.menu = GameMenuPopup(driver)
    with allure.step('Проверка названия игры'):
        assert game_page.menu.get_title_text() == game_page.get_header_game_title_text(), (
            f'название игры из меню {game_page.menu.get_title_text()} не совпало с названием '
            f'из заголовка {game_page.get_header_game_title_text()}'
        )
    with allure.step('Проверка рейтинга игры в меню'):
        game_page.get_visible_element(game_page.menu.menu_new_game_high_score_locator)
    with allure.step('Проверка имени разработчика и количества игроков'):
        assert game_page.menu.get_menu_game_data().text.split()[0] == guard_developer_name, (
            f'имя разработчика из меню {game_page.menu.get_menu_game_data().text} не совпало с именем'
            f' из гарда {guard_developer_name}'
        )


@pytest.mark.applicable_services(*NON_GEO_RESTRICTED_SERVICES)
@allure.description(test_eu_only_displaying_age_badge_profile_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', [*INT_LANGS, 'ar'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_eu_only_displaying_age_badge_profile(driver, config, lang, platform):
    driver.get(config.start_url(lang=lang))  # TODO: убрать после задачи GAMES-30035
    with allure.step('Открытие игры "18+"'):
        driver.get(
            config.start_url(lang=lang, url=config.PLAY_18_PLUS_GAME, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT)
        )
        game_page = GamePage(driver)
        game_page.wait_for_game_to_load(timeout=10)
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang=lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    with allure.step('Проверка бейджа 18+ на карточке игры'):
        badge = profile_page.get_visible_element(CataloguePageLocators.GAME_CARD_AGE_BADGE)
        assert badge.text == '18+', f'Возрастной рейтинг бейджа {badge.text}, а не 18+'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', INT_LANGS)
@allure.description(test_404_by_restrictions_page_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_404_by_restrictions_page(driver, config, lang, platform, opened_restricted_game):
    error_page = opened_restricted_game
    error_page.check_restricted_404_page_components(lang)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', INT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_eu_only_404_page_similar_games_mapping)
@allure.severity(severity_level='NORMAL')
def test_eu_only_404_page_similar_games(driver, config, lang, platform, opened_restricted_game):
    opened_restricted_game.check_top_games_block(lang=lang)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('При переходе на игру из категории "Казино" отдается 404 ошибка')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_casino_game_page_404(driver, config, platform):
    lang = driver.service_config.default_int_lang
    with allure.step('Открываем страницу с информацией о Казино игре в каталоге'):
        driver.get(config.start_url(lang=lang, url=config.PLAY_URL_CASINO))
    with allure.step('Инициализация страницы об ошибке'):
        error_page = ErrorPage(driver)
    error_page.check_restricted_404_page_components(lang=lang)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_404_by_deleted_game_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_404_by_deleted_game(driver, config, platform):
    lang = driver.service_config.default_int_lang
    driver.get(config.start_url(lang=lang, game_id=DELETED_APP_ID_404))
    error_page = ErrorPage(driver)
    error_page.check_restricted_404_page_components(lang)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Ограниченная по локализации игра скрыта в каталоге')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
def test_restricted_game_cannot_be_found(driver, config, platform):
    game_to_search = 'Unpark Me'
    with allure.step('Открытие главной страницы'):
        driver.get(config.start_url(lang=driver.service_config.default_int_lang))
        catalogue_page = CataloguePage(driver)
    catalogue_page.search_games(game_to_search)
    with allure.step(f'Ожидаем, что игры "{game_to_search}" нет в результатах поиска'):
        catalogue_page.scroll_to_bottom()
        games_title_elements = driver.find_elements(*CataloguePageLocators.GAME_CARD_TITLE)
        games_title = [games_title.text for games_title in games_title_elements]
        assert game_to_search not in games_title, f'Игра {game_to_search} найдена в каталоге через поиск'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Ограниченная по локализации игра скрыта в каталоге, но доступна по прямой ссылке')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_restricted_game_can_be_opened_by_url(driver, config, platform):
    with allure.step('Открываем ограниченную по локализации игру по прямой ссылке'):
        driver.get(
            config.start_url(
                lang=driver.service_config.default_int_lang,
                game_id=HIDDEN_DUE_TO_LOCALIZATION_APP_ID,
            )
        )
        GamePage(driver)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', INT_LANGS)
@allure.description(test_check_app_page_elements_mapping)
@allure.severity(severity_level='CRITICAL')
def test_check_app_page_elements(driver, config, lang, opened_1212_game_with_guard):
    with allure.step('Проверка наличия кнопки "Подробнее об игре" с переходом в app_page'):
        opened_1212_game_with_guard.open_info_page()
        app_page = AppPage(driver)
        soft = SoftAsserts()
        app_page.soft_check_elements_on_app_page(soft_assert=soft)
        soft.assert_all()
    app_page.close_app_modal()
    opened_1212_game_with_guard.close_guard_dialogue()
