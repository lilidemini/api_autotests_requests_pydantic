import os
import platform
from dataclasses import dataclass

from selenium import webdriver

from data.infra_const import (
    DEFAULT_SELENOID_TIMEOUT,
    ADBLOCK_CRX_PATH,
    SURFWAX_ENDPOINT,
    UA_POSTFIX,
    USA_PROXY_PORT,
    RUSSIA_PROXY_PORT,
    FRANCE_PROXY_PORT,
    ITALY_PROXY_PORT,
)
from data.name_const import TestNameSettings
from utilities.infra.device_settings import get_device_settings
from utilities.infra.proxy_auth_plugin import get_auth_plugin
from utilities.infra.webdrivers import (
    GamesWebDriver,
    GamesWebDriverRemote,
    RemoteConnection,
)


@dataclass
class BrowserSettings:
    browser: str = 'chrome'
    local: bool = False
    mobile: bool = False
    sw_oauth: str = None
    headless: bool = False
    disable_js: bool = False
    test_name: str = None
    enable_video: bool = False
    adblock: bool = False
    animals_proxy_port: int or str = None
    tvm_secret: str = None
    animals_tvm_ticket: str = None
    request_id: str = None  # для дебага SW
    browser_lang: str = None


def create_browser(settings: BrowserSettings):
    options = get_options(settings)

    if settings.animals_proxy_port:
        from utilities.infra.animals_proxy import get_animals_auth_ticket

        if TestNameSettings.USA_ONLY in settings.test_name:
            settings.animals_proxy_port = USA_PROXY_PORT
        elif TestNameSettings.RU_ONLY in settings.test_name:
            settings.animals_proxy_port = RUSSIA_PROXY_PORT
        elif TestNameSettings.GDPR in settings.test_name:
            settings.animals_proxy_port = FRANCE_PROXY_PORT
        elif TestNameSettings.EU_ONLY in settings.test_name:
            # EU и GDPR разведены для более ровного распределения нагрузки
            settings.animals_proxy_port = ITALY_PROXY_PORT
        options.add_extension(get_auth_plugin(settings.animals_proxy_port, get_animals_auth_ticket(settings)))

    if settings.local:
        os.environ['WDM_LOCAL'] = '1'
        browser = GamesWebDriver(
            options=options,
            keep_alive=True,
            test_name=settings.test_name,
        )
    else:
        browser = GamesWebDriverRemote(
            command_executor=RemoteConnection(
                SURFWAX_ENDPOINT, oauth_token=settings.sw_oauth, resolve_ip=False, request_id=settings.request_id
            ),
            options=options,
            test_name=settings.test_name,
        )

    return browser


def get_browser_data(browser_name='chrome'):
    match browser_name:
        case 'chrome':
            return {
                'browserName': 'chrome',
                'browserVersion': '136.0',
            }
        case 'local_chrome':
            # обновляем версию вместе с основным chrome
            # после установки вебдрайвера в локальном дебаге смотрим версию в странице chrome://settings/help
            return {
                'browserName': 'chrome',
                'browserVersion': '136.0.7103.113',
            }
        case 'old_chrome':
            return {
                'browserName': 'chrome',
                'browserVersion': '91.0',
            }
        case 'yabro':
            return {
                'browserName': 'chrome',
                'browserVersion': '24.1.1.940',
            }
        case 'edge':
            return {
                'browserName': 'MicrosoftEdge',
                'browserVersion': '124.0',
            }
        case _:
            raise Exception(f'Unknown browser passed in params: {browser_name}')


def add_capabilities(settings: BrowserSettings, options):
    selenoid_options = {
        'sessionTimeout': f'{DEFAULT_SELENOID_TIMEOUT}s',
        'enableVideo': settings.enable_video,
    }
    if settings.browser == 'chrome':
        selenoid_options.update({'env': ['QUIET=1']})
    options.set_capability('goog:loggingPrefs', {'performance': 'ALL', 'browser': 'ALL'})
    options.set_capability('acceptInsecureCerts', True if settings.browser != 'chrome' else False)
    options.set_capability('pageLoadStrategy', 'eager')
    if settings.browser == 'edge':
        options.set_capability('ms:loggingPrefs', {'performance': 'ALL', 'browser': 'ALL'})

    if (
        'balance_refill_modal' in settings.test_name and 'ru' in settings.test_name
    ) or 'feedback' in settings.test_name:
        # TRUSTSUP-705810, HYPERENV-676, feedback modal also has issues with renderer
        options.set_capability('pageLoadStrategy', 'none')

    if settings.local:
        return options
    options.set_capability('selenoid:options', selenoid_options)
    return options


def get_options(settings: BrowserSettings):
    if settings.browser == 'edge':
        options = webdriver.EdgeOptions()
    else:
        options = webdriver.ChromeOptions()

    options.add_argument('--ignore-certificate-errors')
    options.add_argument('--disable-site-isolation-trials')
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument('--disable-blink-features=AutomationControlled')

    options.browser_version = (
        get_browser_data(browser_name='local_chrome').get('browserVersion')
        if settings.local
        else get_browser_data(browser_name=settings.browser).get('browserVersion', None)
    )
    options.add_argument(
        f'user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{options.browser_version} Safari/537.36 {UA_POSTFIX}'
    )

    if not settings.animals_proxy_port:
        # GAMESAUTOMATION-1023 - пробуем добавить геолокацию для браузера (для решения проблемы межнара в РФ сети)
        if 'prefs' not in options.experimental_options:
            options.add_experimental_option('prefs', {})
        prefs = options.experimental_options['prefs']
        prefs['default_content_setting_values.geolocation'] = 1
        prefs['geolocation.default_content_setting'] = 1

    if settings.disable_js:
        if 'prefs' not in options.experimental_options:
            options.add_experimental_option('prefs', {})
        prefs = options.experimental_options['prefs']
        prefs['profile.managed_default_content_settings.javascript'] = 2

    if settings.browser_lang:
        if 'prefs' not in options.experimental_options:
            options.add_experimental_option('prefs', {})
        prefs = options.experimental_options['prefs']
        prefs['intl.accept_languages'] = settings.browser_lang

    if settings.headless:
        options.add_argument('--headless=new')

    if settings.adblock:
        options.add_extension(ADBLOCK_CRX_PATH)

    if settings.mobile:
        mobile_emulation = get_device_settings(settings.test_name)
        # Add the mobile emulation to the chrome options variable
        options.add_experimental_option('mobileEmulation', mobile_emulation)
        options.add_experimental_option('excludeSwitches', ['enable-automation'])

    if settings.local and platform.system() == 'Darwin':
        options.binary_location = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

    if 'distribution' in settings.test_name:
        # Для тестов дистрибуции, чтобы не блокировались third party куки (например, yexp)
        options.add_argument('--disable-features=TrackingProtection3pcd')

    full_options = add_capabilities(settings, options)
    return full_options
