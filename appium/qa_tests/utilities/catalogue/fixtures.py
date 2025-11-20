import allure
import pytest

from utilities.experimental_features.partner_events_utils import disable_partner_tooltip
from locators.profile_page_locators import GamesProfilePageLocators
from locators.partners_events_locators import PartnerFeedBlockLocators
from utilities.common.utils import insert_data_into_locator
from pages.profile_pages import ProfilePage
from pages.catalogue.catalogue_pages import CataloguePage
from pages.catalogue.partners_events_page import PartnerEventsFeedBlockPage
from utilities.game.utils import play_some_games
from utilities.catalogue.prepare_catalogue import hide_shortcut_popup
from utilities.login.login_user import login_user
from data.accounts.playhop_account_data import XSOLLA_DELETE_GAMES


@pytest.fixture
def auth_profile_with_prepared_games(driver, config, lang, games_to_delete, temporary_account):
    """
    Фикстура логинится пользователем, играет в несколько игр и возвращается на страницу Профиля.
    Для Яндекса используется временный (одноразовый) аккаунт.
    """
    with allure.step('Открываем страницу профиля игрока и логинимся'):
        driver.get(config.start_url(lang=lang, url=config.PROFILE_URL))
        hide_shortcut_popup(driver)
        login_user(
            driver,
            lang=lang,
            yandex_account=temporary_account,
            xsolla_account=XSOLLA_DELETE_GAMES,
        )
        profile_page = ProfilePage(driver)
    disable_partner_tooltip(driver, lang=lang)
    games_to_add = []
    with allure.step('Проверка, отображаются ли какие-нибудь игры на странице профиля'):
        for game in games_to_delete:
            game_locator = insert_data_into_locator(GamesProfilePageLocators.NEEDED_GAME_CARD, game)
            if not profile_page.is_element_visible(game_locator):
                games_to_add.append(game)
    if games_to_add:
        with allure.step(f'Играем в игры: {games_to_add}'):
            play_some_games(driver, config, lang, games_to_add)
    with allure.step('Возвращаемся на страницу профиля'):
        driver.get(config.start_url(lang=lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    with allure.step(f'Проверяем, что игры [{games_to_add}] отображаются в блоке "Мои игры"'):
        for game in games_to_delete:
            assert profile_page.is_game_present_on_your_game_block(game_id=game), (
                f'Игра ({game}) не появилась в блоке "Мои игры"! '
                f'Проверьте руками, могло перетереться при одновременных запусках.'
            )
    return profile_page


@pytest.fixture
def opened_partner_events_block_in_feed(driver, config, request):
    """
    Фикстура открытия каталога и скрола к блоку партнера, возвращает пейджу блока партнера
    """
    is_login = request.getfixturevalue('is_login') if 'is_login' in request.fixturenames else False

    with allure.step('Открываем страницу каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    if is_login:
        login_user(driver)
    with allure.step('Скролл к блоку партнера'):
        catalogue_page.scroll_feed_for_specific_block(locator=PartnerFeedBlockLocators.BLOCK)
        partner_events_feed_block_page = PartnerEventsFeedBlockPage(driver)
    return partner_events_feed_block_page
