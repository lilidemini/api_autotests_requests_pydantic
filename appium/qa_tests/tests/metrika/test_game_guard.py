import allure
import pytest

from data.langs_domains import LANG_RU, DEFAULT_LANGS
from data.services_config_data import ServiceNames, MAIN_SERVICES
from locators.game_page_locators import GamePageLocators
from mapping.metrika.game_guard_mapping import (
    test_metrika_more_info_mapping,
    test_metrika_get_link_lang_directory_com_from_guard_logo_mapping,
    test_metrika_guard_play_heartbeat_events_mapping,
    test_metrika_auth_event_mapping,
)
from utilities.common.skip_testing_entity import skip_test_by_env, skip_test_for_desktop_int_services
from utilities.metrika.request_and_metrika import (
    wait_metrika_request_sent,
    get_log_by_regex,
)


# На десктопе гард есть только на КУБР доменах Яндекс Игр


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_metrika_more_info_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_more_info(driver, config, opened_game_with_guard_default_lang):
    metrika_event = '"borrowParams":{"guard":{"info":true}}'
    opened_game_with_guard_default_lang.click_more_info()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)


@pytest.mark.applicable_services(*MAIN_SERVICES, ServiceNames.ALLWEBGAMES)
@pytest.mark.parametrize('lang', DEFAULT_LANGS)
@pytest.mark.parametrize('platform', ['desktop', 'mobile'])
@allure.description('Проверка события "game_page_guard_learn_more_render" при рендере кнопки "Подробнее об игре"')
@allure.severity(severity_level='NORMAL')
def test_metrika_about_game_button_render(driver, lang, platform, config, opened_1212_game_with_guard):
    skip_test_for_desktop_int_services(driver, lang)
    expected_log = 'game_page_guard_learn_more_render'
    wait_metrika_request_sent(driver, in_post_data=expected_log)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка события "game_page_guard_learn_more_click" при клике на кнопку "Подробнее об игре"')
@allure.severity(severity_level='NORMAL')
def test_metrika_about_game_button_click(driver, config, opened_game_with_guard_default_lang):
    expected_log = 'game_page_guard_learn_more_click'
    opened_game_with_guard_default_lang.click_more_info()
    wait_metrika_request_sent(driver, in_post_data=expected_log)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description('Проверка события "game_page_guard_learn_more_click" при клике на кнопку "Подробнее об игре"')
@allure.severity(severity_level='NORMAL')
def test_mobile_metrika_about_game_button_click(driver, config, opened_game_with_guard_default_lang):
    expected_log = 'game_page_guard_learn_more_click'
    with allure.step('Скроллим гард'):
        play_button = opened_game_with_guard_default_lang.get_visible_element(GamePageLocators.PLAY_BUTTON_MOBILE)
        opened_game_with_guard_default_lang.scroll_to_web_element(play_button, align_to_top=True)
    wait_metrika_request_sent(driver, in_post_data=expected_log)


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_metrika_get_link_lang_directory_com_from_guard_logo_mapping)
def test_metrika_get_link_lang_directory_com_from_guard_logo(driver, config, opened_game_with_guard_default_lang):
    expected_href = f'/{driver.service_config.domain_postfix}?utm_source=game_guard_logo'
    href = opened_game_with_guard_default_lang.get_href_from_guard_logo()
    with allure.step(f'Проверка что в ссылке в лого в гарде href = "{expected_href}"'):
        assert expected_href in href, f'href не равен ожидаемому, фактически получили - {href}'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@allure.description(test_metrika_guard_play_heartbeat_events_mapping)
@pytest.mark.parametrize('lang', [LANG_RU])
def test_metrika_guard_play_heartbeat_events(driver, config, lang, opened_1212_game_with_guard):
    guard_up_state, guard_info_state = 'guard=up', 'guard=info'
    general_pattern = r'type=play_heartbeat(?=.*/app_id=96458)(?=.*{}.*)(?=.*/extra_bits=\d+)'
    pattern_guard_up = general_pattern.format(guard_up_state)
    pattern_guard_info = general_pattern.format(guard_info_state)
    log = get_log_by_regex(driver, post_data_pattern=pattern_guard_up)
    with allure.step('Проверка получения лога'):
        assert log, f'Не получили лог с паттерном {pattern_guard_up}'

    app_page = opened_1212_game_with_guard.click_more_info()
    log = get_log_by_regex(driver, post_data_pattern=pattern_guard_info)
    with allure.step('Проверка получения лога'):
        assert log, f'Не получили лог с паттерном {pattern_guard_info}'
    with allure.step('Закрываем страницу информации об игре'):
        app_page.element_clickable(app_page.close_button_locator).click()
    log = get_log_by_regex(driver, post_data_pattern=pattern_guard_up)
    with allure.step('Проверка получения лога'):
        assert log, f'Не получили новый лог с паттерном {pattern_guard_up}'


@pytest.mark.applicable_services(ServiceNames.YANDEX)
@pytest.mark.not_for_headless
@pytest.mark.parametrize('lang', [LANG_RU])
@allure.description(test_metrika_auth_event_mapping)
@allure.severity(severity_level='NORMAL')
def test_metrika_auth_event(driver, config, lang, opened_1212_game_with_guard):
    skip_test_by_env(config, ['games-test'], reason='Метричные автотесты работают нестабильно на testing')
    metrika_event = '"borrowParams":{"guard":{"auth":true'

    opened_1212_game_with_guard.guard_dialogue.click_guard_authorization_button()
    wait_metrika_request_sent(driver, in_url=metrika_event, in_post_data=metrika_event)
