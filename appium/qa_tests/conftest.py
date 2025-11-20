import atexit
import os
import time
import traceback
import uuid
from pathlib import Path


import allure
import pytest
from _pytest.runner import runtestprotocol
from selenium.common.exceptions import WebDriverException
from xdist.scheduler import LoadGroupScheduling

from data.accounts.base_accounts_data import BaseAccount
from data.accounts.tus2_const import PassportEnv
from data.adv_data import ANTI_HITCOST_EXP
from data.service_paths import PathKeys
from data.name_const import TestNameSettings
from utilities.admin_methods.prepare_data import admin_tests_prepare_data
from data.infra_const import (
    PAGE_LOAD_TIMEOUT,
    COOKIE_FOR_ANTIROBOT,
    DEFAULT_EXP,
    FAILURE_FILE,
)
from data.services_config_data import services, ServiceNames
from pages.staff_pages import StaffPage
from utilities.common.service_configuration import change_tld_paths_configuration
from utilities.infra.animals_proxy import get_tvm_animals_ticket
from utilities.infra.browser_helper import BrowserSettings, create_browser, get_browser_data
from utilities.infra.config_data import Config
from utilities.infra.crowd_helpers import get_crowd_stand_urls, get_crowd_prefix
from utilities.infra.device_settings import set_device_orientation
from utilities.infra.experiment_helper import add_experiment_to_games_exp_list, apply_experiments
from utilities.infra.report_helper import get_version
from utilities.infra.session_hooks_helpers import (
    XDistHooks,
    ServerStatusDB,
    ClientStatusDB,
    StatusDB,
    show_rerun,
    _remove_cached_results_from_failed_fixtures,
    _remove_failed_setup_state_from_session,
    _should_not_rerun,
    get_reruns_delay,
    check_options,
    is_master,
    get_reruns_count,
    works_with_current_xdist,
    log_and_check_failures,
    cleanup_file,
    mark_tests_by_patterns,
    get_available_markers,
    get_markers_rules_from_file,
)
from utilities.infra.testcop import (
    handle_runtest_makereport,
    handle_collection_modifyitems,
    set_testcop_runtime_config,
    TestcopRuntimeConfig,
    finalize_session,
    set_testcop_static_config,
    TestcopStaticConfig,
)
from utilities.infra.wd_handler import get_direct_session_id_and_url
from utilities.infra.webdrivers import RemoteConnection
from utilities.infra.xdist_scheduler import CustomScheduling

pytest_plugins = [
    'utilities.game.fixtures',
    'utilities.common.fixtures',
    'utilities.distribution.fixtures',
    'utilities.catalogue.fixtures',
    'utilities.admin_methods.fixtures',
    'utilities.promocodes.fixtures',
    'utilities.login.fixtures',
]

try:
    from xdist.newhooks import pytest_handlecrashitem

    HAS_PYTEST_HANDLECRASHITEM = True
    del pytest_handlecrashitem
except ImportError:
    HAS_PYTEST_HANDLECRASHITEM = False

dirname = os.path.dirname(os.path.realpath(__file__))

YANDEX = ServiceNames.YANDEX
PLAYHOP = ServiceNames.PLAYHOP


@pytest.fixture()
def driver(request, pytestconfig, config, adblock=False):
    local = config.LOCAL

    max_reruns = pytestconfig.getoption('reruns', default=0)
    retry_flag = True if request.node.execution_count != 1 else False
    enable_video = False
    last_retry = False
    if retry_flag and request.node.execution_count > max_reruns:
        last_retry = True
        release_retry_count = 2
        if request.node.execution_count > release_retry_count and not config.custom_url:
            enable_video = True

    test_name = request.node.name

    enable_headless = pytestconfig.getoption('enable_headless')
    if enable_headless:
        # значение enable_headless можем переключать через секрет в True/False
        enable_headless = eval(enable_headless)

    if enable_headless and not request.node.get_closest_marker('not_for_headless') and not enable_video:
        # включаем headless для тестов, неразмеченных not_for_headless, кроме кейсов последнего ретрая (для которого включено видео)
        headless = True
        print('Enabled headless')
    elif TestNameSettings.HEADLESS in test_name:
        headless = True
    else:
        headless = False

    mobile = 'mobile' in test_name  # add tablet to name if needed
    driver = None
    disable_js = True if TestNameSettings.DISABLE_JS in test_name else False
    request_id = str(uuid.uuid4())

    if TestNameSettings.ENG_BROWSER in test_name:
        browser_lang = 'en'
    elif config.ANIMALS_PROXY_PORT and TestNameSettings.RU_ONLY not in test_name:
        # выставляем межнар язык браузера для межнар прогонов
        browser_lang = config.service_config.default_int_lang
    else:
        browser_lang = None

    games_browser = pytestconfig.getoption('games_browser', default='chrome')
    settings = BrowserSettings(
        browser=games_browser,
        local=local,
        mobile=True if mobile else False,
        sw_oauth=config.SW_OAUTH,
        headless=headless,
        disable_js=disable_js,
        test_name=test_name,
        adblock=adblock,
        enable_video=enable_video,
        animals_proxy_port=config.ANIMALS_PROXY_PORT,
        tvm_secret=pytestconfig.getoption('tvm_secret', default=None),
        animals_tvm_ticket=pytestconfig.getoption('animals_tvm_ticket', default=None),
        request_id=request_id,
        browser_lang=browser_lang,
    )
    if local:
        assert settings.browser == 'chrome', 'Только локальный chrome поддерживается в локальных запусках'

    allure.attach(request_id, 'SW_x-request-id', allure.attachment_type.TEXT)
    for retry in range(10):
        try:
            driver = create_browser(settings)
            break
        except WebDriverException as wde:
            tb = traceback.format_exc()
            print(wde)
            print(tb)
            retry_data = f'Retry {retry} after SW timeout: {wde}.  Retrying new execution. Trace:\n\n{tb}'
            allure.attach(retry_data, f'SW_retry_{retry}', allure.attachment_type.TEXT)
            time.sleep(retry)
            continue
    if not driver:
        raise Exception("No webdriver instance acquired")

    driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
    driver.implicitly_wait(2)
    full_session_id = driver.session_id

    if not local:
        if not config.MANUAL:
            print('If you want to run SurfWax locally - use --manual=true')
            new_session_id, url = get_direct_session_id_and_url(full_session_id)
            driver.command_executor = RemoteConnection(
                url, oauth_token=config.SW_OAUTH, resolve_ip=False, request_id=request_id
            )
            driver.session_id = new_session_id

    driver.test_name = test_name
    driver.update_screenshots_flag = True if pytestconfig.getoption('update_screenshots', default=False) else False
    driver.is_int_service = config.INT_SERVICE
    driver.games_service = config.GAMES_SERVICE
    driver.is_local_run = local

    driver.service_config = services[driver.games_service]
    if driver.games_service == ServiceNames.YANDEX:
        test_params = getattr(getattr(request.node, 'callspec', {}), 'params', {}).values()
        if 'com.tr' in test_params:
            # Отдельная конфигурация для Яндекс com.tr домена или тестов с турецким языком
            driver.service_config = change_tld_paths_configuration(driver.service_config, PathKeys.COM_TR)

    driver.games_browser = games_browser
    if mobile:
        driver.is_mobile = True
        set_device_orientation(driver)
    else:
        driver.is_mobile = False
        driver.set_window_size(*driver.service_config.screen_resolution)
    driver.custom_url = True if config.custom_url else False

    if 'browserVersion' in driver.capabilities:
        print(f"Test is running on {settings.browser} version: {driver.capabilities['browserVersion']}")
    else:
        print(f"Test is running on {settings.browser} version: {driver.capabilities['version']}")

    driver.crowd_pwd = pytestconfig.getoption('crowd_pwd', default='')

    def select_apply_exp():
        experiments = DEFAULT_EXP

        if 'admin_module' not in str(pytestconfig.option.file_or_dir) and driver.service_config.experiments_available:
            # получаем эксперименты из конфига прогона
            experiments = pytestconfig.getoption('games_exp', DEFAULT_EXP)

            if TestNameSettings.CUSTOM_EXP in test_name:
                # получаем из названия теста эксперименты
                test_experiment = test_name.split(TestNameSettings.CUSTOM_EXP)[1]
                if '[' in test_experiment:
                    test_experiment = test_experiment.split('[')[0]
                experiments = add_experiment_to_games_exp_list(current_exp=experiments, exp_to_add=test_experiment)

            if retry_flag and not config.ANIMALS_PROXY_PORT:
                # если тест на RU ретраится, проверяем, является ли он рекламным
                if '_ad' in driver.test_name or 'adv' in str(request.module):
                    # для рекламных автотестов на ретрае добавляем эксперимент отключения хиткоста (для подборов)
                    print('Added ANTI HITCOST exp to test run')
                    experiments = add_experiment_to_games_exp_list(current_exp=experiments, exp_to_add=ANTI_HITCOST_EXP)

            apply_experiments(driver, config, experiments)
        experiments = f'Applied experiments: {experiments}' if experiments != DEFAULT_EXP else 'No experiments applied'
        if not driver.service_config.experiments_available:
            experiments += f', experiments are not available for {driver.games_service}'
        allure.attach(experiments, 'Experiments', allure.attachment_type.TEXT)
        print(experiments)

    if pytestconfig.option.games_env == 'crowdtest':
        if pytestconfig.getoption('session_prepared'):
            prefix = get_crowd_prefix(pytestconfig)
            driver.push_crowdtest_auth_cookie(
                pytestconfig.option.webauth,
                stand_prefix=prefix,
                games_service=driver.games_service,
            )
        else:
            err = getattr(pytestconfig.option, 'session_prepared_error', 'No error data')
            allure.attach(err, 'Session preparation finished unsuccessfully', allure.attachment_type.TEXT)
            if config.ANIMALS_PROXY_PORT:
                crowd_webauth_token = pytestconfig.getoption('crowd_webauth_token', default=None)
                assert (
                    crowd_webauth_token
                ), 'Для запуска автотестов на краудтестинг с Animals Proxy обязательно нужен --crowd_webauth_token'
            else:
                driver._post_selenium(
                    'https://passport.yandex-team.ru/auth',
                    data={'login': 'robot-leprechaun', 'passwd': driver.crowd_pwd},
                )
                if not driver.get_cookie('webauth_oauth_token'):
                    for crowd_endpoint in get_crowd_stand_urls(pytestconfig):
                        driver.get(crowd_endpoint)
                        staff_page = StaffPage(driver)
                        staff_page.get_webauth_token(pytestconfig)
    select_apply_exp()
    if 'admin_module' in str(pytestconfig.option.file_or_dir):
        driver.admin_tests_data = getattr(pytestconfig.option, "admin_tests_data", {})
        pass
    elif config.ANIMALS_PROXY_PORT:
        print('Animals Proxy Launch!')
        driver.is_proxy_run = True
        int_tld = driver.service_config.main_international_tld
        is_com_tr_available = PathKeys.COM_TR in driver.service_config.main_tld_list
        if TestNameSettings.GDPR not in driver.test_name:
            driver.push_gdpr_cookies(int_tld)
            if is_com_tr_available:
                driver.push_gdpr_cookies(PathKeys.COM_TR)
            print('GDPR Cookie pushed to driver')
        driver._push_cookie(
            domain=driver.service_config.cookie_domains[int_tld],
            name='cookie-for-antirobot',
            value=COOKIE_FOR_ANTIROBOT,
        )
        if driver.service_config.cookie_domains.get('ru', None) and 'ru' in test_name:
            # добавляем куку только для избранных тестов, чтобы избежать сложностей с google рекламой
            driver._push_cookie(
                domain=driver.service_config.cookie_domains['ru'],
                name='cookie-for-antirobot',
                value=COOKIE_FOR_ANTIROBOT,
            )
        if is_com_tr_available:
            driver._push_cookie(
                domain=driver.service_config.cookie_domains[PathKeys.COM_TR],
                name='cookie-for-antirobot',
                value=COOKIE_FOR_ANTIROBOT,
            )

    if enable_video:
        print('Video enabled on retry')
        video_prefix = 'sw.yandex-team.ru'
        video = f'http://{video_prefix}/video/{full_session_id}'
        allure.attach(video, 'Video', allure.attachment_type.URI_LIST)

    driver.retry_flag = retry_flag
    driver.last_retry = last_retry

    yield driver
    try:
        url = driver.current_url
        allure.attach(url, 'URL', allure.attachment_type.URI_LIST)
        if driver.retry_flag or config.LOCAL:
            screenshot = driver.get_screenshot_as_png()
            allure.attach(screenshot, 'Screenshot', allure.attachment_type.PNG)
    except:
        allure.attach('', 'Driver was closed before artifacts could be collected', allure.attachment_type.TEXT)
    try:
        version = get_version(driver)
        allure.attach(version, 'Version', allure.attachment_type.TEXT)
    except:
        pass
    driver.quit()


# command line options
def pytest_addoption(parser):
    group = parser.getgroup("rerunfailures", "re-run failing tests to eliminate flaky failures")
    group._addoption(
        "--only-rerun",
        action="append",
        dest="only_rerun",
        type=str,
        default=None,
        help="If passed, only rerun errors matching the regex provided. "
        "Pass this flag multiple times to accumulate a list of regexes "
        "to match",
    )
    group._addoption(
        "--reruns",
        action="store",
        dest="reruns",
        type=int,
        default=0,
        help="number of times to re-run failed tests. defaults to 0.",
    )
    group._addoption(
        "--reruns-delay",
        action="store",
        dest="reruns_delay",
        type=float,
        default=0,
        help="add time (seconds) delay between reruns.",
    )
    group._addoption(
        "--rerun-except",
        action="append",
        dest="rerun_except",
        type=str,
        default=None,
        help="If passed, only rerun errors other than matching the "
        "regex provided. Pass this flag multiple times to accumulate a list "
        "of regexes to match",
    )
    parser.addoption(
        "--games_env",
        action="store",
        type=str,
        default='production',
        help="GAMES environment to run tests",
    )
    parser.addoption(
        "--crowd_pwd",
        action="store",
        type=str,
        help="Robot Leprechaun password for crowdtest",
    )
    parser.addoption(
        "--custom_url",
        action="store",
        type=str,
        default=None,
        help="GAMES custom URL to run tests",
    )

    group._addoption(
        "--api_token",
        action="store",
        type=str,
        default=None,
        help="GAMES autotests API token",
    )

    group._addoption(
        "--api_token_testing",
        action="store",
        type=str,
        default=None,
        help="GAMES autotests API testing token",
    )

    group._addoption(
        '--admin_token',
        action="store",
        type=str,
        default=None,
        help='GAMES autotests Admin token',
    )

    group._addoption(
        '--animals_proxy_port',
        action='store',
        type=str,
        default=None,
        help='Animals Proxy Port',
    )

    group._addoption(
        '--tvm_secret',
        action='store',
        type=str,
        default=None,
        help='TVM secret for gamesautomation',
    )

    group._addoption(
        '--crowd_webauth_token',
        action='store',
        type=str,
        default=None,
        help='Personal webauth_oauth_token for crowdtesting',
    )

    parser.addoption(
        "--games_browser",
        action="store",
        type=str,
        default='chrome',
        help="GAMES browser to run tests: chrome/yabro/edge/old_chrome",
    )
    group = parser.getgroup('custom_exit_code')
    parser.addoption("--sw-oauth", action="store")
    parser.addoption("--games_exp", action="store", default=DEFAULT_EXP)
    parser.addoption("--games_local", action="store", default=False)
    parser.addoption("--games_service", action="store", default=YANDEX)
    parser.addoption("--screens_path", action="store", default='')
    group._addoption("--update_screenshots", action="store", default=False)
    group.addoption("--manual", action="store", default=False)
    group.addoption("--testcop_oauth", action="store")
    group.addoption("--testcop_skip", default=False)
    group.addoption("--testcop_publish", default=False)
    group.addoption(
        '--suppress-skipped-xfailed',
        action='store_true',
        default=False,
        help='Suppress exit code 1 if there are only skipped and xfailed tests.',
    )
    parser.addoption('--enable_headless', action='store', default=False)


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_collection_modifyitems(config, items):
    service_run = config.getoption('--games_service')
    excluded_lang = services[service_run].excluded_lang
    filter_by_marker = config.getoption('-m')

    if filter_by_marker:
        # проставляем доп маркеры автотестам только если запуск с фильтрацией по -m
        mark_tests_by_patterns(items, filter_by_marker)

    new_items = []
    for item in items:
        services_applicable = item.get_closest_marker('applicable_services').args

        if service_run in services_applicable:
            if excluded_lang and getattr(item, 'callspec', False) and item.callspec.params.get('lang') in excluded_lang:
                pass
            else:
                new_items.append(item)
    items[:] = new_items
    if config.getoption('--games_browser') == 'edge':
        new_items = []
        for item in items:
            if 'mobile' in item.name:
                pass
            else:
                new_items.append(item)
        items[:] = new_items
    # для скипанья тестов, заскипанных Testcop'ом
    handle_collection_modifyitems(config=config, items=items)

    # manually order slow tests to run as early as possible for better resources utilization
    mark_order_first = pytest.mark.order(0)
    for item in items:
        if item.get_closest_marker('slow'):
            item.add_marker(mark_order_first)

    # workaround for xdist's remote pytest_collection_modifyitems hook
    # so that test items with xdist_group will be parsed correctly in custom scheduler
    # see https://github.com/pytest-dev/pytest-xdist/blob/59a2ad0150697b9ff837f3ae8dcf6e074d5a114b/src/xdist/remote.py#L242
    config.option.loadgroup = 'loadgroup'

    yield


@pytest.fixture(scope='session', autouse=True)
def config(pytestconfig):
    configuration = Config(
        pytestconfig.getoption("sw_oauth"),
        pytestconfig.getoption("games_env", None),
        pytestconfig.getoption("games_exps", None),
        pytestconfig.getoption("games_local", None),
        pytestconfig.getoption("custom_url", None),
        pytestconfig.getoption('games_service', YANDEX),
        pytestconfig.getoption("api_token", None),
        pytestconfig.getoption("api_token_testing", None),
        pytestconfig.getoption('admin_token', None),
        pytestconfig.getoption('manual', None),
        pytestconfig.getoption('testcop_oauth', None),
        pytestconfig.getoption('testcop_skip', None),
        pytestconfig.getoption('testcop_publish', None),
        pytestconfig.getoption('animals_proxy_port', None),
        pytestconfig.getoption('tvm_secret', None),
    )
    return configuration


def pytest_configure(config):
    # add flaky marker
    config.addinivalue_line(
        "markers",
        "flaky(reruns=1, reruns_delay=0): mark test to re-run up "
        "to 'reruns' times. Add a delay of 'reruns_delay' seconds "
        "between re-runs.",
    )
    config.addinivalue_line(
        'markers',
        'sanity: sanity (basic) suite for developers PRs',
    )
    config.addinivalue_line(
        'markers',
        'applicable_services: list of services available for test',
    )
    config.addinivalue_line(
        'markers',
        'not_for_headless: test cant run in headless',
    )
    config.addinivalue_line(
        'markers', 'slow: mark test as slow to run it as early in session as possible to utilize resources better'
    )
    config.addinivalue_line(
        'markers',
        'proxy_adv_sanity: adv proxy autotest sanity suite for real view',
    )
    available_markers = get_available_markers(get_markers_rules_from_file())
    for marker in available_markers:
        config.addinivalue_line(
            'markers',
            f'{marker}: tests with {marker} marker',
        )

    if config.pluginmanager.hasplugin('xdist') and HAS_PYTEST_HANDLECRASHITEM:
        config.pluginmanager.register(XDistHooks())
        if is_master(config):
            config.failures_db = ServerStatusDB()
        else:
            config.failures_db = ClientStatusDB(config.workerinput["sock_port"])
    else:
        config.failures_db = StatusDB()  # no-op db

    # удаление существующего файла перед началом сессии и подчистка файлов после завершения тестрана
    if is_master(config):
        # только в мастер-процессе xdist
        cleanup_file(FAILURE_FILE)
    atexit.register(lambda: cleanup_file(FAILURE_FILE))
    atexit.register(lambda: cleanup_file(f'{FAILURE_FILE}.lock'))


def pytest_sessionstart(session):
    try:
        os.environ['DATA_DECRYPT'] = session.config.option.sw_oauth
    except:
        raise Exception('Токен пуст (или отсутствует). Проверьте токен!')

    session.config.option.session_prepared = False

    if session.config.option.custom_url and 'crowdtest' in session.config.option.custom_url:
        session.config.option.games_env = 'crowdtest'
    request_id = str(uuid.uuid4())
    browser_settings = BrowserSettings(
        local=session.config.getoption('games_local', False),
        sw_oauth=session.config.option.sw_oauth,
        headless=False,
        test_name='initial_preparation',
        adblock=False,
        enable_video=False,
        animals_proxy_port=session.config.getoption('animals_proxy_port', None),
        tvm_secret=session.config.getoption('tvm_secret', default=None),
        request_id=request_id,
    )

    if browser_settings.animals_proxy_port:
        if session.config.option.games_env == 'crowdtest':
            session.config.option.webauth = session.config.getoption('crowd_webauth_token', None)
            if not session.config.option.webauth:
                raise Exception(
                    'Для запуска автотестов на краудтестинг с Animals Proxy обязательно нужен '
                    '--crowd_webauth_token (можно получить из куки файлов крауда webauth_oauth_token)'
                )

        session.config.option.animals_tvm_ticket = get_tvm_animals_ticket(browser_settings.tvm_secret)

    for i in range(5):
        try:
            session.config.option.session_prepare_retry = i + 1
            if session.config.option.games_env == 'crowdtest':
                if browser_settings.animals_proxy_port:
                    session.config.option.session_prepared = True
                    break
                elif not getattr(session.config.option, 'webauth', False):
                    driver = create_browser(browser_settings)
                    driver._post_selenium(
                        'https://passport.yandex-team.ru/auth',
                        data={'login': 'robot-leprechaun', 'passwd': session.config.option.crowd_pwd},
                    )

                    driver.get(get_crowd_stand_urls(session.config)[0])
                    staff_page = StaffPage(driver)
                    staff_page.get_webauth_token(session.config)
                    driver.quit()
            else:
                print(
                    'Skipping crowdtest preparations as session is running for '
                    + str(getattr(session.config.option, 'games_env', 'unknown env'))
                )
                session.config.option.session_prepared = True

            run_files = getattr(session.config.option, 'file_or_dir', [])
            session.config.option.admin_tests_running = (
                True if [m for m in run_files if 'admin_module_developer_tests.py' in m] else False
            )
            if run_files and session.config.option.admin_tests_running:
                driver = create_browser(browser_settings)
                session.config.option.admin_tests_data = admin_tests_prepare_data(driver, session.config)
                driver.quit()

            if session.config.option.session_prepared:
                print(
                    f'Test session env prepared successfully on attempt {session.config.option.session_prepare_retry}'
                )
                break
        except Exception as e:
            try:
                tn = getattr(driver, 'test_name')
                tb = traceback.format_exc()
            except:
                tn = 'No test name acquired - driver was closed'
                tb = 'No traceback acquired'
            session.config.option.session_prepared_error = f"\n{tn} :::::: {str(e)}\n{tb}"
            print(f'Could not prepare tests session env on attempt {session.config.option.session_prepare_retry}:')
            print(session.config.option.session_prepared_error)

    if not session.config.option.session_prepared:
        print('Using standard test preparation scheme')
    try:
        if session.config.getoption('admin_tests_running', False):
            tool = 'admin'
        elif YANDEX in session.config.getoption('games_service', YANDEX):
            tool = 'games'
        else:
            tool = PLAYHOP
        if session.config.option.testcop_skip:
            try:
                os.environ['TESTCOP_OAUTH'] = session.config.option.testcop_oauth
                set_testcop_static_config(
                    TestcopStaticConfig(
                        env='prod',  # настройка тесткопа, не тестов
                        project='games',  # настройка тесткопа, не тестов
                        auth_token=session.config.option.testcop_oauth,
                        tool=tool,
                        base_path=os.path.dirname(__file__) or '',
                        browser=session.config.option.games_browser,
                        branch='trunk',
                    )
                )
            except:
                raise Exception(
                    'Токен Testcop пуст (или отсутствует). Проверьте токен или уберите параметр testcop_skip'
                )
            if session.config.option.testcop_publish:
                set_testcop_runtime_config(
                    TestcopRuntimeConfig(
                        browser_version=get_browser_data().get('browserVersion'),
                        platform=tool,
                        session_id='',
                        url=session.config.option.games_env,
                        build_context='default',
                        commit_sha='',
                        sandbox_task_id=int(os.environ['SANDBOX_TASK_ID']),
                    )
                )
    except Exception as e:
        print(e, end='\n\n')
        print('Error with Testcop config, continuing')
        pass


def pytest_runtest_protocol(item, nextitem):
    """
    Run the test protocol.
    Note: when teardown fails, two reports are generated for the case, one for
    the test case and the other for the teardown error.
    """
    reruns = get_reruns_count(item)
    if reruns is None:
        # global setting is not specified, and this test is not marked with
        # flaky
        # return
        reruns = 0

    # while this doesn't need to be run with every item, it will fail on the
    # first item if necessary
    check_options(item.session.config)
    delay = get_reruns_delay(item)
    parallel = not is_master(item.config)
    item_location = (item.location[0] + "::" + item.location[2]).replace("\\", "/")
    db = item.session.config.failures_db
    item.execution_count = db.get_test_failures(item_location)
    db.set_test_reruns(item_location, reruns)

    if item.execution_count > reruns:
        return True

    need_to_run = True
    test_counted = False
    while need_to_run:
        item.execution_count += 1
        item.ihook.pytest_runtest_logstart(nodeid=item.nodeid, location=item.location)
        reports = runtestprotocol(item, nextitem=nextitem, log=False)

        for report in reports:  # 3 reports: setup, call, teardown
            report.rerun = item.execution_count - 1
            if _should_not_rerun(item, report, reruns):
                # last run or no failure detected, log normally
                item.ihook.pytest_runtest_logreport(report=report)
                if report.failed and not test_counted:  # prevent count one test fail multiple times
                    log_and_check_failures(item, file_path=FAILURE_FILE)
                    test_counted = True
            else:
                # failure detected and reruns not exhausted, since i < reruns
                report.outcome = "rerun"
                time.sleep(delay)

                if not parallel or works_with_current_xdist():
                    # will rerun test, log intermediate result
                    item.ihook.pytest_runtest_logreport(report=report)

                # cleanin item's cashed results from any level of setups
                _remove_cached_results_from_failed_fixtures(item)
                _remove_failed_setup_state_from_session(item)

                break  # trigger rerun
        else:
            need_to_run = False

        item.ihook.pytest_runtest_logfinish(nodeid=item.nodeid, location=item.location)

    return True


def pytest_report_teststatus(report):
    # Adapted from https://pytest.org/latest/_modules/_pytest/skipping.html
    if report.outcome == "rerun":
        return "rerun", "R", ("RERUN", {"yellow": True})


def pytest_terminal_summary(terminalreporter):
    # Adapted from https://pytest.org/latest/_modules/_pytest/skipping.html
    tr = terminalreporter
    if not tr.reportchars:
        return

    lines = []
    for char in tr.reportchars:
        if char in "rR":
            show_rerun(terminalreporter, lines)

    if lines:
        tr._tw.sep("=", "rerun test summary info")
        for line in lines:
            tr._tw.line(line)

    failures = ' '.join([rep.nodeid.split('@')[0] for rep in tr.getreports('failed') + tr.getreports('error')])
    if failures:
        tr.section('FAILED TESTS LIST')
        tr._tw.write(f'{failures}\n')
        if path := os.getenv('RESULT_RESOURCES_PATH'):
            filepath = Path(path, 'failures.txt')
            with open(filepath, 'w') as f:
                f.write(failures)
                tr._tw.write(f'Successfully saved tests list to {filepath}\n')


# для перехвата результатов прогона теста, и их отправки в Testcop или замьючивания
@pytest.hookimpl(hookwrapper=True, trylast=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    handle_runtest_makereport(item=item, call=call, report=report)


# для корректного завершения работы с Testcop
def pytest_sessionfinish(session, exitstatus):
    finalize_session()


@pytest.hookimpl(trylast=True)
def pytest_xdist_make_scheduler(config, log):
    """
    При запуске pytest-xdist указывается тип распределения нагрузки по потокам через параметр --dist
    Везде в проекте --dist loadgroup, он остается для обратной совместимости + будет там, где еще не поменяли
    Значение --dist load заменено на новый тип распределения, экспериментально
    Внимание - при использовании этого хука не будут работать worksteal и прочие неуказанные распределения.
    """
    dist = config.getoption('dist', default='loadgroup')
    schedulers = {
        'load': CustomScheduling,
        'loadgroup': LoadGroupScheduling,
    }
    return schedulers[dist](config, log)


@pytest.fixture(scope='session', autouse=True)
def set_env_for_all_accounts(config):
    from data.accounts import games_account_data, yango_accounts_data

    current_env = PassportEnv.TESTING if config.ENV in ['testing', 'prestable'] else PassportEnv.PRODUCTION

    for module in (games_account_data, yango_accounts_data):
        for name in dir(module):
            obj = getattr(module, name)
            if isinstance(obj, BaseAccount):
                obj.env = current_env
