import time
import allure
import os
from retry import retry
from selenium import webdriver
from selenium.common import TimeoutException

from pages.base_pages import BasePage
from data.infra_const import UA_POSTFIX, COOKIE_FOR_ANTIROBOT, FCCDCF, FCNEC
from data.services_config_data import ServiceNames, services
from locators.external_elements_locators import UtilityLocators
from locators.international_common_locators import InternationalCommonPageLocators
from utilities.infra.device_settings import set_device_orientation, set_device_geolocation
from selenium.common.exceptions import WebDriverException, InvalidSessionIdException


class RemoteConnection(webdriver.remote.remote_connection.RemoteConnection):
    def __init__(self, remote_server_addr, oauth_token, keep_alive=False, resolve_ip=True, request_id=None):
        super(RemoteConnection, self).__init__(remote_server_addr, keep_alive, resolve_ip)

        self.oauth_token = oauth_token
        self.request_id = request_id

    def get_remote_connection_headers(self, parsed_url, keep_alive=False):
        headers = super(RemoteConnection, self).get_remote_connection_headers(parsed_url, keep_alive)
        headers.update({'Authorization': 'OAuth {}'.format(self.oauth_token)})
        headers.update({'x-request-id': self.request_id})
        return headers


class GamesWebDriverRemote(webdriver.Remote):
    """Общий класс драйвера, содержит все основные методы драйвера"""

    def __init__(self, test_name=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.launch_tests_errors = None
        self.retry_launch_on_error_times = 6
        self.add_autotests_user_agent_postfix(UA_POSTFIX)
        self.retry_flag = False
        self.last_retry = False
        self.is_proxy_run = False  # признак того, что тест запущен с международной прокси
        if test_name:
            self.test_name = test_name
            self.ua_postfix = 'Development Testing TEST:' + self.test_name
            self.add_autotests_user_agent_postfix(self.ua_postfix)
        print(self.execute_script('return navigator.userAgent;'))

    def add_autotests_user_agent_postfix(self, postfix):
        current_ua = self.execute_script('return navigator.userAgent;')
        if postfix not in current_ua:
            self.send('Network.setUserAgentOverride', {'userAgent': str(current_ua) + ' ' + postfix})

    def send(self, cmd, params=None):
        import json

        if not params:
            params = {}
        resource = '/session/%s/chromium/send_command_and_get_result' % self.session_id
        url = self.command_executor._url + resource
        body = json.dumps({'cmd': cmd, 'params': params})
        response = self.command_executor._request('POST', url, body)
        return response.get('value')

    def find_launch_errors(self):
        return self.find_elements(*UtilityLocators.LAUNCH_ERRORS)

    def find_gdpr_consent(self):
        return self.find_elements(*InternationalCommonPageLocators.GOOGLE_GDPR_CONSENT_BUTTON)

    def _push_cookie(self, domain: str, name: str, value: str):
        self.send(
            'Network.setCookie',
            {'domain': domain, 'name': name, 'value': value, 'path': '/', 'sameSite': 'None', 'secure': True},
        )

    def push_crowdtest_auth_cookie(self, auth_token, stand_prefix='', games_service=ServiceNames.YANDEX):
        crowdtesting_tlds = services[games_service].crowd_tld_list
        service_prefix = 'games.' if games_service in [ServiceNames.YANDEX, ServiceNames.YANGO] else ''
        for tld in crowdtesting_tlds:
            self._push_cookie(
                domain=f'{stand_prefix}crowdtest.{service_prefix}{games_service}.{tld}',
                name='webauth_oauth_token',
                value=auth_token,
            )

    def push_gdpr_cookies(self, int_tld):
        self._push_cookie(
            domain=self.service_config.cookie_domains[int_tld],
            name='FCCDCF',
            value=os.environ.get('GDPR_FCCDCF', FCCDCF),
        )
        self._push_cookie(
            domain=self.service_config.cookie_domains[int_tld],
            name='FCNEC',
            value=os.environ.get('GDPR_FCNEC', FCNEC),
        )

    def get(self, url):
        try:
            super(GamesWebDriverRemote, self).get(url)
        except TimeoutException as te:
            te.stacktrace = None  # избавляемся от большого стектрейса
            render_error = 'Timed out receiving message from renderer'
            if render_error in te.msg:
                te.msg = f'Не дождались окончания рендеринга страницы ({render_error})'
            raise te

        if 'mobile' in self.test_name:
            set_device_orientation(self)

        if not self.is_proxy_run:
            # GAMESAUTOMATION-1023 - пробуем добавить геолокацию для браузера (для решения проблемы межнара в РФ сети)
            set_device_geolocation(self)

        self.launch_tests_errors = None
        launch_tests_errors = self.find_launch_errors()
        if launch_tests_errors:
            while launch_tests_errors and self.retry_launch_on_error_times > 0:
                self.retry_launch_on_error_times -= 1
                error = str(launch_tests_errors[0].text)
                safe_add_allure_data_text(error, header='EXTERNAL LAUNCH ERROR')
                time.sleep((6 - self.retry_launch_on_error_times) ** 2)
                self.get(url)
                launch_tests_errors = self.find_launch_errors()

    def refresh(self):
        super(GamesWebDriverRemote, self).refresh()
        if 'mobile' in self.test_name:
            set_device_orientation(self)

    def quit(self):
        if self.last_retry:
            try:
                if 'metrika' in self.test_name or '_ad' in self.test_name:
                    # decided to add Performance logs only for metrika and ad tests (GAMESAUTOMATION-630)
                    safe_add_allure_data_text(str(self.get_log('performance')), header='Performance Logs')
                    safe_add_allure_data_text(str(self.get_log('browser')), header='Browser Logs')
                else:
                    safe_add_severe_logs(self.get_log('browser'), 'Browser Logs')
            except Exception as ex:
                allure.attach(
                    str(ex), 'Driver was closed before debug data could be collected', allure.attachment_type.TEXT
                )
        try:
            super(GamesWebDriverRemote, self).quit()
        except (InvalidSessionIdException, WebDriverException) as error:
            print(f'Сессия умерла в процессе закрытия: {error}')

    def _post_selenium(self, url: str, data: dict, disable_antirobot=False):
        input_template = '{k} <input type="text" name="{k}" id="{k}" value="{v}" hidden><BR>\n'
        inputs = ''
        if data:
            for k, v in data.items():
                inputs += input_template.format(k=k, v=v)
        html = f'<html><body>\n<form action="{url.replace("#", "%23")}" method="post" id="formid">\n{inputs}<input type="submit" id="inputbox">\n</form></body></html>'
        self.get(f'data:text/html;charset=utf-8,{html}')
        page = BasePage(self)
        if disable_antirobot:
            self._push_cookie(domain='.passport.yandex.com', name='cookie-for-antirobot', value=COOKIE_FOR_ANTIROBOT)
        page.get_present_element(UtilityLocators.INPUT_BUTTON).click()

    def _get_selenium(self, url: str):
        html = f'<html><body>\n<form action="{url.replace("#", "%23")}" method="get" id="formid"><input type="submit" id="inputbox">\n</form></body></html>'
        self.get(f'data:text/html;charset=utf-8,{html}')
        page = BasePage(self)
        page.get_present_element(UtilityLocators.INPUT_BUTTON).click()

    def get_response_body_by_request_id(self, request_id):
        return self.send('Network.getResponseBody', {'requestId': request_id})

    @retry(ValueError, tries=3, delay=0.1, logger=None)
    def get_cookie_value(self, cookie_name, field_name='value'):
        if cookie := self.get_cookie(cookie_name):
            if cookie_value := cookie.get(field_name):
                return cookie_value
            else:
                raise ValueError(f'Для куки "{cookie_name}" не смогли получить значение поля "{field_name}"')
        else:
            raise ValueError(f'Не смогли получить куку "{cookie_name}"')


class GamesWebDriver(GamesWebDriverRemote, webdriver.Chrome):
    """Класс драйвера для локального запуска, содержит только уникальные методы для локального Chrome"""

    def __init__(self, test_name=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.launch_tests_errors = None
        self.retry_launch_on_error_times = 6
        self.add_autotests_user_agent_postfix(UA_POSTFIX)
        self.is_proxy_run = False  # признак того, что тест запущен с международной прокси
        if test_name:
            self.test_name = test_name
            self.ua_postfix = 'Development Testing TEST:' + self.test_name
            self.add_autotests_user_agent_postfix(self.ua_postfix)

    def add_autotests_user_agent_postfix(self, postfix):
        current_ua = self.execute_script('return navigator.userAgent;')
        if postfix not in current_ua:
            self.execute_cdp_cmd('Network.setUserAgentOverride', {'userAgent': str(current_ua) + ' ' + postfix})

    def send(self, cmd, params=None):
        import json

        if not params:
            params = {}
        resource = '/session/%s/chromium/send_command_and_get_result' % self.session_id
        url = self.command_executor._url + resource
        body = json.dumps({'cmd': cmd, 'params': params})
        response = self.command_executor._request('POST', url, body)
        return response.get('value')

    def _push_cookie(self, domain: str, name: str, value: str):
        self.execute_cdp_cmd(
            'Network.setCookie',
            {'domain': domain, 'name': name, 'value': value, 'path': '/', 'sameSite': 'None', 'secure': True},
        )

    def quit(self):
        if hasattr(self, 'retry_flag') and self.retry_flag:
            try:
                safe_add_allure_data_text(str(self.get_log('performance')), header='Performance Logs')
                safe_add_severe_logs(self.get_log('browser'), 'Browser Logs')
            except Exception as ex:
                allure.attach(
                    str(ex), 'Driver was closed before debug data could be collected', allure.attachment_type.TEXT
                )
        super(GamesWebDriver, self).quit()

    def get_response_body_by_request_id(self, request_id):
        try:
            response = self.execute_cdp_cmd('Network.getResponseBody', {'requestId': request_id})
        except WebDriverException:
            # ловим ошибки локального драйвера при попытке получить некоторые реквесты
            response = str()
        return response


def safe_add_allure_data_text(data: str, header='ATTACHED_DATA'):
    try:
        import allure
    except ImportError:
        return False
    allure.attach(data, header, allure.attachment_type.TEXT)


def safe_add_severe_logs(logs: list[dict], filename: str):
    filtered = list(filter(lambda log: log.get('level') == 'SEVERE', logs))
    safe_add_allure_data_text(str(filtered), header=filename)
