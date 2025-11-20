import json
import os

import allure
import requests

from utilities.common.decrypt import encrypt_string
from data.accounts.base_accounts_data import YandexAccount
from utilities.login.auth_exception import AuthNoCookiesException
from data.accounts.tus2_const import PassportEnv, AccountType
from data.infra_const import TUS2_ENDPOINT, UA_POSTFIX, TUS_CONSUMER
from utilities.common.utils import get_yandex_internal_certificate_path, error_with_attach

"""
Документация: https://docs.yandex-team.ru/tus/pages/apiv2
Спека: https://proxy.sandbox.yandex-team.ru/last/YANDEX_PASSPORT_TUS_APIV2_PAGES/index.html

Как добавить TUS2 токен локально:
1. Получить личный токен с помощью https://oauth.yandex-team.ru/authorize?response_type=token&client_id=9052de6e4cf142039a7ee44ac03e4614
2. Добавьте TUS2 токен в переменную окружения TUS_TOKEN, например, export TUS_TOKEN=<token>
   Варианты в IDE:
    В PyCharm: File → Settings → Build, Execution, Deployment → Console → Python Console → Environment variables
    Также можно в PyCharm добавить в конфигурацию запускаемого теста, пример: https://nda.ya.ru/t/38cv3bTn7GJAXL
    В VS Code: добавьте переменные в launch.json или settings.json

Как добавить TUS2 токен для CI запусков:
1. найти a.yaml конфиг нужного CI запуска
2. в блок получаемых секретов secret_environment_variables добавить секрет с - key: TUS_TOKEN
(образец значений найти в текущем a.yaml)
"""


class TUS2APIHelper:
    def __init__(self, passport_env=PassportEnv.TESTING):
        self.tus2_host = TUS2_ENDPOINT
        self.tus2_consumer = TUS_CONSUMER
        self.tus_token = os.environ.get('TUS_TOKEN')
        assert self.tus_token, 'API token for TUS2 is not presented! Add it to CI secret or set up in local env'
        self.session = requests.Session()
        self.internal_cert = get_yandex_internal_certificate_path()
        self.env = passport_env
        self.headers = {
            'Authorization': f'OAuth {self.tus_token}',
            'accept': 'application/json',
            'user-agent': UA_POSTFIX,
        }

    @allure.step('API: получить список аккаунтов в TUS2 консьюмере')
    def get_list_accounts(self):
        """
        Метод для получения списка аккаунтов в зависимости от окружения паспорта passport_env.
        Может быть полезен для дебага при разработке тестов с TUS2 (проверить, что аккаунты ок создаются),
        а также для выборки активных аккаунтов по статусу 'status' (e.g. 'active')
        """

        url = f'{self.tus2_host}/list_accounts/?env={self.env}&tus_consumer={self.tus2_consumer}'
        response = self.session.get(
            url,
            headers=self.headers,
            verify=self.internal_cert,
        )
        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}', response.content
        )
        return response

    @allure.step('API: получить аккаунт в TUS2 консьюмере')
    def get_account(self, uid: int):
        """
        Метод для получения данных аккаунта по uid, в зависимости от окружения паспорта passport_env.
        """

        url = f'{self.tus2_host}/get_account/?env={self.env}&tus_consumer={self.tus2_consumer}&uid={uid}'
        response = self.session.get(
            url,
            headers=self.headers,
            verify=self.internal_cert,
        )
        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}', response.content
        )
        return response

    @allure.step('API: создать портальный аккаунт {login}')
    def post_create_account(
        self,
        login: str,
        tus_type=AccountType.TEMPORARY,
        password=None,
        first_name=None,
        last_name=None,
        language=None,
        country=None,
    ):
        """
        Создание портального аккаунта.
        Аккаунты называем с "yndx-" префиксом
        """
        assert login.startswith('yndx-'), 'Login must start with "yndx-"'
        data = {
            'tus_type': tus_type.value,
            'login': login,
            'password': password,
            'firstname': first_name,
            'lastname': last_name,
            'language': language,
            'country': country,
            'tus_consumer': self.tus2_consumer,
            'env': self.env.value,
        }
        json_data = {k: v for k, v in data.items() if v is not None}
        headers = self.headers.copy()
        headers.update({'content-type': 'application/json'})

        response = self.session.post(
            f'{self.tus2_host}/create_account/portal/',
            headers=headers,
            data=json.dumps(json_data),
            verify=self.internal_cert,
        )
        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}.', response.content
        )
        return response

    @allure.step('API: удалить портальный аккаунт {uid}')
    def post_delete_account(self, uid: int):
        """
        Удаление портального аккаунта.
        Обязательно передать uid аккаунта, который хотим удалить
        """
        data = {
            'uid': uid,
            'tus_consumer': self.tus2_consumer,
            'env': self.env.value,
        }
        json_data = {k: v for k, v in data.items() if v is not None}
        headers = self.headers.copy()
        headers.update({'content-type': 'application/json'})

        response = self.session.post(
            f'{self.tus2_host}/delete_account/',
            headers=headers,
            data=json.dumps(json_data),
            verify=self.internal_cert,
        )
        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}.', response.content
        )
        return response

    @allure.step('API: получение СМС-кода для номера {phone}')
    def get_sms_code(self, phone: str, track_id: str):
        url = f'{self.tus2_host}/get_phone_code/'
        params = {
            'tus_consumer': self.tus2_consumer,
            'env': self.env.value,
            'phone': phone,
            'track_id': track_id,
        }

        response = self.session.get(url=url, headers=self.headers, params=params, verify=self.internal_cert)
        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}', response.content
        )
        return response.json()['code']

    @allure.step('API: получение авторизационных куки')
    def get_session_id_cookie(self, uid: int, host: str) -> list[str]:
        url = f'{self.tus2_host}/create_session/'
        params = {
            'tus_consumer': self.tus2_consumer,
            'env': self.env.value,
            'uid': uid,
            'host': host,
        }
        response = self.session.post(url=url, headers=self.headers, json=params, verify=self.internal_cert)
        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}', response.content
        )
        cookies_list = response.json().get('cookies')
        if not cookies_list:
            raise AuthNoCookiesException('Не получили авторизационные куки!')
        return cookies_list

    @allure.step('Создаем аккаунт')
    def create_one_day_account(self, login: str) -> YandexAccount:
        response = self.post_create_account(login=login)
        user = response.json()
        password = encrypt_string(user['account']['password'])
        uid = int(user['account']['uid'])
        return YandexAccount(login=login, password=password, _uid=uid, is_tus2=True, env=self.env)
