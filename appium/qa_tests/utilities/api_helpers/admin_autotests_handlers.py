import allure
import requests

from data.infra_const import UA_POSTFIX
from utilities.common.utils import error_with_attach


class AdminAutotestsAPIHelper:
    patch_requests = ('yans', 'activity', 'igames_user', 'user_permissions', 'user_subscriptions', 'homeland')
    post_requests = 'connect_accounts'

    def __init__(self, config):
        self._config = config
        self._token = config.API_TOKEN if config.ENV == 'prestable' else config.API_TOKEN_TESTING
        self._headers = {'Authorization': f'token {self._token}', 'User-Agent': UA_POSTFIX}
        assert self._token, 'API token for autotests not presented!'

    def _build_url(self, place):
        env = 'prestable' if self._config.ENV == 'prestable' else 'test'
        return f'https://admin-api.games-{env}.yandex.net/api/v2/admin/autotests/{place}'

    @allure.step('API: изменение баланса янов')
    def patch_yans_amount(
        self,
        real_balance,
        user_uid=None,
        login=None,
        igames=None,
        pure_bonus_balance=None,
        xsolla_id=None,
        currency='RUB',
    ):
        assert any(
            (user_uid, login, igames, xsolla_id)
        ), 'Need at least one identifier: user_uid, login, igames_uid or xsolla_id'
        data = {
            'real_balance': real_balance,
            'user_uid': user_uid,
            'login': login,
            'igames': igames,
            'pure_bonus_balance': pure_bonus_balance,
            'xsolla_id': xsolla_id,
            'domain': self._config.service_config.domain_path,
            'currency': currency,
        }
        json = {k: v for k, v in data.items() if v is not None}
        req = self._build_request('yans', json=json)
        assert req.ok, error_with_attach(f'Получили неожиданный ответ от API с кодом {req.status_code}', req.content)
        return req

    @allure.step('API: создание пользователя igames_user')
    def create_user_in_igames_user(self, homeland=None, igames=None):
        user_id = '1'
        assert all((homeland, igames)), 'Отсутствует обязательный ключ: homeland или igames'
        data = {
            'homeland': homeland,
            'user_id': user_id,
            'igames': igames,
        }
        json = {k: v for k, v in data.items() if v is not None}
        response = requests.post(url=self._build_url('igames_user'), headers=self._headers, json=json, verify=False)
        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}', response.content
        )

    @allure.step('API: выставление пользователю homeland')
    def patch_user_homeland(self, homeland=None, login=None, user_id=None):
        data = {
            'homeland': homeland,
            'login': login,
            'user_id': user_id,
        }
        json = {k: v for k, v in data.items() if v is not None}
        req = self._build_request('homeland', json=json)
        assert req.ok, error_with_attach(f'Получили неожиданный ответ от API с кодом {req.status_code}.', req.content)
        return req

    def _build_request(self, name, json):
        if name in self.patch_requests:
            return requests.patch(url=self._build_url(name), headers=self._headers, json=json, verify=False)
        elif name in self.post_requests:
            pass
        elif 'apps' in name:
            pass
        else:
            raise Exception('Unknown request path!')

    @allure.step('API: изменение статусов черновика')
    def change_moderation_status_for_draft(self, status, moderation_step):
        draft_url = '/apps/96909/draft'
        admin_account_puid = 4023331026
        headers = {
            'X-Passport-Uid': str(admin_account_puid),
            'Content-Type': 'application/json',
        }
        data = {
            'status': status,
        }
        response = requests.patch(url=self._build_url(f'{draft_url}'), headers=headers, json=data, verify=False)
        assert response.ok, error_with_attach(
            f'Ошибка на шаге модерации: "{moderation_step}", с кодом {response.status_code}', response.content
        )
