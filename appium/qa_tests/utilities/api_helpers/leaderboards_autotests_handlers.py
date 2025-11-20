import allure
import requests

from data.infra_const import UA_POSTFIX
from utilities.common.utils import error_with_attach


class LeaderboardsAutotestsAPIHelper:
    def __init__(self, config):
        self._config = config
        self._token = config.API_TOKEN if self._config.ENV == 'prestable' else config.API_TOKEN_TESTING
        self._headers = {'Authorization': f'token {self._token}', 'User-Agent': UA_POSTFIX}
        assert self._token, 'API token for autotests not presented!'

    def _build_url(self, place: str):
        env = 'prestable' if self._config.ENV == 'prestable' else 'test'
        return f'http://admin-api.games-{env}.yandex.net/api/v2/admin/autotests/{place}'

    @allure.step('API: получение table_id лидерборда из ответа')
    def get_table_id(self, response):
        table_id = None
        response_json = response.json()
        for data_elem in response_json['data']:
            if data_elem['default']:
                table_id = data_elem['id']
        assert table_id is not None, 'В ответе отсутствует default:true вместе с id'
        return table_id

    @allure.step('API: получение лидерборда игры {app_id}')
    def get_leaderboards(self, app_id: int = None):
        assert app_id, 'Отсутствует app_id параметр'
        params = {'app-id': app_id}
        response = requests.get(url=self._build_url('leaderboards'), headers=self._headers, params=params, verify=False)
        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}', response.content
        )

        table_id = self.get_table_id(response)
        return table_id

    @allure.step('API: добавление счета {score} в лидерборд {table_id}')
    def post_user_leaderboards_score(self, login: str = None, score: int = None, table_id: int = None):
        assert any((login, score, table_id)), 'Отсутствует обязательный ключ: login, score или table_id'
        data = {
            'login': login,
            'score': score,
            'table_id': table_id,
            'domain': self._config.GAMES_SERVICE,
        }
        json = {k: v for k, v in data.items() if v is not None}
        response = requests.post(
            url=self._build_url('user_leaderboards_score'), headers=self._headers, json=json, verify=False
        )
        if response.status_code == 409:
            self.delete_leaderboard_users(table_id=table_id)
            response = requests.post(
                url=self._build_url('user_leaderboards_score'), headers=self._headers, json=json, verify=False
            )
        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}', response.content
        )
        return response

    @allure.step('API: очистка лидерборда {table_id}')
    def delete_leaderboard_users(self, table_id: int = None):
        assert table_id, 'Отсутствует обязательный ключ: table_id'
        json = {'table_id': table_id}
        response = requests.delete(
            url=self._build_url('leaderboard_users'), headers=self._headers, json=json, verify=False
        )
        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}', response.content
        )
        return response
