import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from data.accounts.games_account_data import YNDX_NO_YANS
from data.flags import SKIP_GUARD
from utilities.common.skip_testing_entity import skip_test_for_desktop_int_services
from data.accounts.playhop_account_data import XSOLLA_NULL_BALANCE
from data.langs_domains import GAMES_UNSUPPORTED_LANG, GENERAL_UNSUPPORTED_LANG, DEFAULT_LANGS
from data.locations import USA_WASHINGTON_FAKEGEO
from data.page_elements import ERROR_404_PAGE_TEXTS
from data.services_config_data import (
    DEFAULT_SERVICE_LIST,
    ServiceNames,
    INT_SERVICES,
    MAIN_SERVICES,
    NON_ENG_INT_SERVICES,
)
from data.testdata import SKIP_SPLASH_SCREEN_WAIT
from locators.adv_locators import InterstitialLocators
from locators.app_page_locators import AppPageLocators
from locators.catalogue_page_locators import CataloguePageLocators
from locators.error_page_locators import ErrorPageLocators
from locators.external_elements_locators import ExternalElementsLocators
from locators.game_page_locators import (
    GamePageElements,
    GamePageLocators,
    GamePagePurchaseModalLocators,
    GamePageMobileDisablingAdsLocators,
)
from locators.left_menu_page_locators import LeftMenuPageLocators
from locators.main_page_locators import MainPageLocators
from locators.sticky_banner_locators import StickyBannerLocators
from mapping.game.game_page_mapping import (
    test_available_game_on_platform_mapping,
    test_unavailable_game_on_platform_mapping,
    test_game_page_app_preview_video_loaded_mapping,
    test_game_page_app_yandex_games_notification_mapping,
    test_disable_ad_button_sticky_without_auth_mapping,
    test_game_shortcut_invisible_with_params_mapping,
    test_add_unavailable_game_on_platform_in_your_games_mapping,
    test_game_page_app_with_long_nonexistent_game_id_mapping,
    test_mobile_game_page_app_with_long_nonexistent_game_id_mapping,
    test_mobile_game_page_app_yandex_games_notification_mapping,
    test_utm_back_not_catalogue_page_mapping,
    test_check_disable_ads_popup_mapping,
    test_game_page_splash_screen_is_visible_mapping,
    test_middle_layer_back_button_mapping,
)
from pages.base_pages import BasePage
from pages.catalogue.catalogue_pages import CataloguePage
from pages.error_pages import ErrorPage
from pages.game_pages import (
    GamePage,
    GamePlayPopup,
    GameMenuPopup,
)
from utilities.common.local_storage import get_yandex_games_notification_object
from utilities.common.skip_testing_entity import skip_test_by_env
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import get_random_game_id, get_rsya_adv_mocks_dict
from utilities.currency.full_buy import go_to_payment_frame
from utilities.currency.utils import skip_disable_adv_tariffs_choice
from utilities.game.utils import check_fullscreen
from utilities.login.login_user import login_user


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Проверка основных элементов страницы игры')
@allure.severity(severity_level='CRITICAL')
def test_game_page_elements(driver, config, lang, opened_1212_game_with_guard):
    soft = SoftAsserts()
    opened_1212_game_with_guard.soft_check_common_elements_on_game_page(soft_assert=soft)
    soft.assert_all()
    opened_1212_game_with_guard.close_guard_dialogue()


@pytest.mark.not_for_headless
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description('Проверка кнопки фулскрина в игре')
@allure.severity(severity_level='CRITICAL')
def test_fullscreen_button(driver, config, lang, opened_game_skip_guard):
    check_fullscreen(driver, is_fullscreen=False)
    opened_game_skip_guard.click_fullscreen_button()
    check_fullscreen(driver, is_fullscreen=True)
    opened_game_skip_guard.click_fullscreen_button()
    check_fullscreen(driver, is_fullscreen=False)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_game_shortcut_invisible_with_params_mapping)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize(
    'query_param, value',
    (
        ('clid', '2928445'),
        ('clid', '7303704'),
        ('clid', '2928517'),
        ('utm_source', 'distrib_int'),
        ('utm_source', 'distrib'),
        ('utm_source', 'morda'),
        ('utm_source', 'morda_kz'),
    ),
)
def test_game_shortcut_invisible_with_params(driver, query_param, value, config):
    with allure.step(f'Открытие игры с параметрами {query_param}={value}'):
        driver.get(
            config.start_url(
                url=config.GAME_BUBBLE_HIT,
                params={'flags': '{"shortcut_wait_on_game_load_timeout":2}', query_param: value, **SKIP_GUARD},
            )
        )
        game_page = GamePage(driver)
    with allure.step('Проверка что поп-ап выноса ярлыка не отображается'):
        game_page.element_invisible(ExternalElementsLocators.SHORTCUT_DESKTOP_POPUP)


@pytest.mark.sanity
@pytest.mark.applicable_services(*MAIN_SERVICES)  # TODO временно удалили для AWG - GAMESAUTOMATION-839
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_check_disable_ads_popup_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
def test_check_disable_ads_popup(driver, config, lang, platform, opened_game):
    opened_game.click_menu_button()
    game_menu = GameMenuPopup(driver)
    game_menu.click_disable_ad_button()
    skip_disable_adv_tariffs_choice(driver)
    opened_game.check_disable_ads_popup()
    opened_game.close_disable_ads_popup()
    with allure.step('Проверка, что диалог отключения рекламы закрыт'):
        opened_game.element_invisible(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_DIALOG)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_disable_ad_button_sticky_without_auth_mapping)
@allure.severity(severity_level='NORMAL')
def test_disable_ad_button_sticky_without_auth(driver, config):
    with allure.step('Открытие страницы игры'):
        driver.get(
            ServiceURLBuilder(config)
            .set_game_path('182783')
            .add_query_params(params={**get_rsya_adv_mocks_dict(), **SKIP_GUARD, **SKIP_SPLASH_SCREEN_WAIT})
            .build()
        )
        game_page = GamePage(driver)
    game_page.wait_and_check_modal_ad()
    with allure.step('Клик на кнопку отключения рекламы над контейнером sticky'):
        disable_ad_button = game_page.get_visible_element(GamePageLocators.HEADER_DISABLE_ADV_BUTTON)
        disable_ad_button.click()
        skip_disable_adv_tariffs_choice(driver)
    with allure.step('Открытие диалога отключения рекламы'):
        game_page.get_visible_element(GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_DIALOG)
    with allure.step('Клик на кнопку "Авторизоваться"'):
        game_page.get_visible_element(
            GamePageMobileDisablingAdsLocators.GAME_DISABLING_ADS_DIALOG_AUTH_BUTTON_MOBILE
        ).click()
    with allure.step('Переключение на вкладку с паспортом'):
        game_page.switch_to_window(-1)
    with allure.step('Авторизация юзером c балансом <20 янов'):
        login_user(
            driver,
            yandex_account=YNDX_NO_YANS,
            xsolla_account=XSOLLA_NULL_BALANCE,
            full=driver.is_int_service,
        )
    with allure.step('Возвращение на вкладку с диалогом отключения рекламы'):
        game_page.switch_to_window(0)
        game_page.find_element_and_click(
            GamePagePurchaseModalLocators.PURCHASE_POPUP_CURRENCY_PACK
        )  # после возвращения во вкладку для аккаунта с нулевым балансом не обновляется модалка отключения рекламы и требуется клик в пак
    with allure.step('Проверка отображения диалога отключения рекламы и полей данных об оплате'):
        go_to_payment_frame(driver, country_code='225')
        if driver.games_service == ServiceNames.YANDEX:
            payment_form = GamePagePurchaseModalLocators.GAME_PAGE_PURCHASE_MODAL_PAYMENT_FORM
        else:
            payment_form = GamePagePurchaseModalLocators.BALANCE_REFILL_XSOLLA
        game_page.get_visible_element(payment_form)


@pytest.mark.applicable_services(*INT_SERVICES)
@allure.description('При переходе на игру 18+ появляется 404 страница')
@allure.severity(severity_level='NORMAL')
def test_404_page_casino(driver, config):
    lang = driver.service_config.default_int_lang
    with allure.step('Открытие игры 18+ категории "Казино"'):
        url_to_go = config.start_url(lang=lang, game_id=142287)
        driver.get(url_to_go)
    with allure.step('Инициализация страницы об ошибке'):
        error_page = ErrorPage(driver)
        error_page_title_text = error_page.get_visible_element(ErrorPageLocators.TITLE).text
        error_page_description_text = error_page.get_visible_element(ErrorPageLocators.DESCRIPTION).text
    with allure.step('Проверка содержимого страницы об ошибке'):
        assert ERROR_404_PAGE_TEXTS[lang][0] in error_page_title_text, (
            f'Ожидаемая надпись {ERROR_404_PAGE_TEXTS[lang][0]} отличается от фактической {error_page_title_text}',
        )
        assert ERROR_404_PAGE_TEXTS[lang][2] in error_page_description_text, (
            f'Ожидаемое описание ошибки {ERROR_404_PAGE_TEXTS[lang][2]} '
            f'отличается от фактического {error_page_description_text}',
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_unavailable_game_on_platform_mapping)
@allure.severity(severity_level='NORMAL')
def test_unavailable_game_on_platform(driver, lang, config, platform):
    unavailable_game_url = {
        'desktop': config.UNAVAILABLE_GAME_DESKTOP,
        'mobile': config.UNAVAILABLE_GAME_MOBILE,
    }
    with allure.step(f'Открываем версию недоступной игры на платформе {platform}'):
        driver.get(config.start_url(lang, url=unavailable_game_url[platform]))
    with allure.step('Проверка наличия блока предупреждающего о том, что игра не поддерживается на текущем устройстве'):
        unavailable_game_page = BasePage(driver)
        unavailable_game_description = unavailable_game_page.get_visible_element(
            GamePageElements.UNAVAILABLE_GAME_DESCRIPTION
        )
    with allure.step('Проверка, что блок с предупреждением не пустой'):
        assert unavailable_game_description.text != '', 'Блок с предупреждением пустой'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_available_game_on_platform_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='NORMAL')
def test_available_game_on_platform(driver, lang, config, platform):
    available_game_url = {
        'desktop': config.UNAVAILABLE_GAME_MOBILE,
        'mobile': config.UNAVAILABLE_GAME_DESKTOP,
    }
    with allure.step(f'Открываем версию доступной игры на платформе {platform}'):
        driver.get(config.start_url(lang, url=available_game_url[platform], params=SKIP_SPLASH_SCREEN_WAIT))
    with allure.step('Проверка, что игра загружается'):
        game_page = GamePage(driver)
    with allure.step('Проверка, что гард игры доступен'):
        game_page.guard_dialogue = GamePlayPopup(driver)
        game_page.close_guard_dialogue()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_add_unavailable_game_on_platform_in_your_games_mapping)
@allure.severity(severity_level='NORMAL')
def test_add_unavailable_game_on_platform_in_your_games(driver, lang, config, platform):
    unavailable_game_url = {
        'desktop': config.UNAVAILABLE_GAME_DESKTOP,
        'mobile': config.UNAVAILABLE_GAME_MOBILE,
    }
    driver.get(config.start_url(lang, url=unavailable_game_url[platform], params=SKIP_SPLASH_SCREEN_WAIT))
    app_page = BasePage(driver)
    with allure.step('Кнопка "Добавить в Ваши игры" кликабельна (синяя)'):
        add_recent_button = app_page.element_clickable(GamePageLocators.ADD_RECENT_BUTTON)
    with allure.step('Текст кнопки "Добавить в Ваши игры" не пуст'):
        assert add_recent_button.text != '', f'текст кнопки {add_recent_button.text} пустой'
    with allure.step('Кликнуть на кнопку "Добавить в Ваши игры"'):
        add_recent_button.click()
        disabled_button = app_page.get_present_element(GamePageLocators.ADD_RECENT_BUTTON_DISABLED)
    with allure.step('Кнопка "Добавить в Ваши игры" не кликабельна (стала серой)'):
        assert not disabled_button.is_enabled(), 'Кнопка "Добавить в Ваши игры" кликабельна'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize(
    'case',
    ({'clid': '2832767'}, {'a_delay': '120000'}),
    ids=['clid_2832767', 'a_delay_120000'],
)
@allure.description('Tests for params which turn off or delay ads')
@allure.severity(severity_level='NORMAL')
def test_game_custom_query_no_ads(driver, lang, case, config):
    with allure.step('Открытие страницы игры'):
        driver.get(
            config.start_url(
                lang, url=config.AD_CHECK_GAME_URL_OM_NOM_RUN, params=case | SKIP_GUARD | SKIP_SPLASH_SCREEN_WAIT
            )
        )
        game_page = GamePage(driver)
    with allure.step('Проверка работы параметра отключения или задержки рекламы'):
        if 'a_delay' not in case.keys():  # Согласовали с Наташей, что сейчас ожидаем стики
            game_page.element_invisible(StickyBannerLocators.STICKY_BANNER)
        game_page.element_invisible(InterstitialLocators.MODAL_AD)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description('Проверка, что каталог откроется на английском')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', GENERAL_UNSUPPORTED_LANG)
def test_unsupported_langs_game_query_param(driver, config, lang):
    skip_test_by_env(
        config,
        [ServiceNames.WOWSPIELE, ServiceNames.JUEGOCASA],
        'В WowSpiele и JuegoCasa не открываются языковые поддиректории',
    )
    unsupported_langs = {f'{lang}': {'params': {'lang': f'{lang}'}, 'straight': True}}
    with allure.step(f'Открытие страницы игры на языке {lang}'):
        driver.get(config.start_url(lang=f'{lang}', url=config.GAME_URL_1212, **unsupported_langs[f'{lang}']))
        game_page = GamePage(driver)
    with allure.step('Проверка, что игра открылась на английском языке'):
        game_page.get_visible_element(MainPageLocators.HTML_LANG_EN)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip only for Games
@allure.description('Проверка, что каталог откроется на английском')
@allure.severity(severity_level='NORMAL')
@pytest.mark.parametrize('lang', GAMES_UNSUPPORTED_LANG)
def test_games_unsupported_langs_game_query_param(driver, config, lang):
    unsupported_langs = {f'{lang}': {'params': {'lang': f'{lang}'}, 'straight': True}}
    with allure.step(f'Открытие страницы игры на языке {lang}'):
        driver.get(config.start_url(lang=f'{lang}', url=config.GAME_URL_1212, **unsupported_langs[f'{lang}']))
        game_page = GamePage(driver)
    with allure.step('Проверка, что игра открылась на английском языке'):
        game_page.get_visible_element(MainPageLocators.HTML_LANG_EN)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_game_page_app_preview_video_loaded_mapping)
@allure.severity(severity_level='NORMAL')
def test_game_page_app_preview_video_loaded(driver, config, lang, platform, opened_1212_game_with_guard):
    opened_1212_game_with_guard.open_info_page()
    with allure.step('Поиск карточки с видео (всегда первая)'):
        video_preview = opened_1212_game_with_guard.get_visible_element(AppPageLocators.APP_MODAL_CARD)
    with allure.step('Ждём что видео на карточке загрузится'):
        opened_1212_game_with_guard.element_invisible(
            AppPageLocators.APP_MODAL_CARD_SPINNER, parent_element=video_preview
        )
        opened_1212_game_with_guard.get_present_element(
            AppPageLocators.APP_MODAL_CARD_VIDEO, parent_element=video_preview
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('game_id_type', ('digits', 'letters', 'mixed'))
@allure.description(test_game_page_app_with_long_nonexistent_game_id_mapping)
@allure.severity(severity_level='NORMAL')
def test_game_page_app_with_long_nonexistent_game_id(driver, lang, config, game_id_type):
    if game_id_type == 'digits' and driver.games_service in NON_ENG_INT_SERVICES:
        pytest.skip('Теряем языковой параметр при переадресации и получаем тексты на английском (вместо de)')

    with allure.step('Открытие игры c НЕсуществующим длинным id'):
        game_id = get_random_game_id(game_id_type=game_id_type, length=20)
        driver.get(config.start_url(lang, game_id=game_id))
    with allure.step('Инициализация страницы об ошибке'):
        error_page = ErrorPage(driver)
        error_page_title_text = error_page.get_visible_element(ErrorPageLocators.TITLE).text
        error_page_description_text = error_page.get_visible_element(ErrorPageLocators.DESCRIPTION).text
        error_page_feed_header_text = error_page.get_visible_element(ErrorPageLocators.FEED_HEADER).text
    with allure.step('Проверка содержимого страницы об ошибке'):
        assert ERROR_404_PAGE_TEXTS[lang][0] in error_page_title_text, (
            f'Ожидаемая надпись {ERROR_404_PAGE_TEXTS[lang][0]} отличается от фактической {error_page_title_text}',
        )
        assert ERROR_404_PAGE_TEXTS[lang][1] in error_page_description_text, (
            f'Ожидаемое описание ошибки {ERROR_404_PAGE_TEXTS[lang][1]} '
            f'отличается от фактического {error_page_description_text}',
        )
        assert ERROR_404_PAGE_TEXTS[lang][3] in error_page_feed_header_text, (
            f'Ожидаемая надпись в хедере {ERROR_404_PAGE_TEXTS[lang][3]} '
            f'отличается от фактической {error_page_feed_header_text}',
        )


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_mobile_game_page_app_with_long_nonexistent_game_id_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('game_id_type', ('digits', 'letters', 'mixed'))
@allure.severity(severity_level='NORMAL')
def test_mobile_game_page_app_with_long_nonexistent_game_id(driver, lang, config, game_id_type):
    if game_id_type == 'digits' and driver.games_service in NON_ENG_INT_SERVICES:
        pytest.skip('Теряем языковой параметр при переадресации и получаем тексты на английском (вместо de)')

    with allure.step('Попытка открытия игры c длинным НЕсуществующим id'):
        game_id = get_random_game_id(game_id_type=game_id_type, length=20)
        driver.get(config.start_url(lang, game_id=game_id))
    with allure.step('Инициализация страницы об ошибке'):
        error_page = ErrorPage(driver)
        error_page_title_text = error_page.get_visible_element(ErrorPageLocators.TITLE).text
        error_page_description_text = error_page.get_visible_element(ErrorPageLocators.DESCRIPTION).text
        error_page_feed_header_text = error_page.get_visible_element(ErrorPageLocators.FEED_HEADER).text
    with allure.step('Проверка содержимого страницы об ошибке'):
        assert ERROR_404_PAGE_TEXTS[lang][0] in error_page_title_text, (
            f'Ожидаемая надпись {ERROR_404_PAGE_TEXTS[lang][0]} не содержится в фактической {error_page_title_text}',
        )
        assert ERROR_404_PAGE_TEXTS[lang][1] in error_page_description_text, (
            f'Ожидаемое описание ошибки {ERROR_404_PAGE_TEXTS[lang][1]} '
            f'не содержится в фактической {error_page_description_text}',
        )
        assert ERROR_404_PAGE_TEXTS[lang][3] in error_page_feed_header_text, (
            f'Ожидаемая надпись в хедере {ERROR_404_PAGE_TEXTS[lang][3]} '
            f'не содержится в фактической {error_page_feed_header_text}',
        )


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
@allure.description(test_game_page_app_yandex_games_notification_mapping)
def test_game_page_app_yandex_games_notification(driver, config, lang, game_by_authorized_user):
    ygn_str = get_yandex_games_notification_object(driver)
    with allure.step('Проверка полей firebaseToken, puid и uuid в yandexGames_notifications_data'):
        assert ygn_str, 'Не смогли получить объект yandexGames_notifications_data из local storage'
        assert (
            ygn_str['firebaseToken'] is None
        ), f'Ожидаемое значение параметра firebaseToken не None: {ygn_str["firebaseToken"]}'
        assert ygn_str['puid'] != '', 'Ожидаемое значение параметра puid оказалось пустым'
        assert ygn_str['uuid'] is None, f'Ожидаемое значение параметра uuid не None: {ygn_str["uuid"]}'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: skip
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
@allure.description(test_mobile_game_page_app_yandex_games_notification_mapping)
def test_mobile_game_page_app_yandex_games_notification(driver, config, lang, game_by_authorized_user):
    ygn_str = get_yandex_games_notification_object(driver)
    with allure.step('Проверка полей firebaseToken, puid и uuid в yandexGames_notifications_data'):
        assert ygn_str, 'Не смогли получить объект yandexGames_notifications_data из local storage'
        assert (
            ygn_str['firebaseToken'] is None
        ), f'Ожидаемое значение параметра firebaseToken не None: {ygn_str["firebaseToken"]}'
        assert ygn_str['puid'] != '', 'Ожидаемое значение параметра puid оказалось пустым'
        assert ygn_str['uuid'] is None, f'Ожидаемое значение параметра uuid не None: {ygn_str["uuid"]}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_utm_back_not_catalogue_page_mapping)
@pytest.mark.parametrize(
    'query_params',
    [
        {'utm_source': 'morda_kz'},
        {'clid': '2928517'},
        {'clid': '2928445'},
        {'utm_source': 'distrib_int'},
        {'utm_source': 'morda'},
    ],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.slow
@allure.severity(severity_level='CRITICAL')
def test_utm_back_not_catalogue_page(driver, config, query_params, platform):
    with allure.step(f'Открытие страницы игры с параметром {str(query_params)}'):
        driver.get(ServiceURLBuilder(config, url=config.GAME_BUBBLE_HIT).add_query_params(params=query_params).build())
        game_page = GamePage(driver)
    game_page.close_guard_dialogue()
    game_page.close_ad_or_continue()
    with allure.step('Кликаем в центр игры, чтобы запустить подмену истории'):
        game_page.click_center(game_page.game_frame)
    with allure.step('Клик на кнопку назад'):
        driver.back()
    with allure.step('Проверяем, что каталог НЕ открылся'):
        page = BasePage(driver)
        page.wait_url_does_not_include(config.MAIN_URL)
        page.element_invisible(CataloguePageLocators.FEED)
        page.element_invisible(LeftMenuPageLocators.LEFT_MENU)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_game_page_splash_screen_is_visible_mapping)
def test_game_page_splash_screen_is_visible(driver, config, lang, opened_game_with_all_adv_types):
    skip_test_for_desktop_int_services(driver, lang)

    with allure.step('Проверка, что показался сплеш-скрин'):
        opened_game_with_all_adv_types.get_visible_element(GamePageLocators.SPLASHSCREEN_GAME_ICON)
        opened_game_with_all_adv_types.get_visible_element(GamePageLocators.SPLASHSCREEN_GAME_LOADING_TEXT)
        opened_game_with_all_adv_types.close_guard_dialogue()
    with allure.step('Проверка, что после принятия гарда сплеш-скрин не показывается'):
        opened_game_with_all_adv_types.element_invisible(GamePageLocators.SPLASHSCREEN_GAME_ICON)
        opened_game_with_all_adv_types.element_invisible(GamePageLocators.SPLASHSCREEN_GAME_LOADING_TEXT)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_middle_layer_back_button_mapping)
@allure.severity(severity_level='CRITICAL')
def test_middle_layer_back_button(driver, config):
    lang = driver.service_config.default_int_lang
    yclid_value = '3575674436459429887'
    expected_url = config.start_url(
        lang=lang,
        params={
            'yclid': yclid_value,
            'fakegeo': USA_WASHINGTON_FAKEGEO,
        },
    )
    with allure.step('Переход на страницу игры'):
        game_url = config.start_url(
            lang=lang,
            game_id='184980',
            params={
                'utm_medium': 'search',
                'utm_source': 'yandex',
                'utm_campaign': 'rus_games_title-k50-11_desk_yandex_search_460.new|72279172',
                'utm_content': 'k50id|0100000043264421497_43264421497|cid|72279172|gid|5130253440|aid|13475523908|adp|no|pos|premium1|src|search_none|dvc|desktop|main',
                'k50id': '0100000043264421497_43264421497',
                'utm_term': 'шахматы онлайн играть',
                'yclid': yclid_value,
                'fakegeo': USA_WASHINGTON_FAKEGEO,
            },
        )
        driver.get(game_url)
        game_page = GamePage(driver)
        game_page.element_invisible(GamePagePurchaseModalLocators.PURCHASE_POPUP_BALANCE_SPINNER, timeout=20)
    with allure.step('Нажатие кнопки "< Back" в среднем слое'):
        game_page.get_visible_element(GamePageLocators.MIDDLE_LAYER_BACK_BUTTON).click()
    with allure.step('Проверка, что вкладка с игрой закрылась и открылся каталог игр'):
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_for_complete_page_load()
        catalogue_page.number_of_windows_to_be(1)
        assert (
            driver.current_url == expected_url
        ), f'Ожидаемый URL главной страницы каталога не совпал с текущим {driver.current_url}'
