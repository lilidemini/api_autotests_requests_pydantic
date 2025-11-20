import allure
import pytest

from data.accounts.yango_accounts_data import YANGO_DEFAULT_ACCOUNT
from utilities.common.utils import error_with_attach
from locators.catalogue_page_locators import CataloguePageLocators
from data.langs_domains import DEFAULT_LANGS, LANG_RU
from data.services_config_data import (
    ServiceNames,
    INT_SERVICES,
    DISTRIB_SERVICES,
    XSOLLA_AUTH_SERVICES,
)
from locators.main_page_locators import MainPageLocators
from utilities.common.utils import (
    get_expected_canonical_attributes,
    get_expected_url_lang_pairs,
    get_expected_canonical_attributes_for_int_services,
    get_expected_url_lang_pairs_int_services,
)

from mapping.accounts.main_mapping import (
    test_login_logout_user_mapping,
    test_playhop_login_logout_user_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from data.accounts.games_account_data import YNDX_DEFAULT_ACCOUNT
from data.accounts.playhop_account_data import XSOLLA_DEFAULT_ACCOUNT
from utilities.login.login_user import click_login_button, login_user


@pytest.mark.sanity
@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for int services: test_playhop_login_logout_user
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_login_logout_user_mapping)
@allure.severity(severity_level='CRITICAL')
def test_login_logout_user(driver, lang, config):
    expected_url_str = 'passport'
    expected_username = YNDX_DEFAULT_ACCOUNT.username
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang=lang))
        catalogue_page = CataloguePage(driver)
    click_login_button(catalogue_page)
    catalogue_page.wait_string_in_url(expected_url_str)
    login_user(driver, full=True)
    catalogue_page.get_visible_element(MainPageLocators.USER_PASSPORT_CONTROL, timeout=5)
    with allure.step('Проверка, что после логина в шапке отображается иконка пользователя'):
        catalogue_page.element_invisible(MainPageLocators.LOGIN_BUTTON)
        catalogue_page.element_clickable(CataloguePageLocators.HEADER_USER_PIC)
    with allure.step('Проверка, что у иконки пользователя нет рамки плюса в шапке'):
        catalogue_page.wait_element_not_to_appear(CataloguePageLocators.HEADER_USER_PIC_WITH_PLUS)
    with allure.step(f'Проверка имени {expected_username}'):
        actual_user_passport_name = catalogue_page.get_logged_in_username()
        assert (
            actual_user_passport_name == expected_username
        ), f'Фактический пользователь {actual_user_passport_name} не совпал с ожидаемым {expected_username}'
    catalogue_page.logout_user()


@pytest.mark.sanity
@pytest.mark.applicable_services(*XSOLLA_AUTH_SERVICES)
@allure.description(test_playhop_login_logout_user_mapping)
@allure.severity(severity_level='CRITICAL')
def test_playhop_login_logout_user(driver, config):
    expected_username = XSOLLA_DEFAULT_ACCOUNT.username
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    click_login_button(catalogue_page)
    catalogue_page.switch_to_window(-1)
    expected_str = 'auth/xsolla'
    catalogue_page.wait_string_in_url(expected_str)
    login_user(driver, full=True)
    with allure.step(f'Проверка имени {expected_username}'):
        actual_user_passport_name = catalogue_page.get_logged_in_username()
        assert (
            actual_user_passport_name == expected_username
        ), f'Фактический пользователь {actual_user_passport_name} не совпал с ожидаемым {expected_username}'
    catalogue_page.logout_user()


@pytest.mark.sanity
@pytest.mark.applicable_services(
    ServiceNames.YANDEX
)  # для INT_SERVICES отдельный тест из-за сложной параметризации для Игр
@allure.description('https://yandex.ru/support/webmaster/robot-workings/canonical.html')
@pytest.mark.parametrize(('lang', 'custom_tld'), [('ru', None), ('ru', 'en'), ('en', None), ('en', 'tk'), ('en', 'uz')])
@allure.severity(severity_level='NORMAL')
def test_canonical_alternate(driver, config, lang, custom_tld):
    url = config.MAIN_URL if lang == LANG_RU else config.MAIN_URL_COM
    params = {'lang': custom_tld} if custom_tld else {}
    expected_canonical_attributes = get_expected_canonical_attributes(config, lang, custom_tld)
    expected_url_lang_pairs = get_expected_url_lang_pairs(config, lang, custom_tld)

    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(url=url, params=params))
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка канонических атрибутов'):
        canonical = catalogue_page.get_present_element(MainPageLocators.CANONICAL)
        canonical_attributes = catalogue_page.get_all_element_attributes(canonical)
        assert canonical_attributes == expected_canonical_attributes, (
            f'Ожидались канонические атрибуты:\n'
            f'{expected_canonical_attributes},\nно получены\n'
            f'{canonical_attributes}'
        )
    with allure.step('Проверка пар альтернативных ссылок и языков'):
        alternate_url_lang_pairs = catalogue_page.get_alternate_url_lang_pairs()
        assert len(expected_url_lang_pairs) == len(
            alternate_url_lang_pairs
        ), 'Длина пар альтернативных ссылок и языков должна совпадать с ожидаемой'
        assert expected_url_lang_pairs == alternate_url_lang_pairs, error_with_attach(
            'Пары альтернативных ссылок и языков не совпали с ожидаемыми',
            expected_url_lang_pairs,
            alternate_url_lang_pairs,
        )


@pytest.mark.sanity
@pytest.mark.applicable_services(*INT_SERVICES, *DISTRIB_SERVICES)
@allure.description('https://yandex.ru/support/webmaster/robot-workings/canonical.html')
@allure.severity(severity_level='NORMAL')
def test_canonical_alternate_int_services(driver, config):
    expected_canonical_attributes = get_expected_canonical_attributes_for_int_services(config)
    expected_url_lang_pairs = get_expected_url_lang_pairs_int_services(driver, config)

    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    with allure.step('Проверка канонических атрибутов'):
        canonical = catalogue_page.get_present_element(MainPageLocators.CANONICAL)
        canonical_attributes = catalogue_page.get_all_element_attributes(canonical)
        assert canonical_attributes == expected_canonical_attributes, (
            f'Ожидались канонические атрибуты:\n'
            f'{expected_canonical_attributes},\nно получены\n'
            f'{canonical_attributes}'
        )
    with allure.step('Проверка пар альтернативных ссылок и языков'):
        alternate_url_lang_pairs = catalogue_page.get_alternate_url_lang_pairs()
        assert len(expected_url_lang_pairs) == len(
            alternate_url_lang_pairs
        ), 'Длина пар альтернативных ссылок и языков должна совпадать с ожидаемой'
        assert expected_url_lang_pairs == alternate_url_lang_pairs, error_with_attach(
            'Пары альтернативных ссылок и языков не совпали с ожидаемыми',
            expected_url_lang_pairs,
            alternate_url_lang_pairs,
        )


@pytest.mark.sanity
@pytest.mark.applicable_services(ServiceNames.YANGO)
@allure.description(test_login_logout_user_mapping)
@allure.severity(severity_level='CRITICAL')
def test_login_user_yango(driver, config):
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url())
        catalogue_page = CataloguePage(driver)
    click_login_button(catalogue_page)
    catalogue_page.wait_string_in_url('passport')
    login_user(driver, full=True)
    with allure.step(f'Проверка имени {YANGO_DEFAULT_ACCOUNT.login}'):
        actual_user_passport_name = catalogue_page.get_logged_in_username()
        assert (
            actual_user_passport_name == YANGO_DEFAULT_ACCOUNT.login
        ), f'Фактический пользователь {actual_user_passport_name} не совпал с ожидаемым {YANGO_DEFAULT_ACCOUNT.login}'
