import allure
import pytest
from nrt_pytest_soft_asserts.soft_asserts import SoftAsserts

from utilities.common.skip_testing_entity import skip_test_by_env
from data.accounts.yango_accounts_data import YANGO_DEFAULT_ACCOUNT
from locators.main_page_locators import MainPageLocators
from data.accounts.games_account_data import YNDX_DEFAULT_ACCOUNT
from data.accounts.playhop_account_data import XSOLLA_DEFAULT_ACCOUNT
from data.langs_domains import DEFAULT_LANGS
from data.page_elements import LOGIN_LINK_TEXT
from data.profile import (
    ADV_ALREADY_DISABLED_BLOCK_TEXT_RU,
    ADV_ALREADY_DISABLED_BLOCK_TEXT_EN,
    ADV_DISABLE_BLOCK_DESCRIPTION,
)
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames, XSOLLA_AUTH_SERVICES
from locators.catalogue_page_locators import CataloguePageLocators
from locators.profile_page_locators import GamesProfilePageLocators
from mapping.accounts.profile_mapping import (
    test_profile_page_popup_profile_from_info_mapping,
    test_profile_page_click_user_pic_edit_mapping,
    test_mobile_profile_page_click_user_pic_edit_mapping,
    test_mobile_profile_page_click_user_pic_edit_click_on_pic_mapping,
    test_profile_page_notification_tumblers_mapping,
    test_profile_page_link_without_login_mapping,
    test_profile_page_popup_profile_from_icon_mapping,
    test_profile_page_click_catalogue_link_mapping,
    test_disable_adv_block_on_profile_page_no_login_mapping,
    test_disable_adv_block_with_disabled_adv_mapping,
    test_check_not_autorized_profile_page_mapping,
    test_check_shortcut_block_clikable_on_profile_page_mapping,
    test_check_autorized_profile_page_mapping,
    test_check_user_name_and_email_after_login_mapping,
    test_empty_section_your_games_in_the_profile_mapping,
    test_profile_page_legal_info_with_login_mapping,
    test_check_legal_block_on_profile_page_mapping,
)
from pages.catalogue.catalogue_pages import CataloguePage
from pages.profile_pages import ProfilePage
from utilities.common.utils import get_expected_lang
from utilities.login.login_user import login_user


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_profile_page_notification_tumblers_mapping)
@allure.severity(severity_level='NORMAL')
def test_profile_page_notification_tumblers(driver, lang, config, platform):
    expected_count = 6
    if config.INT_SERVICE:
        skip_test_by_env(config, ['games-test', 'prestable'], reason='https://st.yandex-team.ru/GAMES-38928')
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    assert profile_page.get_count_of_on_subscriptions_tumblers() == expected_count, 'Не все тумблеры включены'
    profile_page.change_tumbler_state()
    with allure.step('Проверяем, что после изменений тумблер будет выключен'):
        tumbler_states_after_changing = profile_page.get_tumbler_state()
        assert (
            not tumbler_states_after_changing
        ), f'Ожидалось, что после изменений тумблер в блоке будет выключен, но он в состоянии {tumbler_states_after_changing}'
    driver.refresh()
    with allure.step('Проверяем, что после рефреша измененное ранее состояние тумблера сохраняется'):
        tumbler_states_after_refresh = profile_page.get_tumbler_state()
        assert (
            not tumbler_states_after_refresh
        ), f'Ожидалось, что после рефреша измененное ранее состояние тумблера сохранится, но он в состоянии {tumbler_states_after_refresh}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_profile_page_legal_info_with_login_mapping)
@allure.severity(severity_level='NORMAL')
def test_profile_page_legal_info_with_login(driver, lang, config):
    expected_count = 2
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        login_user(driver, lang=lang)
        profile_page = ProfilePage(driver)
    assert profile_page.get_count_on_tumblers_legal_info() == expected_count, 'Не все тумблеры включены'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@pytest.mark.parametrize('is_login', [True, False], ids=['login', 'nologin'])
@allure.description(test_check_legal_block_on_profile_page_mapping)
def test_check_legal_block_on_profile_page(driver, config, lang, is_login, platform, open_profile_page):
    with allure.step('Открытие страницы профиля'):
        profile_page = ProfilePage(driver)
    profile_page.scroll_to_legal_block()
    soft = SoftAsserts()
    profile_page.soft_check_legal_block(soft, is_login=is_login)
    profile_page.soft_check_legal_block_text(lang, is_login=is_login, soft_assert=soft)
    soft.assert_all()
    profile_page.check_legal_link_click()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_profile_page_link_without_login_mapping)
@allure.severity(severity_level='CRITICAL')
def test_profile_page_link_without_login(driver, config):
    with allure.step('Открытие страницы профиля'):
        lang = get_expected_lang(driver)
        expected_href_part = 'xsolla' if driver.games_service in XSOLLA_AUTH_SERVICES else 'passport'
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
        login_button = profile_page.get_login_button_element()
    with allure.step('Проверка ссылки в href для кнопки логина на странице профиля'):
        assert (
            login_button.text == LOGIN_LINK_TEXT[lang]
        ), f'Получили неожиданный текст кнопки логина: "{login_button.text}" (вместо "{LOGIN_LINK_TEXT[lang]}")'
        login_button_href = login_button.get_attribute('href')
        assert (
            expected_href_part in login_button_href
        ), f'Ссылка HREF в кнопке логина не содержит ожидаемого "{expected_href_part}": {login_button_href}'
        if config.INT_SERVICE and config.GAMES_SERVICE != ServiceNames.YANGO:
            assert (
                'origin=games_profile_header' not in login_button_href
            ), f'Ссылка HREF в кнопке логина содержит origin (его быть не должно): {login_button_href}'
        else:
            assert (
                'origin=games_profile_header' in login_button_href
            ), f'Ссылка HREF в кнопке логина не содержит ожидаемого origin=games_profile_header: {login_button_href}'


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_profile_page_popup_profile_from_icon_mapping)
@allure.severity(severity_level='CRITICAL')
def test_profile_page_popup_profile_from_icon(driver, lang, config):
    """по нажатию на USER_CAMERA_ON_PICTURES открывается USER_POPUP_PROFILE"""
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        login_user(driver, lang=lang)
        profile_page = ProfilePage(driver)
    profile_page.click_camera_icon_btn_on_user_picture_and_check_user_edit_opened()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_profile_page_popup_profile_from_info_mapping)
@allure.severity(severity_level='CRITICAL')
def test_profile_page_popup_profile_from_info(driver, lang, config):
    """по нажатию на USER_INFO_LINK открывается USER_POPUP_PROFILE"""
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        login_user(driver, lang=lang)
        profile_page = ProfilePage(driver)
    profile_page.click_change_btn_on_user_info_block_and_check_user_edit_opened()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.description(test_profile_page_click_catalogue_link_mapping)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
def test_profile_page_click_catalogue_link(driver, config, lang):
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    with allure.step('Проверка перехода из профиля в каталог по кнопке "Все игры"'):
        profile_page.get_visible_element(GamesProfilePageLocators.GO_TO_GAMES_LINK).click()
        catalogue_page = CataloguePage(driver)
        catalogue_page.scroll_screens(2)
        catalogue_page.get_visible_element(CataloguePageLocators.FEED_GROUP, 10)


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # for playhop: Playhop has separate Xsolla profile windows opened
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
@allure.description(test_profile_page_click_user_pic_edit_mapping)
def test_profile_page_click_user_pic_edit(driver, config, lang):
    with allure.step('Открытие страницы профиля игрока в залогине'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        login_user(driver, lang=lang)
        profile_page = ProfilePage(driver)
    profile_page.click_change_btn_on_user_info_block_and_check_user_edit_opened()
    with allure.step('Проверяем видимость и нажимаем на крестик, открывшегося поп-апа'):
        profile_page.get_visible_element(GamesProfilePageLocators.PROFILE_EDIT_REQUISITES_CLOSE).click()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
@allure.description(test_mobile_profile_page_click_user_pic_edit_mapping)
def test_mobile_profile_page_click_user_pic_edit(driver, config, lang):
    with allure.step('Открытие страницы профиля игрока в залогине'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        login_user(driver, lang=lang)
        profile_page = ProfilePage(driver)
    profile_page.click_change_btn_on_user_info_block_and_check_user_edit_opened()
    if not config.INT_SERVICE:
        with allure.step('Проверяем наличие на странице крестика закрытия окна редактирования профиля'):
            profile_page.get_visible_element(GamesProfilePageLocators.PROFILE_EDIT_REQUISITES_CLOSE).click()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='NORMAL')
@allure.description(test_mobile_profile_page_click_user_pic_edit_click_on_pic_mapping)
def test_mobile_profile_page_click_user_pic_edit_click_on_pic(driver, config, lang):
    with allure.step('Открытие страницы профиля игрока в залогине'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        login_user(driver, lang=lang)
        profile_page = ProfilePage(driver)
    profile_page.click_on_user_picture_btn_and_check_user_edit_opened()
    if not config.INT_SERVICE:
        with allure.step('Проверяем наличие на странице крестика закрытия окна редактирования профиля'):
            profile_page.get_visible_element(GamesProfilePageLocators.PROFILE_EDIT_REQUISITES_CLOSE).click()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_disable_adv_block_on_profile_page_no_login_mapping)
def test_disable_adv_block_on_profile_page_no_login(driver, config, lang, platform):
    expected_text = ADV_DISABLE_BLOCK_DESCRIPTION[lang]
    with allure.step('Открытие страницы профиля игрока в незалогине'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    profile_page.expand_ad_disable_block_mobile()
    soft = SoftAsserts()
    profile_page.soft_check_disabled_adv_block(soft)
    soft.assert_all()
    adv_disable_block_description = profile_page.get_disable_ads_block_description_text()
    assert (
        adv_disable_block_description == expected_text
    ), f'Тексты отличаются: ожидали {expected_text}, получили {adv_disable_block_description}'


@pytest.mark.applicable_services(ServiceNames.YANDEX)  # disable_ads login только для яндекс
@pytest.mark.parametrize(
    'lang, expected_text',
    [
        ('ru', ADV_ALREADY_DISABLED_BLOCK_TEXT_RU),
        ('en', ADV_ALREADY_DISABLED_BLOCK_TEXT_EN),
    ],
    ids=[
        'ru',
        'en',
    ],
)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.severity(severity_level='CRITICAL')
@allure.description(test_disable_adv_block_with_disabled_adv_mapping)
def test_disable_adv_block_with_disabled_adv(driver, config, lang, expected_text, login_and_disable_ads, platform):
    with allure.step('Открытие страницы профиля игрока в незалогине'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    profile_page.expand_ad_disable_block_mobile()
    soft = SoftAsserts()
    profile_page.soft_check_already_disabled_adv(soft_assert=soft)
    soft.assert_all()
    disabled_counter_text = profile_page.get_adv_already_disables_counter_text()
    assert (
        expected_text in disabled_counter_text
    ), f'Тексты отличаются: ожидали {expected_text}, получили {disabled_counter_text}'


@pytest.mark.not_for_headless
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_check_autorized_profile_page_mapping)
def test_check_autorized_profile_page(driver, lang, platform, config):
    with allure.step('Открытие страницы профиля в залогине'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        login_user(driver, lang)
        profile_page = ProfilePage(driver)
    soft = SoftAsserts()
    profile_page.soft_check_header_elements(soft_assert=soft)
    profile_page.soft_check_authorized_profile_page(soft)
    if platform == 'desktop':
        profile_page.soft_check_footer(soft_assert=soft)
    soft.assert_all()


@pytest.mark.not_for_headless
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_check_not_autorized_profile_page_mapping)
def test_check_not_autorized_profile_page(driver, lang, platform, config):
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    soft = SoftAsserts()
    profile_page.soft_check_header_elements(soft_assert=soft)
    profile_page.soft_check_not_authorized_profile_page(soft_assert=soft)
    if platform == 'desktop':
        profile_page.soft_check_footer(soft_assert=soft)
    soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_check_shortcut_block_clikable_on_profile_page_mapping)
def test_check_shortcut_block_clikable_on_profile_page(driver, lang, platform, config):
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    profile_page.check_shortcut_block_clickable()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.description(test_check_user_name_and_email_after_login_mapping)
def test_check_user_name_and_email_after_login(driver, lang, config):
    if driver.games_service in XSOLLA_AUTH_SERVICES:
        expected_user_name, expected_user_email = XSOLLA_DEFAULT_ACCOUNT.username, XSOLLA_DEFAULT_ACCOUNT.login
    elif driver.games_service == ServiceNames.YANGO:
        expected_user_name, expected_user_email = YANGO_DEFAULT_ACCOUNT.login, YANGO_DEFAULT_ACCOUNT.email
    else:
        expected_user_name, expected_user_email = YNDX_DEFAULT_ACCOUNT.username, YNDX_DEFAULT_ACCOUNT.email
    with allure.step('Открытие страницы профиля'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
    with allure.step('Авторизация по кнопке "Войти" в блоке с аватаркой пользователя'):
        profile_page = ProfilePage(driver)
        html_element = profile_page.get_visible_element(MainPageLocators.HTML_ELEMENT)
        login_user(driver, lang)
        profile_page.wait_for_staleness(html_element)  # Ждем, что страница перезагрузилась
        profile_page.wait_for_complete_page_load()
    with allure.step('Проверка, что отображаются имя и email пользователя, которыми залогинились'):
        actual_user_name = profile_page.get_autorized_user_displayed_name()
        actual_user_email = profile_page.get_autorized_user_displayed_email()
        soft = SoftAsserts()
        soft.assert_true(
            actual_user_name == expected_user_name,
            f'Не совпадает имя пользователя. Ожидали - {expected_user_name}, получили {actual_user_name}',
        )
        soft.assert_true(
            actual_user_email == expected_user_email,
            f'Не совпадает имя пользователя. Ожидали - {expected_user_email}, получили {actual_user_email}',
        )
    actual_games_count = profile_page.get_games_count_on_my_games_block()
    soft.assert_true(actual_games_count > 1, 'Не отображаются игры в блоке "Мои игры"')
    soft.assert_all()


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@allure.severity(severity_level='CRITICAL')
@allure.description(test_empty_section_your_games_in_the_profile_mapping)
def test_empty_section_your_games_in_the_profile(driver, config, lang):
    with allure.step('Открытие страницы профиля игрока в незалогине'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        profile_page = ProfilePage(driver)
    profile_page.check_empty_section_my_games_is_visible()
    profile_page.check_no_games_in_the_my_games_section()
    link_to_play = profile_page.get_my_games_hint_link_to_play()
    assert link_to_play.get_attribute('href'), 'Слово "поиграть" не является ссылкой'
    with allure.step('Открытие страницы каталога кликом по слову "Поиграть"'):
        link_to_play.click()
        catalogue_page = CataloguePage(driver)
        soft = SoftAsserts()
    catalogue_page.soft_check_feed(soft_assert=soft)
    soft.assert_all()
