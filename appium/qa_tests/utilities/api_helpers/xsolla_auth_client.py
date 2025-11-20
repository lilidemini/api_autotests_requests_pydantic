import allure
import requests

from utilities.common.utils import get_yandex_internal_certificate_path, error_with_attach
from utilities.login.auth_exception import AuthNoCookiesException


class XsollaAuthAPIClient:
    def __init__(self, client_id: str, use_cert: bool = False):
        self.api_url = 'https://login.xsolla.com/api'
        self.session = requests.Session()
        self.client_id = client_id
        self.internal_cert = get_yandex_internal_certificate_path()
        self.use_cert = use_cert

    def get_login_url(self, base_domain: str, login: str, password: str) -> str:
        """
        Запрос GET в API xsolla для авторизации пользователя с указанными значениями login-password.
        Корректный ответ возвращает JSON с полем login_url, где записан URL для завершения авторизации на сервисе base_domain.

        :param base_domain: Базовый домен сервиса, где требуется авторизация (без crowdtest и pull поддоменов)
        :param login: Логин пользователя на данном сервисе client_id в xsolla
        :param password: Пароль пользователя на данном сервисе client_id в xsolla
        :return: Возвращает ссылку login_url
        """
        query_params = {
            'client_id': self.client_id,
            'scope': 'offline',
            'state': 'undefined',
            'redirect_uri': f'{base_domain}auth/xsolla',
            'response_type': 'code',
        }
        json = {'username': login, 'password': password}

        login_url_response = self.session.post(url=f'{self.api_url}/oauth2/login', params=query_params, json=json)
        assert login_url_response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {login_url_response.status_code}',
            login_url_response.content,
            query_params,
        )
        login_url = login_url_response.json().get('login_url')
        assert login_url, error_with_attach(
            'Ошибка получения авторизационных данных xsolla (отсутствует login_url)', login_url_response.content
        )

        return login_url

    @allure.step('[API] Получение авторизационных кук xsolla')
    def post_auth_request(self, login_url: str) -> list[dict]:
        """
        Запрос POST для завершения авторизации на сервисе.
        Корректный ответ содержит авторизационные куки 'oauth_access_token', 'oauth_refresh_token', 'oauth_token_exp', 'xsolla_login'.

        :param login_url: Ссылка для завершения авторизации на сервисе
        :return: Список со значениями авторизационных куки для дальнейшего использования
        """
        auth_cookies_names = ['oauth_access_token', 'oauth_refresh_token', 'oauth_token_exp', 'xsolla_login']

        auth_response = requests.get(login_url, verify=self.internal_cert if self.use_cert else True)
        assert auth_response.ok, f'Получили неожиданный ответ от API с кодом {auth_response.status_code}'

        auth_cookies = []
        for cookie in auth_response.cookies:
            if cookie.name in auth_cookies_names:
                # so that we add only auth-specific cookies without rewriting anything essential
                cookie_dict = {
                    'name': cookie.name,
                    'value': cookie.value,
                    'path': cookie.path,
                    'domain': cookie.domain,
                    'secure': cookie.secure,
                }
                if cookie._rest.get('SameSite'):
                    # if field 'SameSite' is present in cookie then save its value
                    cookie_dict['sameSite'] = cookie._rest.get('SameSite')
                auth_cookies.append(cookie_dict)

        if len(auth_cookies) != len(auth_cookies_names):
            raise AuthNoCookiesException(
                error_with_attach(
                    f'Список авторизационных куки должен содержать {len(auth_cookies_names)} ожидаемых значений!',
                    auth_cookies,
                    auth_cookies_names,
                )
            )

        return auth_cookies
