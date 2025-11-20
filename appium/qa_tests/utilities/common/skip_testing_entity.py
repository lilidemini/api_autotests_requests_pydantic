import pytest

from data.browser_names import OldBrowserNames
from data.langs_domains import KUBR_LANG, LANG_RU
from data.services_config_data import DISTRIB_SERVICES


def skip_test_by_env(config, envs_to_skip, reason='Тест не может быть пройден на этом стенде'):
    if isinstance(envs_to_skip, str):
        envs_to_skip = [envs_to_skip]
    if any(env in config.MAIN_URL for env in envs_to_skip):
        pytest.skip(reason=reason)


def skip_some_pages_for_distrib_services(driver, page_name):
    if driver.games_service in DISTRIB_SERVICES:
        if page_name in ['editors_choice', 'action', 'profile']:
            pytest.skip(f'В {driver.games_service} нет страниц Популярного и Профиля')


def skip_test_for_old_browsers(driver, message='Не запускаем тест на старых браузерах'):
    if driver.games_browser != 'chrome':
        pytest.skip(message)


def skip_test_for_crowd_or_prod_env(config):
    if 'prestable' not in config.MAIN_URL and '-test' not in config.MAIN_URL:
        pytest.skip('Only for testing/prestable')


def skip_test_for_specific_old_browsers(
    driver, browser_name=OldBrowserNames.EDGE, message='Не запускаем тест на данном старом браузерах'
):
    if driver.games_browser == browser_name:
        pytest.skip(message)


def skip_test_for_desktop_int_services(driver, lang: str = LANG_RU):
    if not driver.is_mobile and (driver.is_int_service or lang not in KUBR_LANG):
        pytest.skip('На не-КУБР сервисах отсутствует гард')
