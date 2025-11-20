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


pytest_plugins = [
'utilities.fixtures',
]


logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

handler = logging.StreamHandler(sys.stdout)
handler.setLevel(logging.DEBUG)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.propagate = True

# URL по умолчанию
DEFAULT_APP_URL = "https://s3.mdst.yandex.net/games-misc/tests/games_default-24.100.2950-241002950-yandex-staging.apk"

# Токен авторизации
oauth_token = os.environ.get('SWTOKEN')  # Убедись, что переменная окружения установлена

executor_url = "https://sw.yandex-team.ru:443/wd/v1/quotas/games"


def pytest_addoption(parser):
    parser.addoption(
        "--apk-path",
        action="store",
        default=None,
        help="Path to .apk file (local path or URL)"
    )


@pytest.fixture(scope="session")
def apk_path(request):
    value = request.config.getoption("--apk-path")
    if value:
        logger.info(f'Using APK from CLI: {value}')
    else:
        logger.info(f'No APK path provided. Using default: {DEFAULT_APP_URL}')
    return value or DEFAULT_APP_URL


@pytest.fixture(scope='function')
def driver(apk_path):
    capabilities = {
        "adbExecTimeout": 30000,
        "appium:app": apk_path,
        "appium:appPackage": "ru.yandex.games",
        "appium:autoGrantPermissions": "true",
        "appium:appActivity": ".MainActivity",
        "appium:deviceName": "android-phone",
        "appium:automationName": "UiAutomator2",
        "appium:newCommandTimeout": "180",
        "appium:platformVersion": "10",
        "browserVersion": "10-appium-2",
        "appium:uiautomator2ServerLaunchTimeout": 60000,
        "platformName": "Android",
        "selenoid:options": {"enableVideo": True},
        "appium:adbExecTimeout": 60000,
    }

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


class OAuthClientConfig(ClientConfig):
    def get_auth_header(self) -> dict:
        return {
            'x-request-id': str(uuid.uuid4()),
            'Authorization': f'OAuth {self.token}',
            "Content-Type": "application/json",
        }
