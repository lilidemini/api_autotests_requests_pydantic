import json
import time

import allure
import pytest

from utilities.experimental_features.partner_events_utils import disable_partner_tooltip
from data.accounts.games_account_data import (
    YNDX_SEXY_OFFER,
    YNDX_PURCHASES_USD_1,
    YNDX_PURCHASES_5_WITH_BALANCE,
    YNDX_PURCHASES_USD_5_WITH_BALANCE,
    YNDX_NO_YANS,
    YNDX_PURCHASES_1,
)
from data.accounts.playhop_account_data import (
    XSOLLA_PURCHASES_USD_5_WITH_BALANCE,
    XSOLLA_PURCHASES_5_WITH_BALANCE,
    XSOLLA_PURCHASES_USD_1,
    XSOLLA_SEXY_OFFER,
    XSOLLA_NULL_BALANCE,
    XSOLLA_PURCHASES_1,
)
from data.categories_tags import GAME_CATEGORIES_SCREENSHOT_CHECK_URLS
from data.flags import SKIP_GUARD
from data.games import GAME_HEDGIES_APP_ID, GAME_COFFEE_ID
from data.inapp_data import (
    PURCHASE_ID_IN_1212,
    PURCHASE_DIAMOND_IN_COFFEE,
    PURCHASE_DIAMOND_1000_IN_COFFEE,
    PURCHASE_35_GOLD_IN_HEDGIES,
)
from data.langs_domains import (
    MAIN_LANGS,
    DEFAULT_LANGS_WITH_RTL,
    DEFAULT_LANGS,
    INT_LANGS,
    LANG_EN,
    LANG_RU,
    KUBR_LANG,
)
from data.locations import NORTH_AMERICA_FAKEGEO
from data.services_config_data import (
    DEFAULT_SERVICE_LIST,
    ServiceNames,
    INT_SERVICES,
    DISTRIB_SERVICES,
    MAIN_SERVICES,
)
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from data.seo_data import OG_IMAGE_BORDERS_DATA
from data.user_agents.bots import BOTS_USER_AGENT, GOOGLEBOT_USER_AGENT_MOBILE
from data.user_agents.transsion_ua import TRANSSION_USER_AGENT_MOBILE
from locators.app_page_locators import AppPageLocators
from locators.catalogue_page_locators import CataloguePageLocators, CategoryHubPageLocators
from locators.developer_page_locators import DeveloperPageLocators
from locators.external_elements_locators import ExternalElementsLocators, FailedInappWindowLocators
from locators.footer_locators import FooterLocators
from locators.game_page_locators import GamePageLocators, GamePagePurchaseModalLocators
from locators.main_page_locators import MainPageLocators
from locators.purchase_dialogue_locators import InAppPurchasedDialogueLocators
from locators.purchase_dialogue_locators import PurchaseDialogueLocators
from locators.sticky_banner_locators import StickyBannerLocators
from mapping.screenshot_mapping import (
    test_check_catalogue_header_via_bot_agent_mapping,
    test_header_logo_screenshot_mapping,
    test_mobile_game_header_screenshot_mapping,
    test_disable_pop_up_ads_localization_mapping,
    test_header_logo_distrib_screenshot_mapping,
    test_mobile_transsion_game_header_screenshot_mapping,
    test_mobile_game_shortcut_popup_view_mapping,
    test_screenshot_success_inapp_purchase_mapping,
    test_game_guard_screenshot_mapping,
    test_game_guard_screenshot_authorized_mapping,
    test_promo_stcky_view_screenshot_mapping,
    test_header_mobile_screenshot_mapping,
    test_screenshot_buy_item_modal_mapping,
    test_screenshot_sexy_offer_mapping,
    test_screenshot_disable_ads_purchase_modal_mapping,
)
from pages.base_pages import BasePage
from pages.catalogue.catalogue_pages import CataloguePage
from pages.currency.balance_modal_element_game_page import BalanceModalElementGamePage
from pages.currency.disabling_ads_tariffs_dialog_pages import DisablingAdsTariffsDialog
from pages.developer_pages import DeveloperPage
from pages.external_elements_locators_pages import ShortcutPopupElement
from pages.game_coffee_page import GameCoffeePage
from pages.game_pages import GamePage, GamePlayPopup, GameMenuPopup, CommonGamePage, GamesDisablingAdsDialog
from pages.profile_pages import ProfilePage
from utilities.catalogue.utils import get_expected_url_by_places, get_param_from_url, check_timestamp_param_in_url
from utilities.common.compare_screenshots import check_screenshots
from utilities.common.local_storage import LocalStorage
from utilities.common.skip_testing_entity import skip_test_by_env, skip_test_for_desktop_int_services
from utilities.common.string_methods import replace_expected_url_path_by_service_config
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import set_user_agent, hide_yndx_bug_icon
from utilities.game.sdk_methods import open_window_in_app_purchase
from utilities.game.utils import skip_merge_dialogue
from utilities.login.login_user import login_user


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_mobile_game_shortcut_popup_view_mapping)
@allure.severity(severity_level='NORMAL')
def test_mobile_game_shortcut_popup_view(driver, config, lang):
    shortcut_popup_key = 'yandexGames_catalog_shortcut_prompt_popup_data'
    url = config.start_url(
        game_id=GAME_HEDGIES_APP_ID,
        lang=lang,
        params={'flags': '{"shortcut_wait_on_game_load_timeout":2}', **SKIP_GUARD},
    )
    with allure.step('Открытие страницы игры'):
        driver.get(url)
        GamePage(driver)
    with allure.step('Проверка что поп-ап выноса ярлыка отображается'):
        popup = ShortcutPopupElement(driver)
        popup.click_later_button()
        local_storage = LocalStorage(driver)
    with allure.step(f'Удаляем из локал стораджа ключ - {shortcut_popup_key} и обновляем страницу'):
        local_storage.remove(shortcut_popup_key)
        driver.get(url)
        game_page = GamePage(driver)
    hide_yndx_bug_icon(game_page)
    with allure.step('Проверка что поп-ап выноса ярлыка на игру отображается'):
        popup = ShortcutPopupElement(driver)
    popup = popup.get_popup_element()
    check_screenshots(popup, f'game_shortcut_popup/mobile/{lang}.png', borders=(7, 10, 395, 145), adaptive_snapshots=15)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', [*MAIN_LANGS, 'ar', 'de'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_header_logo_screenshot_mapping)
def test_header_logo_screenshot(driver, lang, config, platform):
    """Catalogue page header logo screenshot test"""
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    catalogue_page.wait_balance_loaded()
    with allure.step('Проверка скриншотов лого в хедере'):
        header_logo = catalogue_page.get_visible_element(MainPageLocators.HEADER_LOGO)
        check_screenshots(header_logo, f'header_logo/{platform}/{lang}.png', adaptive_snapshots=20)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', [*MAIN_LANGS, 'de'])
def test_header_center_screenshot(driver, lang, config):
    """Catalogue page header center screenshot test"""
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    catalogue_page.wait_balance_loaded()
    with allure.step('Проверка блока с кнопкой "Профиль" и строки поиска'):
        header_center = catalogue_page.get_visible_element(MainPageLocators.HEADER_CENTER)
    with allure.step('Проверка скриншотов блока с валютой, плюсом, кнопкой логина в каталоге'):
        check_screenshots(header_center, f'header_center/{lang}.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', [*MAIN_LANGS, 'de'])
def test_header_actions_screenshot(driver, lang, config):
    """Catalogue page header actions (right side controls) screenshot test"""
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    catalogue_page.wait_balance_loaded()
    with allure.step('Проверка блока с валютой, плюсом, кнопкой логина'):
        header_actions = catalogue_page.get_visible_element(MainPageLocators.HEADER_ACTIONS)
    with allure.step('Проверка скриншотов блока с валютой, плюсом, кнопкой логина в каталоге'):
        check_screenshots(header_actions, f'header_actions/{lang}.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # на других доменах нет блока "Разработчикам Игр"
@allure.severity(severity_level='NORMAL')
@allure.description('Скриншот для блока в футере "Разработчикам Игр"')
def test_footer_screenshot(driver, config):
    with allure.step('Открытие страницы каталога "Популярные" со скрытым попапом о выносе ярлыка'):
        driver.get(config.start_url(url=config.EDITORS_CHOICE_URL))
        catalogue_page = CataloguePage(driver)
    with allure.step('Скролл до конца страницы'):
        catalogue_page.scroll_to_bottom()
    with allure.step('Скриншот блока футера "Разработчикам Игр"'):
        footer_blocks = catalogue_page.get_visible_element(FooterLocators.FOOTER_BLOCKS)
        check_screenshots(footer_blocks, 'footer_block_developers.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', [*MAIN_LANGS, 'de'])
@allure.description(test_game_guard_screenshot_mapping)
def test_game_guard_screenshot(driver, lang, config, platform):
    skip_test_for_desktop_int_services(driver, lang)

    game_icon_locator = (
        GamePageLocators.GUARD_GAME_ICON_MOBILE if driver.is_mobile else GamePageLocators.GUARD_GAME_ICON
    )
    params = {'params': {'lang': lang}} if lang in KUBR_LANG else {'lang': lang}
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(game_id=178485, **params))
        game_page = GamePage(driver)
        game_page.check_app_context(GamePageLocators.AUTHORIZATION_BUTTON)
    driver.set_window_size(*driver.service_config.screen_resolution)
    with allure.step('Получаем стартовый гард'):
        play_dialogue = GamePlayPopup(driver)
    if not driver.is_mobile:
        play_dialogue.hover_element(play_dialogue.get_play_button_element())
    hide_yndx_bug_icon(play_dialogue)
    with allure.step('Проверка скриншотов стартового гарда с ховером (для десктопа) на кнопке Играть'):
        check_screenshots(
            play_dialogue.get_popup_element(), f'play_dialogue/{platform}/{lang}.png', adaptive_snapshots=5
        )
    guard_game_icon = play_dialogue.get_visible_element(game_icon_locator)
    with allure.step('Проверка скриншотов иконки игры'):
        check_screenshots(guard_game_icon, f'play_dialogue_game_icon/{platform}/{lang}.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', [*MAIN_LANGS, 'de'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.description(test_game_guard_screenshot_authorized_mapping)
def test_game_guard_screenshot_authorized(driver, lang, config, platform):
    skip_test_for_desktop_int_services(driver, lang)

    game_icon_locator = (
        GamePageLocators.GUARD_GAME_ICON_MOBILE if driver.is_mobile else GamePageLocators.GUARD_GAME_ICON
    )
    params = {'params': {'lang': lang}} if lang in KUBR_LANG else {'lang': lang}

    driver.get(config.start_url(**params))
    login_user(driver, lang=lang)
    driver.get(config.start_url(game_id=178485, **params))
    GamePage(driver)
    if driver.find_elements(*GamePageLocators.AUTHORIZATION_DESCRIPTION):
        driver.refresh()
        GamePage(driver)
    with allure.step('Проверка скриншотов стартового гарда в залогине'):
        play_dialogue = GamePlayPopup(driver)
        hide_yndx_bug_icon(play_dialogue)
        check_screenshots(
            play_dialogue.get_popup_element(), f'play_dialogue_authorized/{platform}/{lang}.png', adaptive_snapshots=15
        )
    guard_game_icon = play_dialogue.get_visible_element(game_icon_locator)
    with allure.step('Проверка скриншотов иконки игры'):
        check_screenshots(guard_game_icon, f'play_dialogue_game_icon/{platform}/{lang}.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
def test_profile_page_info_without_login_screenshot(driver, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(url=config.PROFILE_URL))
        profile_page_without_login = ProfilePage(driver)
    user_info_without_login = profile_page_without_login.get_user_login_block()
    with allure.step('Проверка скриншотов иконки авторизованного пользователя'):
        check_screenshots(user_info_without_login, 'profile_page_without_login_info.png', adaptive_snapshots=3)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
def test_profile_page_icon_without_login_screenshot(driver, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(url=config.PROFILE_URL))
        profile_page_without_login = ProfilePage(driver)
    user_icon_without_login = profile_page_without_login.get_user_icon_without_login_element()
    with allure.step('Проверка скриншотов иконки неавторизованного пользователя'):
        check_screenshots(user_icon_without_login, 'profile_page_without_login_icon.png', adaptive_snapshots=3)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
def test_profile_page_icon(driver, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        CataloguePage(driver)
    login_user(driver)
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(url=config.PROFILE_URL))
        profile_page_login = ProfilePage(driver)
    profile_page_icon_login = profile_page_login.get_user_picture_element()
    with allure.step('Проверка скриншотов иконки профиля'):
        check_screenshots(profile_page_icon_login, 'profile_page_icon.png', adaptive_snapshots=3)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
def test_profile_page_info_container(driver, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        CataloguePage(driver)
    login_user(driver)
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(url=config.PROFILE_URL))
        profile_page_login = ProfilePage(driver)
    profile_page_info_container_login = profile_page_login.get_user_info_block_element()
    with allure.step('Проверка скриншотов блока с информацией о пользователе в профиле'):
        check_screenshots(
            profile_page_info_container_login, 'profile_page_info_container_login.png', adaptive_snapshots=3
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
def test_profile_page_info(driver, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    login_user(driver)
    catalogue_page.get_visible_element(MainPageLocators.USER_PASSPORT_CONTROL, timeout=5)
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(url=config.PROFILE_URL))
        profile_page_login = ProfilePage(driver)
    profile_page_info_login = profile_page_login.get_user_info_block_element()
    with allure.step('Проверка скриншотов информации о пользователе в профиле'):
        check_screenshots(profile_page_info_login, 'profile_page_info_login.png', adaptive_snapshots=1)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', [*MAIN_LANGS, 'de'])
def test_footer_links(driver, lang, config):
    expected_url = config.MAIN_URL if driver.games_service in DISTRIB_SERVICES else config.EDITORS_CHOICE_URL
    with allure.step(f'Открытие страницы {expected_url}'):
        driver.get(config.start_url(lang, url=expected_url))
        catalogue_page = CataloguePage(driver)
    with allure.step('Скролл вниз'):
        catalogue_page.scroll_to_bottom()
    with allure.step('Проверка скриншотов ссылок футера'):
        footer_obj = catalogue_page.get_visible_element(FooterLocators.FOOTER_LINKS)
        check_screenshots(footer_obj, f'footer_links/{lang}.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', [*MAIN_LANGS, 'de'])
def test_developer_card_no_logo(driver, lang, config):
    with allure.step('Открытие страницы разработчика'):
        driver.get(config.start_url(lang=lang, url=config.DEVELOPER_URL_WITHOUT_LOGO))
        developer_page = DeveloperPage(driver)
        disable_partner_tooltip(driver, lang=lang)
    with allure.step('Проверка скриншотов без логотипа'):
        developer_card = developer_page.get_visible_element(DeveloperPageLocators.DEVELOPER_CARD)
        check_screenshots(developer_card, f'developer_card/no_logo_{lang}.png', adaptive_snapshots=7)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', [*MAIN_LANGS, 'de'])
def test_developer_card_with_logo(driver, lang, config):
    developer_name = 'Dragosha'
    with allure.step(f'Открытие страницы поиска с разработчиком {developer_name}'):
        driver.get(
            ServiceURLBuilder(config)
            .add_path_segment('developer')
            .set_lang_query_params(lang=lang)
            .add_query_params(params={'name': developer_name})
            .build()
        )
        developer_page = DeveloperPage(driver)
        disable_partner_tooltip(driver, lang=lang)
    with allure.step('Проверка скриншотов логотипа с иконками игр внутри'):
        developer_card = developer_page.get_visible_element(DeveloperPageLocators.DEVELOPER_CARD)
        check_screenshots(developer_card, f'developer_card/Dragosha_{lang}.png', adaptive_snapshots=10)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.slow
def test_categories_headers_screenshot(driver, lang, config):
    for category in GAME_CATEGORIES_SCREENSHOT_CHECK_URLS:
        category = replace_expected_url_path_by_service_config(driver, category)
        category_name = category.split('/')[-1]  # eng category name from url

        with allure.step(f'Проверка категории "{category_name}"'):
            with allure.step(f'Открытие страницы каталога {category}'):
                driver.get(
                    ServiceURLBuilder(config).set_category_path(category_name).set_lang_query_params(lang).build()
                )
                catalogue_page = CataloguePage(driver)
            with allure.step(f'Проверка скриншотов заголовка категории "{category_name}" в каталоге'):
                category_header = catalogue_page.get_visible_element(CataloguePageLocators.FEED_SECTION_NAME)
                check_screenshots(
                    category_header,
                    f'category_header/{category_name}_{lang}.png',
                    adaptive_snapshots=1,
                )


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # выключили лидерборды для международных сервисов
@allure.description('Проверка отображения блока "Вызов друзьям" в игре')
def test_friend_challenge_leaderboard_screenshot(driver, config):
    with allure.step('Отркытие страницы игры'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
    game_page.click_menu_button()
    game_page.menu = GameMenuPopup(driver)
    game_page.menu.click_leaderboard()
    with allure.step('Проверка отображения блока "Вызов друзьям"'):
        leaderboard = game_page.get_visible_element(AppPageLocators.LEADERBOARD_TYPE_FRIENDS)
        game_page.scroll_to_web_element(leaderboard)
    with allure.step('Проверка скриншотов блока "Вызов друзьям"'):
        check_screenshots(leaderboard, 'origin_group_leaderboard.png', adaptive_snapshots=5, borders=(0, 0, 350, 275))


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', [*MAIN_LANGS, 'de'])
@allure.description(test_header_mobile_screenshot_mapping)
def test_header_mobile_screenshot(driver, lang, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang, url=config.MAIN_URL))
        catalogue_page = CataloguePage(driver)
    header_element = catalogue_page.get_header_element()
    with allure.step('Проверка скриншотов всего заголовка в каталоге'):
        check_screenshots(header_element, f'catalogue_header_mobile/{lang}.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # собираем фидбек только в Играх
@allure.description('Скриншот окна фидбека "Оцените {название игры}" в каталоге')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
def test_screenshot_feedback(driver, config, lang, platform):
    rtl = True if lang == 'ar' else False
    with allure.step('Открываем каталог с флагом для ускоренного показа рейтинга и логинимся'):
        # для RTL проверяем ссылку с языковой директорией
        expected_url = (
            ServiceURLBuilder(config)
            .set_lang_query_params(lang=lang)
            .add_query_params({'min_rating_display_interval': '0'})
            .set_lang_directory('ar' if rtl else None)
            .build()
        )
        driver.get(expected_url)
        login_user(driver, lang=lang)
        driver.get(expected_url)
        catalogue_page = CataloguePage(driver)
    catalogue_page.get_game_feedback_modal_with_retries(expected_catalogue_url=expected_url)
    with allure.step('Ждем отображения блока фидбека'):
        feedback_modal = catalogue_page.get_visible_element(CataloguePageLocators.FEEDBACK_MODAL_CONTENT)
    catalogue_page.prepare_feedback_modal_for_screenshot()
    with allure.step('Проверяем общую часть блока фидбека (без аватара и названия игры)'):
        check_screenshots(
            feedback_modal,
            f'feedback_popup_page/{platform}/{lang}.png',
            adaptive_snapshots=3,
        )


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_screenshot_buy_item_modal_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('enough_balance', [True, False], ids=['enough_balance', 'not_enough_balance'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'yandex_account, xsolla_account, trust_or_xsolla',
    [
        (
            YNDX_PURCHASES_USD_5_WITH_BALANCE,
            XSOLLA_PURCHASES_USD_5_WITH_BALANCE,
            'xsolla',
        ),
        (
            YNDX_PURCHASES_5_WITH_BALANCE,
            XSOLLA_PURCHASES_5_WITH_BALANCE,
            'trust',
        ),
    ],
    ids=['xsolla', 'trust'],
)
def test_screenshot_buy_item_modal(
    driver, lang, config, yandex_account, xsolla_account, trust_or_xsolla, enough_balance, platform
):
    if enough_balance:
        path = f'buy_item_dialogue/enough_balance/{platform}/{trust_or_xsolla}/{lang}.png'
        product_id = PURCHASE_DIAMOND_IN_COFFEE
    else:
        path = f'buy_item_dialogue/not_enough_balance/{platform}/{trust_or_xsolla}/{lang}.png'
        product_id = PURCHASE_DIAMOND_1000_IN_COFFEE

    skip_test_by_env(config, ['prestable', 'games-test'], reason='Only for prod and crowd')
    driver.set_window_size(1600, 1100)

    with allure.step('Открытие каталога и логин'):
        driver.get(config.start_url(lang))
        login_user(
            driver,
            lang,
            yandex_account=yandex_account,
            xsolla_account=xsolla_account,
        )
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(game_id=GAME_COFFEE_ID, lang=lang, draft=True, params={'flags': '{"skip_guard":true}'})
        )
    game_page = GameCoffeePage(driver)
    hide_yndx_bug_icon(game_page)
    open_window_in_app_purchase(game_page, purchase_item=product_id)
    buy_dialogue_content = game_page.get_visible_element(InAppPurchasedDialogueLocators.INAPP_DIALOGUE)
    with allure.step('Проверка скриншотов диалога покупок'):
        check_screenshots(buy_dialogue_content, path, adaptive_snapshots=5)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_screenshot_success_inapp_purchase_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize(
    'yandex_account, xsolla_account, trust_or_xsolla',
    [
        (
            YNDX_PURCHASES_USD_1,
            XSOLLA_PURCHASES_USD_1,
            'xsolla',
        ),
        (
            YNDX_PURCHASES_1,
            XSOLLA_PURCHASES_1,
            'trust',
        ),
    ],
    ids=['xsolla', 'trust'],
)
def test_screenshot_success_inapp_purchase(driver, lang, config, yandex_account, xsolla_account, trust_or_xsolla):
    skip_test_by_env(config, ['prestable', 'games-test'], reason='Only for prod and crowd')

    driver.get(config.start_url(lang))
    login_user(
        driver,
        lang,
        yandex_account=yandex_account,
        xsolla_account=xsolla_account,
    )
    with allure.step('Открытие страницы игры 1212'):
        driver.get(config.start_url(lang, url=config.GAME_URL_1212, params=SKIP_GUARD))
    game_page = GamePage(driver)
    skip_merge_dialogue(driver)
    buy_dialogue = open_window_in_app_purchase(game_page, purchase_item=PURCHASE_ID_IN_1212)
    buy_dialogue.click_buy()
    with allure.step('Проверка скриншотов диалога успешной покупки'):
        success_dialogue = game_page.get_visible_element(InAppPurchasedDialogueLocators.INAPP_DIALOGUE)
        check_screenshots(
            success_dialogue, f'success_inapp_purchase_dialogue/{trust_or_xsolla}/{lang}.png', adaptive_snapshots=10
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_balance_refill_header_screenshot(driver, lang, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang, url=config.MAIN_URL))
        catalogue_page = CataloguePage(driver)
    disable_partner_tooltip(driver, lang=lang)
    currency_popup = catalogue_page.open_balance_popup()
    refill_popup = currency_popup.open_modal_balance(is_login=False)
    with allure.step('Клик на первый пак валюты'):
        refill_popup.get_packs()
        refill_popup.packs[0].click()
        refill_popup.element_invisible(ExternalElementsLocators.BALANCE_REFILL_ONBOARDING_TOOLTIP)
        balance_refill_header = refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_REFILL)
    with allure.step('Проверка скриншотов заголовка окна balance_refill в каталоге'):
        check_screenshots(balance_refill_header, f'catalogue_balance_refill_header/{lang}.png', adaptive_snapshots=15)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', INT_LANGS)
def test_mobile_balance_refill_header_screenshot(driver, lang, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang, url=config.MAIN_URL))
        catalogue_page = CataloguePage(driver)
    popup = catalogue_page.open_balance_popup()
    refill_popup = popup.open_modal_balance(is_login=False)
    with allure.step('Проверка окна покупок'):
        balance_refill_header = refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_MOBILE_HEADER)
    with allure.step('Клик на первый пак валюты'):
        refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_ONBOARDING_TOOLTIP)
        refill_popup.get_packs()
        refill_popup.packs[1].click()
        refill_popup.element_invisible(ExternalElementsLocators.BALANCE_REFILL_ONBOARDING_TOOLTIP)
    with allure.step('Проверка скриншотов заголовка окна balance_refill в каталоге'):
        check_screenshots(
            balance_refill_header,
            f'catalogue_mobile_balance_refill_header/{lang}.png',
            adaptive_snapshots=15,
            borders=(5, 5, 355, 155),
            allowed_diff=19,
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_play_purchase_dialog_header_screenshot(driver, lang, config):
    borders = (8, 11, 1094, 117) if lang == LANG_RU else (8, 11, 1184, 117)

    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, url=config.GAME_URL_1212, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
        disable_partner_tooltip(driver, lang=lang)
    with allure.step('Клик на кнопку "Пополнить баланс"'):
        control = game_page.get_visible_element(ExternalElementsLocators.PORTAL_CURRENCY)
        control.click()
    with allure.step('Проверка окна покупок'):
        refill_popup = BalanceModalElementGamePage(driver)
        balance_refill_header = refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_PLAY_PURCHASE_HEADER)
    with allure.step('Клик на первый пак валюты'):
        refill_popup.get_packs()
        refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_ONBOARDING_TOOLTIP)
        refill_popup.packs[0].click()
        refill_popup.element_invisible(ExternalElementsLocators.BALANCE_REFILL_ONBOARDING_TOOLTIP)
    with allure.step('Проверка скриншотов заголовка окна play_purchase_dialog в каталоге'):
        check_screenshots(
            balance_refill_header,
            f'game_play_purchase_dialog_header/{lang}.png',
            adaptive_snapshots=15,
            borders=borders,
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', INT_LANGS)
def test_mobile_play_purchase_dialog_header_screenshot(driver, lang, config, opened_game_skip_guard):
    opened_game_skip_guard.open_refill_window()
    with allure.step('Проверка окна покупок'):
        refill_popup = BalanceModalElementGamePage(driver)
        balance_refill_header = refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_PLAY_PURCHASE_HEADER)
    with allure.step('Клик на первый пак валюты'):
        refill_popup.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_ONBOARDING_TOOLTIP)
        refill_popup.get_packs()
        refill_popup.packs[1].click()
        refill_popup.element_invisible(ExternalElementsLocators.BALANCE_REFILL_ONBOARDING_TOOLTIP)
    with allure.step('Проверка скриншотов заголовка окна play_purchase_dialog в каталоге'):
        borders = (5, 5, 354, 166) if config.INT_SERVICE else (5, 5, 354, 108)
        check_screenshots(
            balance_refill_header,
            f'game_mobile_play_purchase_dialog_header/{lang}.png',
            adaptive_snapshots=15,
            borders=borders,
        )


@pytest.mark.applicable_services(*INT_SERVICES)
@allure.description('Мобильный футер с блоком выноса ярлыка')
def test_playhop_mobile_footer_screenshot(driver, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(url=config.EDITORS_CHOICE_URL))
        catalogue_page = CataloguePage(driver)
        hide_yndx_bug_icon(catalogue_page)
    catalogue_page.scroll_to_bottom()
    with allure.step('Проверка скриншотов футером'):
        catalogue_page.wait_for_complete_page_load()
        footer_blocks = catalogue_page.get_visible_element(FooterLocators.FOOTER_SHORTCUT_BLOCK)
        time.sleep(4)  # ждем для прогрузки-расстановки стилей (ожиданий выше иногда не хватает)
        check_screenshots(footer_blocks, 'mobile_footer_one_block.png', adaptive_snapshots=15, allowed_diff=27.5)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@allure.description(test_check_catalogue_header_via_bot_agent_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize(
    'lang, platform, bots',
    [
        ('ru', 'desktop', BOTS_USER_AGENT['YANDEXBOT']),
        ('en', 'desktop', BOTS_USER_AGENT['GOOGLEBOT']),
        ('es', 'desktop', BOTS_USER_AGENT['GOOGLEBOT']),
        ('ru', 'mobile', GOOGLEBOT_USER_AGENT_MOBILE),
        ('en', 'mobile', GOOGLEBOT_USER_AGENT_MOBILE),
        ('de', 'mobile', GOOGLEBOT_USER_AGENT_MOBILE),
    ],
    ids=[
        'ru_yandex_bot',
        'en_google_bot',
        'es_google_bot',
        'ru_mobile_google_bot',
        'en_mobile_google_bot',
        'de_mobile_google_bot',
    ],
)
def test_check_catalogue_header_via_bot_agent(driver, config, lang, platform, bots):
    set_user_agent(config, driver, bots)
    with allure.step('Открываем страницу каталога'):
        driver.get(config.start_url(lang=lang))
        catalogue_page = CataloguePage(driver)
        hide_yndx_bug_icon(catalogue_page)
    with allure.step('Проверяем, что на странице каталога отображается h1 заголовок для роботов'):
        h1_header = catalogue_page.get_visible_element(CategoryHubPageLocators.SEO_HEADER)
        assert h1_header.text, 'Текст заголовка для робота оказался пустым'
    with allure.step('Проверка скриншотов h1 заголовка для роботов'):
        check_screenshots(h1_header, f'h1_header_robot_{lang}_{platform}.png', adaptive_snapshots=3)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.parametrize('lang', ['ru'])
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_header_logo_distrib_screenshot_mapping)
def test_header_logo_distrib_screenshot(driver, lang, platform, config):
    """Catalogue page header logo distribution screenshot test"""
    distribution_partner_url = config.start_url(
        lang,
        params={
            'utm_campaign': 'pincatalog',
            'utm_medium': 'sport-express-ya-games',
            'utm_source': 'game_header_logo',
            'ypr': 'https://sport-express.ru',
        },
    )
    with allure.step('Открытие каталога'):
        driver.get(distribution_partner_url)
        catalogue_page = CataloguePage(driver)
    catalogue_page.wait_balance_loaded()
    with allure.step('Проверка скриншота логотипа на странице каталога с параметрами дистрибуции'):
        header_distrib_logo = catalogue_page.get_visible_element(MainPageLocators.HEADER_DISTRIB_SINGLE_LOGO)
        check_screenshots(header_distrib_logo, f'header_distrib_logo/{lang}/{platform}.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_disable_pop_up_ads_localization_mapping)
@pytest.mark.parametrize('lang', INT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_disable_pop_up_ads_localization(driver, lang, config, platform):
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang=lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    profile_page.expand_ad_disable_block_mobile()
    profile_page.click_disable_adv_button()
    disabling_adv_tariffs = DisablingAdsTariffsDialog(driver)
    disabling_adv_tariffs.select_disabling_ads_tariff(one_day=True)
    with allure.step('Проверка скриншотов шапки "Окна отключения рекламы"'):
        disable_adv_popup_header = profile_page.get_visible_element(PurchaseDialogueLocators.PURCHASE_DIALOGUE_HEADER)
        check_screenshots(disable_adv_popup_header, f'disable_adv_popup_header/{platform}/{lang}.png')


@pytest.mark.applicable_services(*MAIN_SERVICES)
@pytest.mark.parametrize(
    'yandex_account, xsolla_account, path',
    [
        (None, None, 'no_login'),
        (YNDX_PURCHASES_5_WITH_BALANCE, XSOLLA_PURCHASES_5_WITH_BALANCE, 'with_balance'),
        (YNDX_NO_YANS, XSOLLA_NULL_BALANCE, 'no_balance'),
    ],
    ids=['no_login', 'with_balance', 'no_balance'],
)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_screenshot_disable_ads_purchase_modal_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.not_for_headless
@pytest.mark.slow
def test_screenshot_disable_ads_purchase_modal(
    driver, config, lang, platform, yandex_account, xsolla_account, path
):  # TODO: удалить или оптимизировать после GAMES-30559
    skip_test_by_env(config, ['prestable', 'games-test'], reason='Only for prod and crowd')
    driver.set_window_size(1600, 1100)

    if yandex_account and xsolla_account:
        with allure.step('Открытие каталога и логин'):
            driver.get(config.start_url(lang=lang))
            login_user(
                driver,
                lang=lang,
                yandex_account=yandex_account,
                xsolla_account=xsolla_account,
            )

    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(game_id=GAME_COFFEE_ID, lang=lang, draft=True, params=SKIP_SPLASH_SCREEN_WAIT | SKIP_GUARD)
        )
        game_page = GameCoffeePage(driver)
    hide_yndx_bug_icon(game_page)
    game_page.click_menu_button()
    game_menu = GameMenuPopup(driver)
    game_menu.click_disable_ad_button()
    disabling_adv_tariffs = DisablingAdsTariffsDialog(driver)
    disabling_adv_tariffs.select_disabling_ads_tariff(one_day=True)
    with allure.step('Получение модального окна покупки отключения рекламы'):
        disable_ads_dialog = CommonGamePage(driver)
        disable_ads_modal = disable_ads_dialog.get_buy_ads_modal()

        ads_dialog = GamesDisablingAdsDialog(driver)
        if path == 'no_balance' and not driver.is_mobile:
            ads_dialog.hide_payment_methods_block()
            ads_dialog.hide_onboarding_tooltip()
        elif path == 'no_login' or path == 'no_balance':
            ads_dialog.wait_tooltip_appear()
            ads_dialog.hide_onboarding_tooltip()
    with allure.step('Проверка скриншотов модального окна отключения рекламы'):
        check_screenshots(
            disable_ads_modal,
            f'disable_ads_purchase_modal/{path}/{platform}/{lang}.png',
            adaptive_snapshots=5,
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('orientation', ['portrait', 'landscape'])
@allure.severity(severity_level='CRITICAL')
@allure.description(test_mobile_game_header_screenshot_mapping)
def test_mobile_game_header_screenshot(driver, config, lang, orientation):
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(game_id=96250, lang=lang))
        game_page = GamePage(driver)
        hide_yndx_bug_icon(game_page)
    with allure.step('Проверка скриншотов шапки игры'):
        header_element = game_page.get_visible_element(GamePageLocators.HEADER)
        check_screenshots(header_element, f'game_header_mobile/{lang}_{orientation}.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # transsion only in yandex
@allure.severity(severity_level='CRITICAL')
@allure.description(test_mobile_transsion_game_header_screenshot_mapping)
def test_mobile_transsion_game_header_screenshot(driver, config):
    with allure.step('Открытие страницы игры с Transsion UA'):
        driver.get(config.start_url(url=config.GAME_BUBBLE_HIT, lang=LANG_EN, params={'theme_color': 'dark'}))
        set_user_agent(config, driver, TRANSSION_USER_AGENT_MOBILE)
        driver.refresh()
        game_page = GamePage(driver)
    with allure.step('Проверка скриншотов шапки игры'):
        header_element = game_page.get_visible_element(GamePageLocators.HEADER)
        check_screenshots(header_element, 'game_header_mobile/transsion.png', adaptive_snapshots=5)


@allure.description('Проверка og:image в разделах каталога')
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'place',
    ['main_feed', 'category_feed', 'tag_feed', 'developer_page', 'game_page'],
)
def test_hscreenshot_seo_og_image_screenshot(driver, config, lang, place):
    url = get_expected_url_by_places(config, place, lang=lang)
    with allure.step(f'Открытие страницы каталога {url}'):
        driver.get(url)
        current_page = BasePage(driver)
    og_image_url = current_page.get_seo_meta_og_image()
    with allure.step('Открытие og:image и проверка видимости'):
        driver.get(og_image_url)
        page = BasePage(driver)
        og_image_content = page.get_visible_element(MainPageLocators.SEO_META_OG_IMAGE_CONTENT)
    with allure.step('Проверка соответствия значения параметра "v=" началу текущего дня по UTC'):
        v_param = get_param_from_url(og_image_url)
        check_timestamp_param_in_url(v_param)
    with allure.step('Проверка скриншотов og:image'):
        polygon_borders = OG_IMAGE_BORDERS_DATA[driver.games_service][place]
        check_screenshots(
            og_image_content,
            f'og_image/{place}_{lang}.png',
            adaptive_snapshots=5,
            polygon_borders=polygon_borders,
        )


@pytest.mark.applicable_services(*MAIN_SERVICES)  # новые формы на Играх и Playhop
@allure.description('Отсутствие внутриигровой покупки')
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_no_inapp_purchases_screenshot(driver, config, platform, lang):
    with allure.step('Переходим на страницу игры'):
        driver.get(config.start_url(lang=lang, url=config.GAME_URL_1212, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
    hide_yndx_bug_icon(game_page)
    no_inapp_window = open_window_in_app_purchase(game_page)
    no_inapp_window.check_correct_status_code(driver)

    check_screenshots(
        game_page.get_visible_element(FailedInappWindowLocators.FAILED_INAPP_WINDOW),
        f'failed_buy_dialogue/{platform}_{lang}.png',
        adaptive_snapshots=5,
    )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка шапки в среднем слое')
@pytest.mark.not_for_headless
@pytest.mark.slow
def test_middle_layer_header_screenshot(driver, config):
    int_tld = driver.service_config.main_international_tld
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(url=config.GAME_URL_1212, custom_tld=int_tld, params={'fakegeo': NORTH_AMERICA_FAKEGEO})
        )
        game_page = GamePage(driver)
        game_page.element_invisible(GamePagePurchaseModalLocators.PURCHASE_POPUP_BALANCE_SPINNER, timeout=30)
    with allure.step('Проверка скриншотов функциональных кнопок шапки игры'):
        check_screenshots(
            game_page.get_visible_element(GamePageLocators.MIDDLE_LAYER_HEADER_ACTIONS),
            'middle_layer_header/action_buttons.png',
            adaptive_snapshots=5,
            allowed_diff=10,
        )
    with allure.step('Проверка скриншотов шапки игры'):
        check_screenshots(
            game_page.get_visible_element(GamePageLocators.MIDDLE_LAYER_HEADER),
            'middle_layer_header/header.png',
            adaptive_snapshots=5,
        )


@allure.description(test_promo_stcky_view_screenshot_mapping)
@pytest.mark.parametrize(
    'platform, game_id, orientation, location, locator',
    [
        ('desktop', '96967', '', '', StickyBannerLocators.STICKY_BANNER_PROMO_VERTICAL),
        ('mobile', '96751', 'landscape', 'right', StickyBannerLocators.STICKY_BANNER_PROMO_VERTICAL),
        ('mobile', '96912', 'landscape', 'top', StickyBannerLocators.STICKY_BANNER_PROMO_HORIZONTAL_LANDSCAPE),
        ('mobile', '99195', 'landscape', 'down', StickyBannerLocators.STICKY_BANNER_PROMO_HORIZONTAL_LANDSCAPE),
        ('mobile', '96751', 'portrait', 'down', StickyBannerLocators.STICKY_BANNER_PROMO_HORIZONTAL_PORTRAIT),
        ('mobile', '96912', 'portrait', 'top', StickyBannerLocators.STICKY_BANNER_PROMO_HORIZONTAL_PORTRAIT),
        ('mobile', '96751', 'portrait', 'down_low', StickyBannerLocators.STICKY_BANNER_PROMO_HORIZONTAL_PORTRAIT),
    ],
    ids=[
        'desktop',
        'mobile_landscape_right',
        'mobile_landscape_top',
        'mobile_landscape_down',
        'mobile_portrait_down',
        'mobile_portrait_top',
        'mobile_mini_portrait_down_low',
    ],
)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
def test_promo_stcky_view_screenshot(driver, config, platform, game_id, orientation, location, locator, lang):
    flags_params = {'adv_types_disabled': 4, 'splash_screen_time_limit': 1}
    if driver.is_mobile:  # убрать при раскатке на тачи
        flags_params.update({'adv_sticky.promo.enabled': True})
    params = {'contextAdvMock': '{"emptyTimes":100,"renderTimeMs":100}', 'flags': json.dumps(flags_params)}
    # флаги нужны для показа промо и чтобы не мешался фуллскрин
    if platform == 'desktop':
        path = f'promo_sticky_banner/{platform}/{lang}.png'
    else:
        path = f'promo_sticky_banner/{platform}/{orientation}/{location}/{lang}.png'

    with allure.step('Переходим на страницу игры с рекламой FS и sticky'):
        driver.get(config.start_url(game_id=game_id, params=params | SKIP_GUARD, lang=lang))
        game_page = GamePage(driver)
        hide_yndx_bug_icon(game_page)
    with allure.step('Проверяем отображение стики'):
        game_page.wait_for_game_to_load(timeout=10)
        sticky_block = game_page.get_visible_element(locator, 7)
    with allure.step('Проверка скриншотов промо блока'):
        check_screenshots(sticky_block, path, adaptive_snapshots=5)


@pytest.mark.applicable_services(*MAIN_SERVICES)
@allure.description(test_screenshot_sexy_offer_mapping)
@allure.severity(severity_level='NORMAL')
@pytest.mark.not_for_headless
@pytest.mark.slow
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_screenshot_sexy_offer(driver, config, lang, platform):
    driver.set_window_size(1600, 1100)
    driver.get(config.start_url(lang))
    login_user(
        driver,
        lang,
        yandex_account=YNDX_SEXY_OFFER,
        xsolla_account=XSOLLA_SEXY_OFFER,
    )
    with allure.step('Открытие страницы игры'):
        driver.get(config.start_url(lang, game_id=GAME_HEDGIES_APP_ID, params=SKIP_GUARD))
    game_page = GamePage(driver)
    hide_yndx_bug_icon(game_page)
    skip_merge_dialogue(driver)
    open_window_in_app_purchase(game_page, purchase_item=PURCHASE_35_GOLD_IN_HEDGIES)
    with allure.step('Проверка скриншотов диалога покупки с секси-оффером'):
        buy_dialogue_content = game_page.get_visible_element(InAppPurchasedDialogueLocators.INAPP_DIALOGUE)
        check_screenshots(buy_dialogue_content, f'sexy_offer_view/{platform}/{lang}.png', adaptive_snapshots=15)
