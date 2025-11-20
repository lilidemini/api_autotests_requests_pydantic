import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.flags import SKIP_GUARD
from data.games import GAME_HEDGIES_APP_ID
from utilities.common.utils import error_with_attach
from pages.external_pages import ExternalPage
from data.langs_domains import DEFAULT_LANGS, LANG_RU
from locators.catalogue_page_locators import CataloguePageLocators
from data.services_config_data import ServiceNames, MAIN_SERVICES
from locators.main_page_locators import MainPageLocators
from data.urls_data import LOGO_WITHOUT_YANDEX_URL_IN_GAME, LOGO_WITHOUT_YANDEX_URL_IN_CATALOGUE
from data.testdata import DISTRIBUTION_SAMPLES, SKIP_SPLASH_SCREEN_WAIT
from locators.game_page_locators import (
    GamePageLocators,
    GamePagePurchaseModalLocators,
)
from locators.purchase_dialogue_locators import PurchaseDialogueLocators
from locators.promo_locators import PromoOnboardingLocators
from locators.adv_locators import InterstitialLocators
from locators.external_elements_locators import ExternalElementsLocators
from locators.left_menu_page_locators import LeftMenuPageLocators
from pages.catalogue.catalogue_pages import CataloguePage
from mapping.distribution_mapping import (
    test_distribution_open_catalogue_mapping,
    test_distribution_fullscreen_presented_mapping,
    test_distribution_onboarding_not_presented_mapping,
    test_distribution_logging_via_iframe_mapping,
    test_game_page_with_distribution_utm_mapping,
    test_distribution_authorization_mapping,
    test_uaas_usersplit_get_in_samples_mapping,
    test_distribution_sport_express_not_in_samples_mapping,
    test_distribution_without_logo_mapping,
    test_distribution_categories_mapping,
    test_distribution_portal_currency_in_game_mapping,
)
from pages.game_pages import GamePage
from utilities.metrika.request_and_metrika import get_specific_request
from utilities.distribution.utils import update_iframe_url, delete_exp_cookies, get_sample_console_info
from utilities.metrika.request_and_metrika import get_specific_console_log


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_distribution_open_catalogue_mapping)
@allure.severity(severity_level='NORMAL')
def test_distribution_open_catalogue(driver, config, open_distribution_catalogue):
    with allure.step('Открываем каталог на сайте партнера и проверяем, что он открывается корректно'):
        update_iframe_url(driver, config.start_url())
        catalogue_page = CataloguePage(driver)
        soft_assert = SoftAsserts()
        catalogue_page.soft_check_header_elements(soft_assert, distrib_page=True)
        catalogue_page.soft_check_sidebar(soft_assert)
        soft_assert.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Открытие каталога игр на сайте дистрибуционного партнера')
@allure.severity(severity_level='NORMAL')
def test_mobile_distribution_open_catalogue(driver, config, open_distribution_catalogue):
    with allure.step('Открываем каталог в моб. браузере на сайте партнера и проверяем, что он открывается корректно'):
        update_iframe_url(driver, config.start_url())
        catalogue_page = CataloguePage(driver)
        soft_assert = SoftAsserts()
        catalogue_page.soft_check_header_elements(soft_assert, distrib_page=True)
        catalogue_page.soft_check_sidebar(soft_assert)
        soft_assert.assert_all()


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_distribution_fullscreen_presented_mapping)
@allure.severity(severity_level='NORMAL')
def test_distribution_fullscreen_presented(driver, config, open_distribution_catalogue):
    with allure.step('Открываем игру на сайте партнера'):
        update_iframe_url(driver, config.start_url(url=config.GAME_BUBBLE_HIT), accept_cookies=True)
        game_page = GamePage(driver)
        soft = SoftAsserts()
        game_page.soft_check_common_elements_on_game_page(soft_assert=soft, distrib_page=True)
        soft.assert_all()
    # гард оставлен специально для тестирования дистрибуции с ним
    game_page.close_guard_dialogue()
    game_page.assert_adv_is_presented(locator=InterstitialLocators.MODAL_ADV_FULLSCREEN)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_distribution_onboarding_not_presented_mapping)
@allure.severity(severity_level='NORMAL')
def test_distribution_onboarding_not_presented(driver, config, open_distribution_catalogue):
    with allure.step('Открываем игру на сайте партнера'):
        update_iframe_url(
            driver,
            config.start_url(
                url=config.GAME_URL_MINING_EMPIRE_COM,
                params={
                    'flags': '{"adv-block":{"fullscreen":"none","rewarded":"none","fullscreen_landscape":"none"},"splash_screen_time_limit":1}',
                    **SKIP_GUARD,
                },
            ),
            accept_cookies=True,
        )
        game_page = GamePage(driver)
    with allure.step('Проверяем отображается ли промо'):
        game_page.wait_element_not_to_appear(PromoOnboardingLocators.PROMO_ONBOARDING, check_time=3)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_distribution_logging_via_iframe_mapping)
@allure.severity(severity_level='NORMAL')
def test_distribution_logging_via_iframe(driver, config, open_distribution_catalogue):
    with allure.step('Открываем каталог на сайте партнера'):
        update_iframe_url(driver, config.start_url(metrika_debug=True))
        CataloguePage(driver)
    with allure.step('Проверка наличия события type=framing'):
        log = get_specific_request(driver, in_post_data='type=framing')
        excepted_value = 'reason=outer_legal'
    with allure.step(f'Проверка наличия события {excepted_value} для type=framing'):
        found_log = str(log.get('postData', str()))
        assert excepted_value in found_log, error_with_attach(
            f'Ожидали получить {excepted_value} для type=framing, но его не было в логе', found_log
        )


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_game_page_with_distribution_utm_mapping)
@allure.severity(severity_level='NORMAL')
def test_game_page_with_distribution_utm(driver, config, lang):
    with allure.step('Открываем игру на сайте партнера'):
        driver.get(
            config.start_url(
                lang=lang,
                game_id=GAME_HEDGIES_APP_ID,
                params={
                    'utm_campaign': 'pincatalog',
                    'utm_medium': 'sport-express-ya-games',
                    'utm_source': 'game_header_logo',
                    'ypr': 'https://sport-express.ru',
                    **SKIP_GUARD,
                    **SKIP_SPLASH_SCREEN_WAIT,
                },
            )
        )
        game_page = GamePage(driver)
    with allure.step('Получаем путь к файлу картинки лого и сравниваем его с эталонным'):
        header_logo = game_page.element_clickable(GamePageLocators.MENU_SINGLE_LOGO_HEADER)
        src = header_logo.get_attribute('src')
        assert (
            src == LOGO_WITHOUT_YANDEX_URL_IN_GAME[lang]
        ), 'Пути к картинкам не совпадают, нужно проверить, что в шапке не отображается слово Яндекс!'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_distribution_authorization_mapping)
@allure.severity(severity_level='NORMAL')
def test_distribution_authorization(driver, config, open_distribution_catalogue):
    external_page = ExternalPage(driver)
    external_page.close_passport_popup_on_distrib_site()
    with allure.step('Открываем каталог на сайте партнера'):
        update_iframe_url(driver, config.start_url())
        catalogue_page = CataloguePage(driver)
    catalogue_page.login_on_distribution_site()
    with allure.step('Проверка логина на сайте партнера'):
        catalogue_page.element_invisible(MainPageLocators.LOGIN_BUTTON)
        catalogue_page.get_visible_element(MainPageLocators.USER_PASSPORT_CONTROL)
        catalogue_page.get_visible_element(CataloguePageLocators.HEADER_USER_PIC)
    catalogue_page.logout_on_distribution_site()
    with allure.step('Проверка разлогина на сайте партнера'):
        catalogue_page.element_clickable(MainPageLocators.LOGIN_BUTTON)


@pytest.mark.applicable_services(*MAIN_SERVICES)  # на 20 доменах нет дистрибуции
@allure.severity(severity_level='CRITICAL')
@allure.description(test_uaas_usersplit_get_in_samples_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
def test_uaas_usersplit_get_in_samples(driver, config, lang):
    expected_log = 'distribTestIds exist'
    with allure.step('Стираем куку экспериментов и открываем каталог'):
        driver.get(config.start_url(lang=lang))
        delete_exp_cookies(driver)
        driver.refresh()
        CataloguePage(driver)
    get_sample_console_info(driver, samples=DISTRIBUTION_SAMPLES)
    get_specific_console_log(driver, expected_log=expected_log)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_distribution_sport_express_not_in_samples_mapping)
@allure.severity(severity_level='CRITICAL')
def test_distribution_sport_express_not_in_samples(driver, config, open_distribution_catalogue):
    expected_log = 'distribTestIds not exist'
    url_to_replace = config.start_url()
    with allure.step('Стираем куку экспериментов и открываем каталог Sport-express'):
        delete_exp_cookies(driver)
        driver.refresh()
        update_iframe_url(driver, url_to_replace)
        CataloguePage(driver)
    get_sample_console_info(driver, samples=DISTRIBUTION_SAMPLES)
    get_specific_console_log(driver, expected_log=expected_log)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_distribution_without_logo_mapping)
@allure.severity(severity_level='CRITICAL')
def test_distribution_without_logo(driver, config, platform):
    distribution_partner_url = config.start_url(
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
    with allure.step('Получаем путь к файлу картинки лого и сравниваем его с эталонным'):
        header_distrib_logo = catalogue_page.element_clickable(MainPageLocators.HEADER_DISTRIB_SINGLE_LOGO)
        src = header_distrib_logo.get_attribute('src')
        assert (
            src == LOGO_WITHOUT_YANDEX_URL_IN_CATALOGUE[LANG_RU]
        ), 'Пути к картинкам не совпадают, нужно проверить, что в шапке не отображается логотип Яндекс!'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize(
    'category, category_locator',
    [
        ('Новые', LeftMenuPageLocators.NEW_CATEGORY),
        ('Аркады', LeftMenuPageLocators.ARCADE),
        ('Казино', LeftMenuPageLocators.CASINO_CATEGORY),
    ],
    ids=[
        'new',
        'arcade',
        'casino',
    ],
)
@allure.description(test_distribution_categories_mapping)
@allure.severity(severity_level='CRITICAL')
def test_distribution_categories(driver, config, platform, category, category_locator, open_distribution_catalogue):
    with allure.step('Открытие каталога на сайте партнера'):
        update_iframe_url(driver, config.start_url())
        catalogue_page = CataloguePage(driver)
    with allure.step(f'Открываем категорию "{category}" из сайдбара'):
        if driver.is_mobile:
            catalogue_page.click_mobile_open_sidebar_btn()  # открываем меню
            catalogue_page.scroll_to_visible_web_element(category_locator)
        element = catalogue_page.get_visible_element(category_locator)
        catalogue_page.click_through(element)
        catalogue_page = CataloguePage(driver)
        category_title = catalogue_page.get_visible_element(CataloguePageLocators.FEED_SECTION_NAME).text
        catalogue_page.check_category_name(category_title)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_distribution_portal_currency_in_game_mapping)
@allure.severity(severity_level='CRITICAL')
def test_distribution_portal_currency_in_game(driver, config, open_distribution_catalogue):
    with allure.step('Открытие страницы игры на сайте партнера'):
        update_iframe_url(
            driver,
            config.start_url(url=config.GAME_URL_MINING_EMPIRE_COM, params=SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT),
            accept_cookies=True,
        )
        game_page = GamePage(driver)
        soft = SoftAsserts()
        game_page.soft_check_common_elements_on_game_page(soft_assert=soft, distrib_page=True)
        game_page.soft_check_disable_ad_button_on_game_page(soft_assert=soft)
        soft.assert_all()
        game_page.get_visible_element(GamePageLocators.MENU_SINGLE_LOGO_HEADER)
    with allure.step('Открытие попапа пополнения баланса'):
        game_page.element_invisible(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_SPINNER, timeout=15)
        balance_popup = game_page.get_present_element(ExternalElementsLocators.PORTAL_CURRENCY)
        game_page.click_through(balance_popup)
    with allure.step('Закрытие попапа пополнения баланса'):
        balance_close_button = game_page.get_present_element(
            GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_CLOSE_BUTTON
        )
        game_page.click_through(balance_close_button)
        game_page.element_invisible(PurchaseDialogueLocators.PURCHASE_DIALOGUE)
