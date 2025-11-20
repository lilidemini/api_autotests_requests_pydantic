import allure
import json
import requests
import time
from retry import retry

from data.services_config_data import services
from utilities.common.utils import get_yandex_internal_certificate_path, error_with_attach


class APIHelper:
    def __init__(self, config):
        self.config = config
        self.raw_host = config.MAIN_URL.split('/')[2]  # url without https and /games/
        self.session = requests.Session()
        self.internal_cert = get_yandex_internal_certificate_path()
        self.use_cert = False

    @allure.step('API: запрос к SDK player private-info (выставить ожидаемые настройки гарда)')
    def post_sdk_v1_player_private_info(self, cookies: dict, game_id, guard=False, lang='ru', custom_tld='ru'):
        """
        Метод для установки ожидаемого значения гарда (для его рендеринга на SSR)
        """
        games_service = self.config.GAMES_SERVICE
        service_config = services[games_service]
        if lang != 'ru':
            custom_tld = service_config.main_international_tld
            self.raw_host = self.config.MAIN_URL_COM.split('/')[2]  # url without https and /games/
        if 'games-test' in self.raw_host:  # для пулл реквестов отправляем запрос на тест среду
            self.raw_host = f'games-test.{games_service}.{custom_tld}'
            self.use_cert = True
        elif 'games-prestable' in self.raw_host:
            self.use_cert = True
        elif 'crowdtest' in self.raw_host:  # сюда попадет крауд
            self.raw_host = f'{games_service}.{custom_tld}'

        url = f'https://games.{self.raw_host}/api/sdk/v1/player/private-info/'
        data = {
            'avatar': 'allow',
            'publicName': 'allow',
            'guard': guard,
        }

        postfix = service_config.domain_postfix
        response = self.session.post(
            url,
            headers={
                'Origin': f'https://{self.raw_host}',
                'Referer': f'https://{games_service}.{custom_tld}/{postfix}{service_config.paths.app}/{game_id}',
            },
            cookies=cookies,
            data=json.dumps(data),
            verify=self.internal_cert if self.use_cert else None,
        )
        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}', response.content
        )

    @retry(AssertionError, tries=3, delay=2, jitter=1)  # на случай флаков API экспериментов
    def get_experiment_cookie_value(self, experiments, domain='yandex.ru'):
        """
        Метод для получения куки с экспериментами (выполняется в начале браузерной сессии и подставляется в драйвер)
        """
        ts = int(time.time()) + 600000
        yexp_cookie = None

        response = self.session.post(
            f'https://{domain}/ecoo/sign?test-id={experiments}&ts={ts}&as_cookie=1',
        )

        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}', response.content
        )
        set_cookie = response.headers.get('Set-Cookie', None)
        list_cookie_values = set_cookie.split(';')
        for key_value in list_cookie_values:
            key, value = key_value.split('=')
            if key == 'yexp':
                yexp_cookie = value
                break

        assert yexp_cookie, 'Не получили значение "yexp"'
        return yexp_cookie

    @allure.step('API: отправка GET запроса SSE')
    def get_sse_stream_result_by_url(self, driver, url):
        results = []
        if 'games-test' in url or 'prestable' in url:  # отправляем запрос на тест среду
            self.use_cert = True

        response = self.session.get(
            url=url,
            verify=self.internal_cert if self.use_cert else None,
            headers={
                'Referer': driver.current_url,
                'Accept': 'text/event-stream',
                'User-Agent': driver.execute_script('return navigator.userAgent;'),
            },
            stream=True,
        )

        # Ответ получаем кусками (stream)
        for chunk in response.iter_lines(chunk_size=1024):
            if not results:
                results.append(chunk.decode('utf-8'))
            else:
                self.session.close()
                break

        assert 'data' in results[0], f'Не получили data данных от GET запроса {url}'
        sse_result = json.loads(results[0].replace('data: ', ''))  # из строки в словарь без первичного data
        return sse_result

    def prepare_admin_application(self, csrf_token, auth_cookies):
        handler = self.config.ADMIN_URL + 'api/application'

        response = self.session.post(
            url=handler,
            verify=self.internal_cert,
            headers={
                'Content-Type': 'application/json;charset=UTF-8',
                'Accept': 'application/json, text/plain, */*',
                'x-csrf-token': csrf_token,
            },
            data=json.dumps({'app-type': 'html5-game'}),
            cookies=auth_cookies,
        )

        if not response.ok:
            print(
                f'Got API error while creating applications with {handler}: '
                f'API code {response.status_code}, response content: "{response.content}"'
            )
        else:
            print(f'API request {handler} executed ok')
        return response.ok

    @allure.step('API: получение информации об игре по id')
    def get_game_info(self, game_id, url=None):
        handle = 'api/catalogue/v2/get_game/'

        if 'games-test' in url or 'prestable' in url:
            self.use_cert = True
            url = f'https://api.games-test.yandex.net/{handle}'
        else:
            url = f'https://games.yandex.ru/games/{handle}'

        response = self.session.post(
            url=url,
            verify=self.internal_cert if self.use_cert else None,
            headers={
                'Content-Type': 'application/json;charset=UTF-8',
            },
            data=json.dumps({'appID': game_id, 'format': 'long'}),
        )
        assert response.ok, error_with_attach(
            f'Получили неожиданный ответ от API с кодом {response.status_code}', response.content
        )
        return json.loads(response.text)
