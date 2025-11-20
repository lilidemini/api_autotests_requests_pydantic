import logging
import os
import sys
import uuid

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.appium_connection import AppiumConnection
from selenium.common import SessionNotCreatedException
from selenium.webdriver.remote.client_config import ClientConfig

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

handler = logging.StreamHandler(sys.stdout)
handler.setLevel(logging.DEBUG)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.propagate = True

capabilities = {
    "appium:browserName": "chrome",
    "appium:deviceName": "android-phone",
    "appium:automationName": "UiAutomator2",
    "appium:newCommandTimeout": "180",
    "appium:platformVersion": "10",
    "browserVersion": "10-appium-2",
    "platformName": "Android",
    "selenoid:options": {"enableVideo": True},
}
executor_url = "https://sw.yandex-team.ru:443/wd/v1/quotas/games"
oauth_token = os.environ.get('SWTOKEN')  # set your env name for sw oauth token


class OAuthClientConfig(ClientConfig):
    def get_auth_header(self) -> dict:
        # default ClientConfig does not have AuthType.OAUTH
        return {
            'x-request-id': str(uuid.uuid4()),
            'Authorization': f'OAuth {self.token}',
            "Content-Type": "application/json",
        }


@pytest.fixture(scope='function')
def driver():
    options = UiAutomator2Options().load_capabilities(capabilities)
    client_config = OAuthClientConfig(
        remote_server_addr=executor_url,
        ignore_certificates=True,
        token=oauth_token,
    )

    command_executor = AppiumConnection(client_config=client_config)

    driver = None
    for retry in range(10):
        try:
            driver = webdriver.webdriver.WebDriver(command_executor=command_executor, options=options)
            logger.info(f'SESSION ID: {driver.session_id}')
            break
        except SessionNotCreatedException as e:
            logger.error(f'Was unable to create session\n{e}')
    if not driver:
        raise SessionNotCreatedException('No driver created')

    yield driver

    driver.quit()
