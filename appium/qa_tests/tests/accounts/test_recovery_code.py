import time

import allure
import pytest

from utilities.common.skip_testing_entity import skip_test_by_env
from data.langs_domains import DEFAULT_LANGS_WITH_RTL, DEFAULT_LANGS
from data.profile import RECOVERY_CODE_COPIED_MESSAGE, RECOVERY_CODE_SUCCESS_MESSAGE, RECOVERY_CODE_FAILED_MESSAGE
from data.services_config_data import DEFAULT_SERVICE_LIST, ServiceNames
from mapping.accounts.recovery_code_mapping import (
    test_recovery_code_paste_mapping,
    test_recovery_code_success_mapping,
    test_recovery_code_fail_mapping,
    test_recovery_block_auth_btn_mapping,
)
from pages.profile_pages import RecoveryCodeProfile, ProfilePage
from utilities.common.utils import paste_data_using_hotkeys
from utilities.login.login_user import login_user


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_recovery_code_paste_mapping)
def test_recovery_code_paste(driver, lang, config, platform):
    with allure.step('Открытие страницы профиля неавторизованным пользователем'):
        profile_url = config.start_url(lang, url=config.PROFILE_URL)
        driver.get(profile_url)
        ProfilePage(driver)
    with allure.step('Копируем код восстановления'):
        recovery_code_control = RecoveryCodeProfile(driver)
        recovery_code_element = recovery_code_control.get_recovery_code_element()
        recovery_code_element.click()
        recovery_code_text = recovery_code_element.text
    recovery_code_control.get_recovery_code_hint_element()
    recovery_code_control.get_recovery_code_hint_link_login()
    login_user(driver, lang)
    driver.get(profile_url)
    ProfilePage(driver)
    recovery_code_control = RecoveryCodeProfile(driver)
    input_element = recovery_code_control.get_recovery_code_input_element()
    with allure.step('Проверяем, что код вставляется в поле'):
        paste_data_using_hotkeys(config, input_element)
        actual_input_value = recovery_code_control.get_recovery_code_input_element().get_attribute('value')
        assert (
            actual_input_value == recovery_code_text
        ), f'Ожидали увидеть в поле скопированный код {recovery_code_text}, но получили {actual_input_value}'


@pytest.mark.not_for_headless
@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@allure.severity(severity_level='CRITICAL')
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_recovery_code_success_mapping)
def test_recovery_code_success(driver, lang, config, platform):
    with allure.step('Открытие страницы профиля неавторизованным пользователем'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        ProfilePage(driver)
    with allure.step('Копируем код восстановления'):
        recovery_code_control = RecoveryCodeProfile(driver)
        recovery_code_control.get_recovery_code_element().click()
    message = recovery_code_control.get_message_box_message_text()
    recovery_code_control.check_message_box_text_is_correct(RECOVERY_CODE_COPIED_MESSAGE[lang], message)
    login_user(driver, lang)
    ProfilePage(driver)
    with allure.step('Отправка кода восстановления кнопкой "Отправить"'):
        recovery_code_control = RecoveryCodeProfile(driver)
        time.sleep(1)
        input_element = recovery_code_control.get_recovery_code_input_element()
        paste_data_using_hotkeys(config, input_element)
        recovery_code_control.get_recovery_code_send_btn_element().click()
    message_text = recovery_code_control.get_message_box_message_text()
    recovery_code_control.check_message_box_text_is_correct(RECOVERY_CODE_SUCCESS_MESSAGE[lang], message_text)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_recovery_code_fail_mapping)
@pytest.mark.slow
def test_recovery_code_fail(driver, lang, config, platform):
    with allure.step('Открытие страницы профиля неавторизованным пользователем'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        ProfilePage(driver)
    with allure.step('Авторизация через ссылку логина в блоке с кодом восстановления'):
        recovery_code_control = RecoveryCodeProfile(driver)
        recovery_code_control.get_recovery_code_element()
        login_user(driver, lang)
        ProfilePage(driver)
    with allure.step('Проверка валидации поля для вставки кода восстановления'):
        recovery_code_control = RecoveryCodeProfile(driver)
        recovery_code_control.get_recovery_code_input_element().send_keys(1)
        recovery_code_control.get_recovery_code_send_btn_element().click()
        message_text = recovery_code_control.get_message_box_message_text()
        recovery_code_control.check_message_box_text_is_correct(RECOVERY_CODE_FAILED_MESSAGE[lang], message_text)


@pytest.mark.applicable_services(*DEFAULT_SERVICE_LIST)
@pytest.mark.parametrize('lang', DEFAULT_LANGS_WITH_RTL)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description(test_recovery_block_auth_btn_mapping)
@pytest.mark.slow
def test_recovery_block_auth_btn(driver, lang, config, platform):
    skip_test_by_env(
        config,
        [ServiceNames.YANGO],
        'Другая форма авторизации, на янго скип, ждем фикс от паспорта (перепроверить тест после 01/11/2025)',
    )
    with allure.step('Открытие страницы профиля неавторизованным пользователем'):
        driver.get(config.start_url(lang, url=config.PROFILE_URL))
        ProfilePage(driver)
    with allure.step('Авторизация через ссылку логина в блоке с кодом восстановления'):
        recovery_code_control = RecoveryCodeProfile(driver)
        recovery_code_control.get_recovery_code_element()
        recovery_code_control.get_link_on_login_element().click()
        login_user(driver, full=True)
