import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.langs_domains import LANG_RU
from data.accounts.games_account_data import YNDX_FULL_BUY_PURCHASES, YNDX_NO_YANS
from data.flags import SKIP_GUARD
from data.games import GAME_COFFEE_ID, GAME_1212_APP_ID
from data.partner_events_data import T_BANK_DOCUMENTS_DATA
from data.services_config_data import ServiceNames
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.partners_events_locators import (
    PartnerEventsCurrencyPageLocators,
    PartnerEventsIFrameLocators,
)
from locators.partners_events_locators import (
    SidebarLocators,
    PartnerEventsPageLocators,
    PartnerEventsInfoPageLocators,
    PartnerFeedBlockLocators,
)
from locators.purchase_dialogue_locators import ItemPurchasedLocators, InAppPurchasedDialogueLocators
from pages.catalogue.catalogue_pages import CataloguePage
from pages.catalogue.partners_events_page import PartnerEventsPage, PartnerEventsInfoPage
from pages.game_coffee_page import GameCoffeePage
from pages.game_pages import GamePage
from pages.profile_pages import ProfilePage
from utilities.common.compare_screenshots import check_screenshots
from utilities.common.skip_testing_entity import skip_test_for_crowd_or_prod_env, skip_test_by_env
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import hide_yndx_bug_icon
from utilities.currency.full_buy import select_purchase_and_buy
from utilities.currency.utils import skip_disable_adv_tariffs_choice, change_user_balance
from utilities.experimental_features.partner_events_utils import (
    check_partner_offer_data,
    disable_partner_tooltip,
)
from utilities.login.login_user import login_user_full, login_user


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@allure.description('Проверка банеров Т-банка в окне пополнения в игре')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_partner_banner_view_in_game_refill_window(driver, config, platform):
    if not driver.is_mobile:
        driver.set_window_size(1600, 1100)
    with allure.step('Переходим на страницу игры'):
        driver.get(config.start_url(url=config.GAME_URL_1212, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
    game_page.open_refill_window()
    with allure.step('Проверяем отображение плашки Т-банка'):
        partner_banner = game_page.get_visible_element(PartnerEventsCurrencyPageLocators.TBANK_BANNER)
    with allure.step('Проверка скриншотов промо блока'):
        check_screenshots(
            partner_banner,
            f'partners_events/balance_refill/game/{platform}.png',
            adaptive_snapshots=5,
        )
    check_partner_offer_data(page=game_page, place='payment')


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@allure.description('Проверка банеров Т-банка в окне пополнения в каталоге')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_partner_banner_view_in_catalogue_refill_window(driver, config, platform):
    with allure.step('Переходим на страницу игры'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
        disable_partner_tooltip(driver, lang=LANG_RU)
    balance_popup = catalogue_page.open_balance_popup()
    balance_popup.click_top_up_balance_button()
    with allure.step('Проверяем отображение плашки Т-банка'):
        partner_banner = balance_popup.get_visible_element(PartnerEventsCurrencyPageLocators.TBANK_BANNER)
    with allure.step('Проверка скриншотов промо блока'):
        check_screenshots(
            partner_banner, f'partners_events/balance_refill/catalogue/{platform}.png', adaptive_snapshots=5
        )


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@allure.description('Проверка банеров Т-банка в окне пополнения в каталоге')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_open_partner_info_from_catalogue_refill(driver, config, platform):
    with allure.step('Переходим на страницу игры'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
        disable_partner_tooltip(driver, lang=LANG_RU)
    balance_popup = catalogue_page.open_balance_popup()
    balance_popup.click_top_up_balance_button()
    with allure.step('Проверяем отображение плашки Т-банка'):
        balance_popup.get_visible_element(PartnerEventsCurrencyPageLocators.TBANK_BANNER)
    with allure.step('Переходим в окно информации акции'):
        currency_partner_btn = balance_popup.get_visible_element(
            PartnerEventsCurrencyPageLocators.PARTNER_CATALOGUE_CURRENCY_BUTTON
        )
        balance_popup.click_through(currency_partner_btn)
        balance_popup.switch_to_window(-1)
        partner_info_popup = PartnerEventsInfoPage(driver)
        partner_info_popup.number_of_windows_to_be(2)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@allure.description('Проверка банеров Т-банка в окне отключения рекламы')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_partner_banner_view_in_off_adv_refill_window(driver, config, platform):
    if not driver.is_mobile:
        driver.set_window_size(1600, 1100)
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
        hide_yndx_bug_icon(profile_page)
    profile_page.expand_ad_disable_block_mobile()
    profile_page.click_disable_adv_button()
    skip_disable_adv_tariffs_choice(driver)
    with allure.step('Проверяем отображение плашки Т-банка'):
        partner_banner = profile_page.get_visible_element(PartnerEventsCurrencyPageLocators.TBANK_BANNER)
    with allure.step('Проверка скриншотов промо блока'):
        check_screenshots(partner_banner, f'partners_events/disable_adv/{platform}.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@allure.description('Проверка банеров Т-банка в инапных формах оплаты')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_partner_banner_view_in_inapp(driver, config, platform):
    product_id = 'diamond'
    with allure.step('Переходим на страницу игры'):
        driver.get(
            config.start_url(
                game_id=GAME_COFFEE_ID,
                draft=True,
                params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT,
            )
        )
        game_page = GameCoffeePage(driver)
    game_page.choose_product_in_game_coffee(product=product_id)
    with allure.step('Проверяем отображение карусели с паками'):
        game_page.get_visible_element(PartnerEventsCurrencyPageLocators.PACKS_CAROUSEL_INAPP)
    with allure.step('Проверяем отображение плашки Т-банка'):
        partner_banner = game_page.get_visible_element(PartnerEventsCurrencyPageLocators.TBANK_BANNER_INAPP)
    with allure.step('Проверка скриншотов промо блока'):
        check_screenshots(partner_banner, f'partners_events/inapp/{platform}.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # работает только на Яндексе
@allure.description('Проверка открытия модалки акции из инапов')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
def test_open_partner_modal_from_inapp(driver, config, platform):
    product_id = 'diamond'
    with allure.step('Переходим на страницу игры'):
        driver.get(config.start_url(game_id=GAME_COFFEE_ID, draft=True, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GameCoffeePage(driver)
    game_page.choose_product_in_game_coffee(product=product_id)
    with allure.step('Проверяем отображение плашки Т-банка'):
        game_page.get_visible_element(PartnerEventsCurrencyPageLocators.TBANK_BANNER_INAPP)
    with allure.step('Переходим в окно информации акции'):
        currency_partner_btn = game_page.get_visible_element(
            PartnerEventsCurrencyPageLocators.PARTNER_INAPP_CURRENCY_BUTTON
        )
        game_page.click_through(currency_partner_btn)
        game_page.switch_to_window(-1)
        partner_info_popup = PartnerEventsInfoPage(driver)
        partner_info_popup.number_of_windows_to_be(2)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка элемента сайдбара: наличие категории и переход')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
def test_open_partner_page_from_sidebar(driver, config, platform):
    main_url = config.start_url()
    partner_url = (
        ServiceURLBuilder(config)
        .add_path_segment('partner-events/tbank')
        .add_query_params({'partner-offer-flow': 'rules'})
        .build()
    )

    with allure.step('Открытие страницы каталога'):
        driver.get(main_url)
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка наличия страницы партнера в сайдбаре'):
        catalogue_page.expand_all_categories_and_tags()
        partner_category = catalogue_page.get_visible_element(SidebarLocators.SIDEBAR_CATEGORY)
        check_screenshots(partner_category, f'partners_events/sidebar/{platform}_non_active.png', adaptive_snapshots=5)
    with allure.step('Переход на страницу партнера'):
        partner_category.click()
        assert driver.current_url == partner_url, f'Неверный url, ожидали {partner_url}, увидели {driver.current_url}'
    with allure.step('Проверка отображения попапа с акцией и закрытие'):
        PartnerEventsInfoPage(driver).close()
    with allure.step('Проверка активности выбранной страницы партнера в сайдбаре'):
        catalogue_page.expand_all_categories_and_tags()
        partner_category = catalogue_page.get_visible_element(SidebarLocators.SIDEBAR_CATEGORY)
        check_screenshots(partner_category, f'partners_events/sidebar/{platform}_active.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Открытие страницы партнера по прямой ссылке')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
def test_open_partner_page_by_direct_link(driver, config, platform):
    partner_url = ServiceURLBuilder(config).add_path_segment('partner-events/tbank').build()

    with allure.step('Открытие страницы каталога'):
        driver.get(partner_url)
        partner_page = PartnerEventsPage(driver)
    with allure.step('Проверка наличия страницы партнера в сайдбаре'):
        soft = SoftAsserts()
        partner_page.soft_check_sidebar(soft_assert=soft)
        partner_page.soft_check_header_elements(soft_assert=soft)
        partner_page.soft_check_partner_content(soft_assert=soft)
        soft.assert_all()
    check_partner_offer_data(page=partner_page, place='category')


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Открытие окна информации акции из разных мест')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'place',
    [
        PartnerEventsPageLocators.PARTNER_BUTTON,
        PartnerEventsPageLocators.PARTNER_CONTENT_LINK,
    ],
    ids=['partner_button', 'block_description_link'],
)
@allure.severity(severity_level='CRITICAL')
def test_open_partner_info_popup(driver, config, platform, place):
    partner_url = ServiceURLBuilder(config).add_path_segment('partner-events/tbank').build()
    with allure.step('Открытие страницы профиля'):
        driver.get(partner_url)
        partner_page = PartnerEventsPage(driver)
    with allure.step('Проверка открытия модалки с акцией'):
        partner_page.find_element_and_click(place)
        PartnerEventsInfoPage(driver)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка переходов с блока партнера в фиде')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'place, page_class',
    [
        (PartnerFeedBlockLocators.BLOCK_HEADER, PartnerEventsPage),
        (PartnerFeedBlockLocators.BLOCK_HEADER_ARROW, PartnerEventsPage),
        (PartnerFeedBlockLocators.BLOCK_CAROUSEL_GAME, GamePage),
    ],
    ids=['header', 'header_arrow', 'game_in_carousel'],
)
@allure.severity(severity_level='CRITICAL')
def test_components_in_partner_feed_block(
    driver, config, platform, opened_partner_events_block_in_feed, place, page_class
):
    with allure.step('Проверка элементов блока партнера в фиде'):
        soft = SoftAsserts()
        opened_partner_events_block_in_feed.soft_check_partner_event_block(soft_assert=soft)
        soft.assert_all()
    check_partner_offer_data(page=opened_partner_events_block_in_feed, place='feed')
    with allure.step('Проверка переходов из блока'):
        opened_partner_events_block_in_feed.find_element_and_click(place)
        opened_partner_events_block_in_feed.switch_to_window(-1)
        page_class(driver)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Блок ивента от партнера на разных разрешениях экрана')
@pytest.mark.parametrize(
    'platform, view_param',
    [
        ('desktop', (1200, 800)),
        ('desktop', (1300, 800)),
        ('desktop', (1900, 800)),
        ('mobile', 'portrait'),
        ('mobile', 'landscape'),
    ],
    ids=['desktop_1200x800', 'desktop_1300x800', 'desktop_1900x800', 'mobile_portrait', 'mobile_landscape'],
)
@allure.severity(severity_level='CRITICAL')
def test_screenshot_partner_page_block(driver, config, platform, view_param):
    partner_url = ServiceURLBuilder(config).add_path_segment('partner-events/tbank').build()

    with allure.step('Открытие страницы партнера'):
        if not driver.is_mobile:
            driver.set_window_size(view_param[0] - 8, view_param[1])  # в SW ширина браузера меньше на 8px
        driver.get(partner_url)
        disable_partner_tooltip(driver, lang=LANG_RU)
        partner_page = PartnerEventsPage(driver)
        hide_yndx_bug_icon(partner_page)
        partner_page.wait_for_complete_page_load()
    with allure.step('Проверка наличия блока партнера на странице'):
        partner_block = partner_page.get_visible_element(PartnerEventsPageLocators.GENERAL_BLOCK)
        view_param_path = (
            f'mobile/{view_param}' if isinstance(view_param, str) else f'desktop/{view_param[0]}x{view_param[1]}'
        )
        check_screenshots(partner_block, f'partners_events/page/{view_param_path}.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка элементов блока информации')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
def test_elements_in_partner_info_block(driver, config, platform, opened_partner_events_block_in_feed):
    partner_info_popup = opened_partner_events_block_in_feed.get_opened_partner_info_block(driver)
    with allure.step('Проверка компонентов окна информации партнера'):
        soft = SoftAsserts()
        partner_info_popup.soft_check_partner_info_module(soft_assert=soft)
        soft.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Блок информации партнера на разных платформах')
@pytest.mark.parametrize(
    'platform, view_param',
    [
        ('desktop', (1900, 800)),
        ('mobile', 'portrait'),
        ('mobile', 'landscape'),
    ],
    ids=['desktop_1872x800', 'mobile_portrait', 'mobile_landscape'],
)
@allure.severity(severity_level='CRITICAL')
def test_screenshot_partner_info_block(driver, config, platform, view_param, opened_partner_events_block_in_feed):
    with allure.step('Открытие блока информации'):
        if not driver.is_mobile:
            driver.set_window_size(*view_param)
        partner_info_popup = opened_partner_events_block_in_feed.get_opened_partner_info_block(driver)
        hide_yndx_bug_icon(partner_info_popup)
        partner_info_popup.wait_for_complete_page_load()
    with allure.step('Проверка скриншотов окна с информацией акции'):
        partner_info_popup = partner_info_popup.get_visible_element(PartnerEventsInfoPageLocators.MODULE_POPUP)
        view_param_path = (
            f'mobile/{view_param}' if isinstance(view_param, str) else f'desktop/{view_param[0]}x{view_param[1]}'
        )
        check_screenshots(partner_info_popup, f'partners_events/info_block/{view_param_path}.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Авторизация через блок информации партнера')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('is_login', [True, False])
@allure.severity(severity_level='CRITICAL')
def test_login_in_partner_info_block(driver, config, platform, is_login, opened_partner_events_block_in_feed):
    partner_info_popup = opened_partner_events_block_in_feed.get_opened_partner_info_block(driver)
    with allure.step('Открытие страница авторизации'):
        partner_info_popup.find_element_and_click(PartnerEventsInfoPageLocators.BUTTON)
    if not is_login:
        login_user_full(driver)
        partner_info_popup.number_of_windows_to_be(1)
    with allure.step('Проверка открытия iframe партнера'):
        partner_info_popup.get_visible_element(PartnerEventsIFrameLocators.PARTNER_IFRAME)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка открытий ссылок акции')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
def test_open_partner_info_links(driver, config, opened_partner_events_block_in_feed, platform):
    partner_info_popup = opened_partner_events_block_in_feed.get_opened_partner_info_block(driver)
    for name_document_url, expected_data in T_BANK_DOCUMENTS_DATA.items():
        partner_info_popup.switch_to_window(0)
        partner_info_popup.check_legal_documents(expected_data, name_document_url, is_footer=False, is_pdf=True)
        driver.close()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка закрытия окна блока информации акции')
@allure.severity(severity_level='CRITICAL')
def test_close_partner_info_block(driver, config, opened_partner_events_block_in_feed):
    partner_info_popup = opened_partner_events_block_in_feed.get_opened_partner_info_block(driver)
    with allure.step('Проверка закрытия окна информации акции'):
        partner_info_popup.find_element_and_click(PartnerEventsInfoPageLocators.CLOSE_BUTTON)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка окна успешного пополнения в каталоге')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.xdist_group(name='buy_yans')
@pytest.mark.slow
def test_success_payment_catalogue(driver, config, platform):
    skip_test_for_crowd_or_prod_env(config)
    account = YNDX_FULL_BUY_PURCHASES
    change_user_balance(driver, config, yandex_login=account.login, currency_amount=0)

    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        CataloguePage(driver)
    login_user(driver, yandex_account=account)
    with allure.step('Открываем окно пополнения и совершаем покупку'):
        catalogue_page = CataloguePage(driver)
        disable_partner_tooltip(driver, lang=LANG_RU)
        refill_window = catalogue_page.open_balance_popup().open_modal_balance(is_login=False)
        select_purchase_and_buy(driver, purchase='pack', refill_popup=refill_window, country_code='225', is_login=True)
    with allure.step('Скриншотная проверка окна успешного пополнения (с условием от партнера)'):
        dialogue_window = catalogue_page.get_visible_element(ItemPurchasedLocators.BALANCE_REFILLED_POPUP)
        check_screenshots(
            dialogue_window, f'partners_events/success_payment_catalogue/{platform}.png', adaptive_snapshots=5
        )


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка окна успешного пополнения на странице игры')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.xdist_group(name='buy_yans')
@pytest.mark.slow
def test_success_payment_game(driver, config):
    skip_test_for_crowd_or_prod_env(config)
    account = YNDX_FULL_BUY_PURCHASES
    change_user_balance(driver, config, yandex_login=account.login, currency_amount=0)

    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        CataloguePage(driver)
    login_user(driver, yandex_account=account)
    with allure.step('Открываем окно пополнения и совершаем покупку'):
        driver.get(config.start_url(game_id=GAME_1212_APP_ID, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GamePage(driver)
        refill_window = game_page.open_refill_window()
        select_purchase_and_buy(driver, purchase='pack', refill_popup=refill_window, country_code='225', is_login=True)
    with allure.step('Скриншотная проверка окна успешного пополнения (с условием от партнера)'):
        dialogue_window = game_page.get_visible_element(ItemPurchasedLocators.BALANCE_REFILLED_POPUP)
        check_screenshots(dialogue_window, 'partners_events/success_payment_game/desktop.png', adaptive_snapshots=5)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка окна успешной покупки на странице игры')
@allure.severity(severity_level='CRITICAL')
@pytest.mark.slow
def test_mobile_success_inapp_purchase(driver, config):
    # тест только мобильный, потому что десктопный есть test_screenshot_success_inapp_purchase
    skip_test_by_env(
        config,
        envs_to_skip=['games-test', 'games-prestable'],
        reason='На этих стендах сбивается пользователь для тестовой покупки',
    )
    product_id = 'diamond'

    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        CataloguePage(driver)
    login_user(driver, yandex_account=YNDX_NO_YANS)
    with allure.step('Переходим на страницу игры'):
        driver.get(config.start_url(game_id=GAME_COFFEE_ID, draft=True, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT))
        game_page = GameCoffeePage(driver)
        hide_yndx_bug_icon(game_page)
    inapp_dialogue = game_page.choose_product_in_game_coffee(product=product_id)
    inapp_dialogue.click_buy()
    inapp_dialogue.check_successful_dialogue_is_visible()
    with allure.step('Скриншотная проверка окна успешной покупки (с условием от партнера)'):
        check_screenshots(
            inapp_dialogue.get_visible_element(InAppPurchasedDialogueLocators.SUCCESSFUL_INAPP_DIALOGUE),
            'partners_events/success_payment_inapp/mobile.png',
            adaptive_snapshots=5,
        )
