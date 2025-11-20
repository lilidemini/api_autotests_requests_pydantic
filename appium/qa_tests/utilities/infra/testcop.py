import json
import logging
import os
import random
import string
import time
from dataclasses import dataclass
from socket import gethostname
from typing import Literal, Dict
from retry import retry
import pytest
import requests
import ydb
from typing import Union
from utilities.common.utils import get_yandex_internal_certificate_path


@dataclass
class TestcopStaticConfig:
    env: Literal['stage', 'prod']
    project: str
    auth_token: str
    tool: str  # selenium, hermione, playwright, etc.
    base_path: str
    browser: str  # chrome-desktop, edge, etc.
    branch: str  # trunk, perfect-branch, etc.


@dataclass
class TestcopRuntimeConfig:
    browser_version: str  # 103.0
    platform: str  # touch, desktop, tv, etc.
    session_id: str  # Selenium Grid or Surfwax session id
    url: str  # https://yandex.ru/games
    build_context: Literal['default', 'dev', 'pull-request', 'release']
    commit_sha: str  # 232a9d8e8efec391b9638f2afc1c22e54794e7ba
    sandbox_task_id: int  # 2018859063


@dataclass
class TestcopConfig:
    static: Union[TestcopStaticConfig, None] = None
    runtime: Union[TestcopRuntimeConfig, None] = None


def _get_testcop_config() -> TestcopConfig:
    if _get_testcop_config.__TESTCOP_CONFIG is None:
        _get_testcop_config.__TESTCOP_CONFIG = TestcopConfig()
    return _get_testcop_config.__TESTCOP_CONFIG


_get_testcop_config.__TESTCOP_CONFIG = None


def set_testcop_runtime_config(config: TestcopRuntimeConfig):
    _get_testcop_config().runtime = config


def set_testcop_static_config(config: TestcopStaticConfig):
    _get_testcop_config().static = config


def handle_runtest_makereport(item, call, report):
    cfg = _get_testcop_config()
    if cfg.static is None:
        return
    if call.excinfo is not None:
        testid = _build_test_id(item=item, with_browser=True)
        if (ts := _get_tests_states().get(testid)) is not None and ts.muted:
            report.outcome = 'skipped'
            report.longrepr = None, None, f'Muted: {ts.reason}'
    if cfg.runtime is None:
        return
    elif report.when == 'setup' and report.failed:  # костыль для падения в фикстурах
        message = _Testcop.build_message(item=item, call=call, report=report)
        if _TESTCOP.ensure_producer_ready():
            _TESTCOP.send(message)
    elif report.when != 'call':
        return
    else:
        message = _Testcop.build_message(item=item, call=call, report=report)
        if _TESTCOP.ensure_producer_ready():
            _TESTCOP.send(message)


def handle_collection_modifyitems(items, *_, **__):
    cfg = _get_testcop_config()
    if cfg.static is None:
        return
    tests_states = _get_tests_states()

    for item in items:
        testid = _build_test_id(item=item, with_browser=True)
        if (ts := tests_states.get(testid)) is not None and ts.skipped:
            skip = pytest.mark.skip(reason=f'Skip: {ts.reason}')
            item.add_marker(skip)


def finalize_session():
    cfg = _get_testcop_config()
    if cfg.runtime is None:
        return
    _TESTCOP.shutdown()


@dataclass
class _Environment:
    lb_topic: str
    tc_endpoint: str


_ENVIRONMENTS: Dict[str, _Environment] = {
    'stage': _Environment(
        lb_topic='/testcop/staging/suites-topic',
        tc_endpoint='testcop-beta.si.yandex-team.ru',
    ),
    'prod': _Environment(
        lb_topic='/testcop/production/suites-topic',
        tc_endpoint='testcop.si.yandex-team.ru',
    ),
}


@dataclass
class _TestState:
    muted: bool
    skipped: bool
    reason: str


@retry(tries=10, delay=0.5)
def _get_testcop_response():
    cfg = _get_testcop_config()
    env = _ENVIRONMENTS[cfg.static.env]
    internal_cert = get_yandex_internal_certificate_path()
    url = f'https://{env.tc_endpoint}/api/v1/test-skips/{cfg.static.tool}/{cfg.static.project}'
    response = requests.get(
        url=url,
        params={'skipsBranch': cfg.static.branch},
        verify=internal_cert,
    )
    if not response.ok:
        raise Exception(f'Testcop return {response.status_code}. Url: {url}, text: {response.text}')
    return response


def _get_tests_states() -> Dict[str, _TestState]:
    if _get_tests_states.__TESTS_STATES is None:
        _get_tests_states.__TESTS_STATES = {}
        data = _get_testcop_response().json()
        logging.info(f'test skips: {data}')
        for test_id, info in data['skips'].items():
            if info['status'] == 'skipped':
                _get_tests_states.__TESTS_STATES[test_id] = _TestState(skipped=True, muted=False, reason=info['reason'])
        for test_id, info in data['mutes'].items():
            if info['status'] == 'muted':
                _get_tests_states.__TESTS_STATES[test_id] = _TestState(skipped=False, muted=True, reason=info['reason'])
    return _get_tests_states.__TESTS_STATES


_get_tests_states.__TESTS_STATES = None


def _get_test_rel_path(item, cfg: TestcopConfig) -> str:
    test_path = str(item.fspath)
    assert test_path.startswith(cfg.static.base_path)

    test_path = test_path[len(cfg.static.base_path) :].strip(r'\/').replace('\\', '/')
    return test_path


def _build_test_id(item, with_browser: bool) -> str:
    cfg = _get_testcop_config()
    filename, nodeid = item.nodeid.split('::', maxsplit=1)
    assert nodeid
    assert filename.endswith('.py')

    # добавляем к названию теста xdist_group поток (при наличии)
    if '@' not in nodeid:
        for mark in item.own_markers:
            if mark.name == 'xdist_group':
                group_name = mark.args[0] if mark.args else mark.kwargs.get('name')
                assert group_name, 'Не нашли ожидаемое имя xdist_group в args или kwargs, проверить тест'
                nodeid += f'@{group_name}'
                break

    testid = f'{_get_test_rel_path(item=item, cfg=cfg)}::{nodeid}'

    if with_browser:
        testid += f'.{cfg.static.browser}'

    return testid


class _Testcop:
    _MAX_INFLIGHT = 5

    def __init__(self):
        cfg = _get_testcop_config()
        if cfg.runtime is None:
            self.__ydb_driver = None
            self.__topic_writer = None
        self.__ydb_driver: ydb.Driver
        self.__topic_writer: ydb.TopicWriter

    @classmethod
    def build_message(cls, item, report, *_, **__) -> bytes:
        test_state = _get_tests_states().get(_build_test_id(item=item, with_browser=True))
        cfg = _get_testcop_config()
        message = {
            'status': cls.__status_from_report(report),
            'file': _get_test_rel_path(item=item, cfg=cfg),
            'fullName': _build_test_id(item=item, with_browser=False),
            'muted': 1 if test_state is not None and test_state.muted else 0,
            'muteReason': test_state.reason if test_state is not None and test_state.muted else '',
            'skipReason': '',
            'errorMessage': report.longrepr.reprcrash.message if report.failed else '',
            'errorStack': str(report.longrepr.reprtraceback) if report.failed else '',
            'browserId': cfg.static.browser,
            'browserVersion': cfg.runtime.browser_version,
            'errorCategory': 'test',
            'platform': cfg.runtime.platform,
            'vTeam': '',
            'sessionId': cfg.runtime.session_id,
            'timestamp': int(time.time()),
            'url': cfg.runtime.url,
            'imagesInfo': '[]',
            'buildContext': cfg.runtime.build_context,
            'project': cfg.static.project,
            'tool': cfg.static.tool,
            'branch': cfg.static.branch,
            'commitSha': cfg.runtime.commit_sha,
            'sandboxTaskId': cfg.runtime.sandbox_task_id,
            'randomId': random.randint(0, 2**32 - 1),
        }
        return json.dumps(message, ensure_ascii=False).encode('utf-8')

    def try_send(self, message: bytes):
        try:
            self.__topic_writer.write(ydb.TopicWriterMessage(message), timeout=10)
            return True
        except TimeoutError:
            return False

    def send(self, message: bytes):
        # Пробуем отправить сообщение 3 раза. Не смогли - не падаем
        for i in range(3):
            if self.try_send(message):
                logging.info(f'LB sent: {message}')
                return

    def shutdown(self):
        cfg = _get_testcop_config()
        if self.__topic_writer is None or cfg.runtime is None:
            return
        assert self.__ydb_driver is not None
        self.__topic_writer.close(flush=True)
        self.__topic_writer = None
        self.__ydb_driver.stop()
        self.__ydb_driver = None

    @classmethod
    def __status_from_report(cls, report) -> str:
        if report.passed:
            return 'success'
        if (
            report.skipped
            or 'XFailed' in getattr(report.longrepr.reprcrash, 'message', ())
            or report.keywords.get('xfail', 0) == 1
        ):
            return 'skipped'
        if report.failed:
            return 'fail'

        assert False, 'Unexpected test report state'

    @staticmethod
    def __make_source_id() -> bytes:
        random.seed()
        hostname = gethostname()
        pid = os.getpid()
        sandbox_task = os.environ['SANDBOX_TASK_ID']

        if not hostname:
            hostname = ''.join(random.choices(string.ascii_letters + string.digits, k=10))

        return f'pytest_testcop_{hostname}_{sandbox_task}_{pid}'.encode('utf-8')

    def ensure_producer_ready(self):
        if self.__topic_writer is not None:
            return True

        assert self.__ydb_driver is None
        cfg = _get_testcop_config()
        env = _ENVIRONMENTS[cfg.static.env]
        ydb_connection_string = 'vla.logbroker.yandex.net:2135'
        ydb_driver_config = ydb.DriverConfig(
            endpoint=ydb_connection_string,
            database='/Root',
            credentials=ydb.AuthTokenCredentials(cfg.static.auth_token),
        )
        self.__ydb_driver = ydb.Driver(driver_config=ydb_driver_config)

        self.__ydb_driver.wait()
        self.__ydb_driver.wait(timeout=10)
        source_id = self.__make_source_id()
        self.__topic_writer = self.__ydb_driver.topic_client.writer(
            env.lb_topic, producer_id=source_id, auto_seqno=True
        )
        for i in range(3):
            if self.try_init():
                return True
        return False

    def try_init(self):
        # Пробуем инициировать писателя. Если успешно - возвращаем True
        try:
            self.__topic_writer.wait_init(timeout=10)
            return True
        except TimeoutError:
            return False


_TESTCOP: _Testcop = _Testcop()
