import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from utilities.experimental_features.partner_events_utils import disable_partner_tooltip
from data.accounts.games_account_data import YNDX_WITH_GAMES, YNDX_DEFAULT_ACCOUNT
from data.accounts.playhop_account_data import XSOLLA_DEFAULT_ACCOUNT
from data.accounts.yango_accounts_data import YANGO_DEFAULT_ACCOUNT
from data.hover_rgb_data import DOMAIN_RGB
from data.langs_domains import DEFAULT_LANGS_WITH_RTL, DEFAULT_LANGS
from data.legal_documents import FOOTER_LEGAL_DOCUMENTS_PLAYHOP
from data.page_elements import SEARCH_INPUT_PLACEHOLDER_TEXT
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames, DISTRIB_SERVICES, XSOLLA_AUTH_SERVICES
from data.testdata import CATALOGUE_PAGES_SOURCE_POINTS
from locators.balance_popup_page_locators import BalancePopupPageLocators
from locators.catalogue_page_locators import (
    CataloguePageLocators,
)
from locators.main_page_locators import MainPageLocators, PlayhopMainPageLocators
from locators.passport_locators import PassportMenuLocators
from locators.purchase_dialogue_locators import PurchaseDialogueLocators
from mapping.catalogue.header_mapping import (
    test_header_elements_mapping,
    test_header_logo_href_mapping,
    test_passport_popup_id_link_mapping,
    test_passport_popup_plus_link_mapping,
    test_passport_popup_exit_link_mapping,
    test_passport_popup_profile_link_mapping,
    test_passport_disable_ads_control_mapping,
    test_passport_help_link_mapping,
    test_open_close_passport_popup_mapping,
    test_header_icon_portal_currency_mapping,
    test_header_find_button_and_cross_in_search_input_mapping,
    test_header_user_pic_with_plus_mapping,
    test_check_passport_popup_no_login_mapping,
    test_passport_popup_login_mapping,
)
from pages.base_pages import BasePage
from pages.catalogue.catalogue_pages import CataloguePage
from pages.currency.purchase_dialogue_modal_pages import PurchaseDialogueModal
from utilities.catalogue.utils import form_header_items_list
from utilities.common.string_methods import (
    get_troubleshooting_expected_url,
    replace_expected_url_path_by_service_config,
)
from utilities.common.url_builder import ServiceURLBuilder
from utilities.common.utils import error_with_attach
from utilities.login.login_user import login_user, check_id_page_url


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_header_elements_mapping)
@allure.severity(severity_level='CRITICAL')
def test_header_elements(driver, config, lang, platform):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка элементов хедера'):
        header_elements = catalogue_page.get_navbar_elements()
        ins = []
        basic_elements = form_header_items_list(driver)
        for element in header_elements:
            for basic_element in basic_elements:
                if basic_element in element:
                    ins.append(basic_element)
        missing_elements = [x for x in basic_elements if x not in ins]
        assert not missing_elements, error_with_attach('Не нашли элементы в шапке (см. в аттаче)', missing_elements)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('source', CATALOGUE_PAGES_SOURCE_POINTS)
@allure.description(test_header_logo_href_mapping)
@allure.severity(severity_level='CRITICAL')
def test_header_logo_href(driver, config, lang, source):
    source = replace_expected_url_path_by_service_config(driver, source)
    with allure.step('Открытие страницы каталога'):
        driver.get(ServiceURLBuilder(config).add_path_segment(source).set_lang_query_params(lang=lang).build())
        catalogue_page = BasePage(driver)
    with allure.step('Проверка логотипа сервиса и ссылки в href'):
        header = catalogue_page.get_visible_element(CataloguePageLocators.HEADER, 5)
        header.logo = catalogue_page.get_visible_element(MainPageLocators.HEADER_GENERAL_LOGO)

        if config.INT_SERVICE:
            catalogue_page.get_visible_element(PlayhopMainPageLocators.HEADER_LOGO_PART_YANDEX)
            assert f'lang={lang}' in header.logo.get_attribute(
                'href'
            ), f'Нет аттрибута lang в HREF ссылке логотипа: {header.logo.get_attribute("href")}'
        else:
            catalogue_page.get_visible_element(MainPageLocators.HEADER_SINGLE_LOGO)
            assert '/games/' in header.logo.get_attribute(
                'href'
            ), f'Нет "/games/" в HREF ссылке логотипа: {header.logo.get_attribute("href")}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_open_close_passport_popup_mapping)
@allure.severity(severity_level='NORMAL')
def test_open_close_passport_popup(driver, config, lang):
    with allure.step('Открытие страницы каталога в залогине'):
        driver.get(config.start_url(lang))
        login_user(driver, lang)
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка открытия и закрытия меню паспорта'):
        passport_popup = catalogue_page.open_passport_popup(PassportMenuLocators.USER_ACCOUNT_CONTENT)
        soft = SoftAsserts()
        passport_popup.soft_check_passport_popup(lang=lang, soft_assert=soft)
        soft.assert_all()
        passport_popup.get_visible_element(CataloguePageLocators.HEADER).click()
        passport_popup.element_invisible(PassportMenuLocators.USER_PASSPORT_MENU)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_check_passport_popup_no_login_mapping)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
def test_check_passport_popup_no_login(driver, config, lang, platform):
    with allure.step('Открытие страницы каталога в незалогине'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
        popup = catalogue_page.open_passport_popup(MainPageLocators.USER_PASSPORT_CONTROL_NO_LOGIN)
        soft = SoftAsserts()
        popup.soft_check_passport_no_login_popup(soft_assert=soft)
        soft.assert_all()
        popup.close_passport_popup()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_passport_popup_login_mapping)
def test_passport_popup_login(driver, lang, config, platform):
    if driver.games_service in XSOLLA_AUTH_SERVICES:
        expected_user_name = XSOLLA_DEFAULT_ACCOUNT.username
    elif driver.games_service == ServiceNames.YANGO:
        expected_user_name = YANGO_DEFAULT_ACCOUNT.login
    else:
        expected_user_name = YNDX_DEFAULT_ACCOUNT.username
    with allure.step('Открытие страницы каталога в незалогине'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
        passport_popup = catalogue_page.open_passport_popup(MainPageLocators.USER_PASSPORT_CONTROL_NO_LOGIN)
    with allure.step('Авторизация по кнопке "Войти" в попапе'):
        passport_popup.click_login_button()
        login_user(driver, full=True)
    with allure.step('Проверка имени пользователя'):
        actual_user_passport_name = catalogue_page.get_logged_in_username()
        assert (
            actual_user_passport_name == expected_user_name
        ), f'Фактический пользователь {actual_user_passport_name} не совпал с ожидаемым {expected_user_name}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_passport_popup_id_link_mapping)
@allure.severity(severity_level='NORMAL')
def test_passport_popup_id_link(driver, config, lang):
    with allure.step('Открытие страницы каталога в залогине'):
        driver.get(config.start_url(lang))
        login_user(driver, lang)
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка перехода по ссылке id в меню паспорта'):
        passport_popup = catalogue_page.open_passport_popup()
        current_tabs = passport_popup.get_current_windows()
        passport_popup.click_id_link_button()
        passport_popup.new_window_opened(current_tabs)
        passport_popup.switch_to_window(-1)
        check_id_page_url(driver, config, lang, origin='games_header')


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_passport_popup_plus_link_mapping)
@allure.severity(severity_level='NORMAL')
def test_passport_popup_plus_link(driver, config, lang):
    if driver.games_browser == 'yabro':
        pytest.skip('Плюс остановил поддержку старого ЯБро')

    with allure.step('Открытие страницы каталога в залогине'):
        driver.get(config.start_url(lang))
        login_user(driver, lang)
        catalogue_page = CataloguePage(driver)

    with allure.step('Проверка перехода по ссылке "Будьте в плюсе"'):
        passport_popup = catalogue_page.open_passport_popup()
        if lang == 'ru':
            passport_popup.click_plus_link_button()
            passport_popup.switch_to_window(-1)
            passport_popup.wait_string_in_url('https://plus.yandex.ru/')
            passport_popup.wait_string_in_url('clientSource=games')
        else:
            passport_popup.element_invisible(PassportMenuLocators.USER_PASSPORT_MENU_PLUS_LINK)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_passport_popup_exit_link_mapping)
@allure.severity(severity_level='NORMAL')
def test_passport_popup_exit_link(driver, config, lang):
    with allure.step('Открытие страницы каталога в залогине'):
        driver.get(config.start_url(lang))
        login_user(driver, lang)
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка работы разлогина из меню паспорта'):
        html_element = catalogue_page.get_visible_element(MainPageLocators.HTML_ELEMENT)
        passport_popup = catalogue_page.open_passport_popup()
        passport_popup.click_exit_button()
        catalogue_page = CataloguePage(driver)
        catalogue_page.wait_for_staleness(html_element)  # Ждем, что страница перезагрузилась
        catalogue_page.wait_for_complete_page_load()
        catalogue_page.get_visible_element(MainPageLocators.LOGIN_BUTTON)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_passport_popup_profile_link_mapping)
@allure.severity(severity_level='NORMAL')
def test_passport_popup_profile_link(driver, config, lang):
    expected_url_path = '/user' if config.INT_SERVICE else '/games/user'
    with allure.step('Открытие страницы каталога в залогине'):
        driver.get(config.start_url(lang))
        login_user(driver, lang)
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка перехода в профиль из меню паспорта'):
        passport_popup = catalogue_page.open_passport_popup()
        passport_popup.click_profile_button()
        passport_popup.wait_string_in_url(expected_url_path)


@pytest.mark.sanity
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_passport_disable_ads_control_mapping)
@allure.severity(severity_level='NORMAL')
def test_passport_disable_ads_control(driver, config, lang):
    with allure.step('Открытие страницы каталога в залогине'):
        driver.get(config.start_url(lang))
        login_user(driver, lang)
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка открытия попапа отключения рекламы из меню паспорта'):
        passport_popup = catalogue_page.open_passport_popup()
        passport_popup.click_disable_adv_button()
        purchase_model = PurchaseDialogueModal(driver)
        soft = SoftAsserts()
        purchase_model.soft_check_purchase_dialogue_modal_elements(soft_assert=soft)
        soft.assert_all()
        purchase_dialogue_close_button = purchase_model.get_visible_element(
            PurchaseDialogueLocators.PURCHASE_DIALOGUE_CLOSE
        )
        purchase_dialogue_close_button.click()
        catalogue_page.element_invisible(PurchaseDialogueLocators.PURCHASE_DIALOGUE)
        catalogue_page.get_visible_element(CataloguePageLocators.FEED)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_passport_help_link_mapping)
@allure.severity(severity_level='NORMAL')
def test_passport_help_link(driver, config, lang):
    with allure.step('Открытие страницы каталога в залогине'):
        driver.get(config.start_url(lang))
        login_user(driver, lang)
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка перехода на страницу помощи из меню паспорта'):
        passport_popup = catalogue_page.open_passport_popup()
        passport_popup.click_help_button()
        passport_popup.switch_to_window(-1)

        if config.INT_SERVICE:
            passport_popup.wait_string_in_url(FOOTER_LEGAL_DOCUMENTS_PLAYHOP['Technical Support'].url)
        else:
            passport_popup.wait_string_in_url(get_troubleshooting_expected_url(lang))


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_header_icon_portal_currency_mapping)
@allure.severity(severity_level='CRITICAL')
def test_header_icon_portal_currency(driver, config, lang):
    expected_rgb = DOMAIN_RGB[driver.games_service]
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)
        disable_partner_tooltip(driver, lang=lang)
    with allure.step('Поиск иконки портальной валюты'):
        portal_currency = catalogue_page.get_visible_element(CataloguePageLocators.PORTAL_CURRENCY_WRAPPER)
    catalogue_page.check_hover_background(element=portal_currency, expected_rgb=expected_rgb)
    with allure.step('Закрытие окна попапа баланса кликом на иконку портальной валюты'):
        portal_currency.click()
        catalogue_page.wait_element_disappear(BalancePopupPageLocators.BALANCE_POPUP)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST, *DISTRIB_SERVICES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_header_find_button_and_cross_in_search_input_mapping)
def test_header_find_button_and_cross_in_search_input(driver, config, lang):
    expected_placeholder_text = SEARCH_INPUT_PLACEHOLDER_TEXT[driver.games_service][lang]
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
        catalogue_page = CataloguePage(driver)

    with allure.step('Ввод символов в поле поиска'):
        search_input = catalogue_page.element_clickable(CataloguePageLocators.SEARCH_INPUT)
        search_input.send_keys('1')
        with allure.step('Проверка, что кнопка "Найти" не отображается после ввода первого символа'):
            catalogue_page.wait_element_not_to_appear(CataloguePageLocators.SEARCH_BUTTON)
        search_input.send_keys('1')

    with allure.step('Проверка, что после клика в кнопку "Найти" - вводимые символы отображаются'):
        catalogue_page.element_clickable(CataloguePageLocators.SEARCH_BUTTON).click()
        assert search_input.get_attribute('value') != '', 'Ожидали отображение введенных символов в поле поиска!'

    with allure.step('Проверка работы крестика в поле поиска'):
        catalogue_page.element_clickable(CataloguePageLocators.CROSS_BUTTON).click()
        assert (
            search_input.get_attribute('value') == ''
        ), 'Ожидали, что поле ввода будет пустым после нажатия на крестик!'
        assert (
            search_input.get_attribute('placeholder') == expected_placeholder_text
        ), f'Ожидали, что после нажатия на крестик появится текст {expected_placeholder_text} в плейсхолдере!'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # Подписка плюса есть только в сервисах Яндекса
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
@allure.description(test_header_user_pic_with_plus_mapping)
def test_header_user_pic_with_plus(driver, config, lang, platform):
    if 'prestable' in config.MAIN_URL or '-test' in config.MAIN_URL:
        pytest.skip('Только для прода/крауда так как в тестовых окружениях нет рамки плюса у аккаунта')
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))

        login_user(driver, lang=lang, yandex_account=YNDX_WITH_GAMES)
        catalogue_page = CataloguePage(driver)
        catalogue_page.element_invisible(MainPageLocators.LOGIN_BUTTON)
    with allure.step('Проверка, что для ru локали показывается иконка с рамкой плюса, для en локали - без рамки плюса'):
        if lang == 'ru':
            catalogue_page.element_clickable(CataloguePageLocators.HEADER_USER_PIC_WITH_PLUS)
        else:
            catalogue_page.wait_element_not_to_appear(CataloguePageLocators.HEADER_USER_PIC_WITH_PLUS)
            catalogue_page.element_clickable(CataloguePageLocators.HEADER_USER_PIC)
