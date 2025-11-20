import http

import allure
import json
import requests
from urllib.parse import urlencode

from data.infra_const import (
    HEADER_SERVICE_TICKET,
    ANIMALS_PROXY_ENDPOINT,
    TVM_ID,
    ANIMALS_TVM_ID,
)
from utilities.infra.browser_helper import BrowserSettings
from utilities.infra.tvm_client import TvmApiClient
from utilities.common.utils import get_yandex_internal_certificate_path


class AnimalsApiHelper:
    def __init__(self, main_url, proxy_port=4017):
        self.session = requests.Session()
        self.animals_host = ANIMALS_PROXY_ENDPOINT
        self.proxy_port = proxy_port
        self.main_url = main_url
        self.animals_auth_endpoint = 'https://proxy.yandex-team.ru/oauth2/token'
        self.internal_cert = get_yandex_internal_certificate_path()

    @allure.step('API: запрос аутентификации к Animals Proxy')
    def post_animals_auth(self, tvm_ticket, old_token=None):
        if old_token:  # в случае перевыпуска токена
            auth_details = {'type': 'renew', 'token': old_token}
        else:  # получение нового токена
            auth_details = {'type': 'download', 'target': self.main_url}

        data = [
            ('grant_type', 'client_credentials'),
            ('resource', f'http://{self.animals_host}:{self.proxy_port}/'),
            ('authorization_details', json.dumps([auth_details])),
        ]

        response = self.session.post(
            self.animals_auth_endpoint,
            headers={
                'Content-Type': 'application/x-www-form-urlencoded',
                HEADER_SERVICE_TICKET: tvm_ticket,
            },
            data=urlencode(data).encode(),
            verify=self.internal_cert,
        )
        return response

    def get_auth_ticket_with_retries(self, tvm_ticket, old_token=None):
        # официальная документация: https://docs.yandex-team.ru/antimalware-hitrenimals/proxy/animals#korotkozhivushie-tokeny
        while True:
            response = self.post_animals_auth(tvm_ticket, old_token)
            if response.status_code == http.HTTPStatus.BAD_REQUEST:
                msg = response.json()
                if msg['error'] == 'authorization_pending':
                    continue
            # verify success
            response.raise_for_status()
            assert (
                response.ok
            ), f'Получили неожиданный ответ от API с кодом {response.status_code}: "{response.content}"'
            # get access token
            access_token = response.json().get('access_token', None)
            assert access_token, f'Не получили access_token в ответе от POST {self.animals_auth_endpoint}'
            return access_token


def get_tvm_animals_ticket(tvm_secret):
    tvm_client = TvmApiClient({'self': TVM_ID, 'secret': tvm_secret})
    tvm_ticket = tvm_client.get_tickets(ANIMALS_TVM_ID)
    return tvm_ticket


def get_animals_auth_ticket(settings: BrowserSettings):
    if not settings.animals_tvm_ticket:
        settings.animals_tvm_ticket = get_tvm_animals_ticket(settings.tvm_secret)
    animals_ticket = AnimalsApiHelper(
        proxy_port=settings.animals_proxy_port, main_url='https://yandex.com/games/'
    ).get_auth_ticket_with_retries(
        tvm_ticket=settings.animals_tvm_ticket,
    )
    return animals_ticket
