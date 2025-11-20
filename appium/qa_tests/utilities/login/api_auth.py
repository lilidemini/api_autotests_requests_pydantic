from http.cookies import SimpleCookie
from typing import Literal
from urllib.parse import urlparse

import allure
from retry import retry

from utilities.login.auth_exception import AuthNoCookiesException
from data.accounts.playhop_account_data import XSOLLA_API_CLIENT_IDS
from data.accounts.tus2_const import PassportEnv
from data.accounts.base_accounts_data import YangoAccount, XsollaAccount, YandexAccount
from data.services_config_data import ServiceNames
from utilities.api_helpers.tus2_helper import TUS2APIHelper
from utilities.api_helpers.xsolla_auth_client import XsollaAuthAPIClient


@allure.step('[API] Авторизация через TUS2')
@retry(AuthNoCookiesException, tries=2, delay=2, logger=None)
def auth_api_tus(driver, account: YandexAccount | YangoAccount, custom_tld: str | None = None):
    host = f'.yandex.{custom_tld}' if custom_tld else '.yango.com'

    api_client = TUS2APIHelper(account.env)
    cookies_list = api_client.get_session_id_cookie(uid=account.uid, host=host)

    for string in cookies_list:
        _append_cookie_string(driver, string, host)
    driver.refresh()


@retry(AuthNoCookiesException, tries=2, delay=2, logger=None)
def auth_xsolla_with_api(driver, account: XsollaAccount) -> None:
    current_domain = _parse_base_domain_from_url(driver.current_url, driver.custom_url)
    current_env = _parse_env_from_url_xsolla(current_domain)
    client_id = _get_xsolla_client_id(driver.games_service, current_env)

    api_client = XsollaAuthAPIClient(client_id=client_id, use_cert=current_env != 'production')
    login_url = api_client.get_login_url(current_domain, account.login, account.decrypted_password)
    auth_cookies = api_client.post_auth_request(login_url)

    for cookie in auth_cookies:
        driver.add_cookie(cookie)
    driver.refresh()


def _parse_base_domain_from_url(url: str, custom_url: bool = False) -> str:
    """
    Из URL драйвера парсит базовый домен (без пул-поддомена, но с поддоменом окружения).
    Примеры:
        ``https://pull-xxxxx.games-test.playhop.com/`` -> ``https://games-test.playhop.com/``

        ``https://crowdtest.playhop.com/`` -> ``https://playhop.com/``

    (Примечание: для crowdtest и prod используется одно прод окружение и один client_id в xsolla)

    :param custom_url: Является ли текущий урл pull стендом
    :return: Возвращает строку вида 'https://subdomain.domain.tld/'
    """
    parsed_url = urlparse(url)
    domain = parsed_url.hostname

    if custom_url:
        domain = '.'.join(domain.split('.')[1:])
    if 'crowdtest' in domain:
        domain = '.'.join(domain.split('.')[1:])
    return f'{parsed_url.scheme}://{domain}/'


def _parse_env_from_url_xsolla(url: str) -> Literal['test', 'prestable', 'production']:
    """
    Парсит текущий URL и возвращает используемое окружение.
    Нужно потому, что в driver не записывается значение games_env.
    (Примечание: для crowdtest и prod используется одно прод окружение и один client_id в xsolla)

    :param url: URL, из которого необходимо распарсить окружение
    :return: Возвращает окружение по URL из возмодных значений 'test', 'prestable', 'production'
    """
    if 'games-test' in url:
        return 'test'
    elif 'games-prestable' in url:
        return 'prestable'
    else:
        return 'production'  # crowd and prod refer to the same value


def parse_env_from_url_passport(url: str) -> PassportEnv:
    """
    Парсит текущий URL и возвращает используемое окружение.
    Нужно потому, что в driver не записывается значение games_env.

    :param url: URL, из которого необходимо распарсить окружение
    :return: Возвращает окружение по URL из возмодных значений PassportEnv
    """
    if '-test' in url or '-prestable' in url:
        return PassportEnv.TESTING
    else:
        return PassportEnv.PRODUCTION  # crowd and prod refer to the same value


def _get_xsolla_client_id(games_service: ServiceNames, games_env: Literal['test', 'prestable', 'production']) -> str:
    return XSOLLA_API_CLIENT_IDS[games_service][games_env]


def _append_cookie_string(driver, cookie_str, host_name):
    if f'Domain={host_name};' in cookie_str:
        # добавляем только куки с доменом .yango.com / yandex.tld (не .passport)
        cookies = SimpleCookie()
        cookies.load(cookie_str)

        for key, morsel in cookies.items():
            driver.add_cookie(
                {
                    'name': key,
                    'value': morsel.value,
                    'domain': morsel.get('domain', ''),
                    'path': morsel.get('path', '/'),
                    'secure': 'secure' in morsel,
                    'httpOnly': 'httponly' in morsel,
                }
            )
