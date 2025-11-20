import json
import os
import platform
import re
import hashlib
import socket
import threading
import traceback
import warnings
import pytest
import sys

from contextlib import suppress

from filelock import FileLock
from packaging.version import parse as parse_version
from _pytest.outcomes import fail

from data.service_maxfail import (
    DEFAULT_GLOBAL_MAXFAIL_COUNT,
    DEFAULT_ADMIN_MAXFAIL_COUNT,
    EXPECTED_SERVICE_MAXFAIL_PROXY,
    EXPECTED_SERVICE_MAXFAIL_RU,
)

if sys.version_info >= (3, 8):
    import importlib.metadata as importlib_metadata
else:
    import importlib_metadata


class XDistHooks:
    def pytest_configure_node(self, node):
        """xdist hook"""
        node.workerinput["sock_port"] = node.config.failures_db.sock_port

    def pytest_handlecrashitem(self, crashitem, report, sched):
        """
        Return the crashitem from pending and collection.
        """
        db = sched.config.failures_db
        reruns = db.get_test_reruns(crashitem)
        if db.get_test_failures(crashitem) < reruns:
            sched.mark_test_pending(crashitem)
            report.outcome = "rerun"

        db.add_test_failure(crashitem)


# An in-memory db residing in the master that records
# the number of reruns (set before test setup)
# and failures (set after each failure or crash)
# accessible from both the master and worker
class StatusDB:
    def __init__(self):
        self.delim = b"\n"
        self.hmap = {}

    def _hash(self, crashitem: str) -> str:
        if crashitem not in self.hmap:
            self.hmap[crashitem] = hashlib.sha1(
                crashitem.encode(),
            ).hexdigest()[:10]

        return self.hmap[crashitem]

    def add_test_failure(self, crashitem):
        hash = self._hash(crashitem)
        failures = self._get(hash, "f")
        failures += 1
        self._set(hash, "f", failures)

    def get_test_failures(self, crashitem):
        hash = self._hash(crashitem)
        return self._get(hash, "f")

    def set_test_reruns(self, crashitem, reruns):
        hash = self._hash(crashitem)
        self._set(hash, "r", reruns)

    def get_test_reruns(self, crashitem):
        hash = self._hash(crashitem)
        return self._get(hash, "r")

    # i is a hash of the test name, t_f.py::test_t
    # k is f for failures or r for reruns
    # v is the number of failures or reruns (an int)
    def _set(self, i: str, k: str, v: int):
        pass

    def _get(self, i: str, k: str) -> int:
        return 0


class SocketDB(StatusDB):
    def __init__(self):
        super().__init__()
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.setblocking(1)

    def _sock_recv(self, conn) -> str:
        buf = b""
        while True:
            b = conn.recv(1)
            if b == self.delim:
                break
            buf += b

        return buf.decode()

    def _sock_send(self, conn, msg: str):
        conn.send(msg.encode() + self.delim)


class ServerStatusDB(SocketDB):
    def __init__(self):
        super().__init__()
        self.sock.bind(("", 0))
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        self.rerunfailures_db = {}
        t = threading.Thread(target=self.run_server, daemon=True)
        t.start()

    @property
    def sock_port(self):
        return self.sock.getsockname()[1]

    def run_server(self):
        self.sock.listen()
        while True:
            conn, _ = self.sock.accept()
            t = threading.Thread(target=self.run_connection, args=(conn,), daemon=True)
            t.start()

    def run_connection(self, conn):
        with suppress(ConnectionError):
            while True:
                op, i, k, v = self._sock_recv(conn).split("|")
                if op == "set":
                    self._set(i, k, int(v))
                elif op == "get":
                    self._sock_send(conn, str(self._get(i, k)))

    def _set(self, i: str, k: str, v: int):
        if i not in self.rerunfailures_db:
            self.rerunfailures_db[i] = {}
        self.rerunfailures_db[i][k] = v

    def _get(self, i: str, k: str) -> int:
        try:
            return self.rerunfailures_db[i][k]
        except KeyError:
            return 0


class ClientStatusDB(SocketDB):
    def __init__(self, sock_port):
        super().__init__()
        self.sock.connect(("localhost", sock_port))

    def _set(self, i: str, k: str, v: int):
        self._sock_send(self.sock, "|".join(("set", i, k, str(v))))

    def _get(self, i: str, k: str) -> int:
        self._sock_send(self.sock, "|".join(("get", i, k, "")))
        return int(self._sock_recv(self.sock))


# making sure the options make sense
# should run before / at the beginning of pytest_cmdline_main
def check_options(config):
    val = config.getvalue
    if not val('collectonly'):
        if config.option.reruns != 0:
            if config.option.usepdb:  # a core option
                raise pytest.UsageError('--reruns incompatible with --pdb')


def _get_marker(item):
    try:
        return item.get_closest_marker('flaky')
    except AttributeError:
        # pytest < 3.6
        return item.get_marker('flaky')


def get_reruns_count(item):
    rerun_marker = _get_marker(item)
    reruns = None

    # use the marker as a priority over the global setting.
    if rerun_marker is not None:
        if 'reruns' in rerun_marker.kwargs:
            # check for keyword arguments
            reruns = rerun_marker.kwargs['reruns']
        elif len(rerun_marker.args) > 0:
            # check for arguments
            reruns = rerun_marker.args[0]
        else:
            reruns = 1
    elif item.session.config.option.reruns:
        # default to the global setting
        reruns = item.session.config.option.reruns

    return reruns


def get_reruns_delay(item):
    rerun_marker = _get_marker(item)

    if rerun_marker is not None:
        if 'reruns_delay' in rerun_marker.kwargs:
            delay = rerun_marker.kwargs['reruns_delay']
        elif len(rerun_marker.args) > 1:
            # check for arguments
            delay = rerun_marker.args[1]
        else:
            delay = 0
    else:
        delay = item.session.config.option.reruns_delay

    if delay < 0:
        delay = 0
        warnings.warn('Delay time between re-runs cannot be < 0. Using default value: 0')

    return delay


def get_reruns_condition(item):
    rerun_marker = _get_marker(item)

    condition = True
    if rerun_marker is not None and 'condition' in rerun_marker.kwargs:
        condition = evaluate_condition(item, rerun_marker, rerun_marker.kwargs['condition'])

    return condition


def evaluate_condition(item, mark, condition: object) -> bool:
    # copy from python3.8 _pytest.skipping.py

    result = False
    # String condition.
    if isinstance(condition, str):
        globals_ = {
            'os': os,
            'sys': sys,
            'platform': platform,
            'config': item.config,
        }
        if hasattr(item, 'obj'):
            globals_.update(item.obj.__globals__)  # type: ignore[attr-defined]
        try:
            filename = f'<{mark.name} condition>'
            condition_code = compile(condition, filename, 'eval')
            result = eval(condition_code, globals_)
        except SyntaxError as exc:
            msglines = [
                'Error evaluating %r condition' % mark.name,
                '    ' + condition,
                '    ' + ' ' * (exc.offset or 0) + '^',
                'SyntaxError: invalid syntax',
            ]
            fail('\n'.join(msglines), pytrace=False)
        except Exception as exc:
            msglines = [
                'Error evaluating %r condition' % mark.name,
                '    ' + condition,
                *traceback.format_exception_only(type(exc), exc),
            ]
            fail('\n'.join(msglines), pytrace=False)

    # Boolean condition.
    else:
        try:
            result = bool(condition)
        except Exception as exc:
            msglines = [
                'Error evaluating %r condition as a boolean' % mark.name,
                *traceback.format_exception_only(type(exc), exc),
            ]
            fail('\n'.join(msglines), pytrace=False)
    return result


def _remove_cached_results_from_failed_fixtures(item):
    """Note: remove all cached_result attribute from every fixture."""
    cached_result = 'cached_result'
    fixture_info = getattr(item, '_fixtureinfo', None)
    for fixture_def_str in getattr(fixture_info, 'name2fixturedefs', ()):
        fixture_defs = fixture_info.name2fixturedefs[fixture_def_str]
        for fixture_def in fixture_defs:
            if getattr(fixture_def, cached_result, None) is not None:
                result, _, err = getattr(fixture_def, cached_result)
                if err:  # Deleting cached results for only failed fixtures
                    setattr(fixture_def, cached_result, None)


def _remove_failed_setup_state_from_session(item):
    """
    Clean up setup state.
    Note: remove all failures from every node in _setupstate stack
          and clean the stack itself
    """
    setup_state = item.session._setupstate
    setup_state.stack = {}


def _should_hard_fail_on_error(session_config, report):
    if report.outcome != 'failed':
        return False

    rerun_errors = session_config.option.only_rerun
    rerun_except_errors = session_config.option.rerun_except

    if not rerun_errors and not rerun_except_errors:
        return False

    if rerun_errors:
        for rerun_regex in rerun_errors:
            try:
                if re.search(rerun_regex, report.longrepr.reprcrash.message):
                    return False
            except AttributeError:
                if re.search(rerun_regex, report.longreprtext):
                    return False

    if rerun_except_errors:
        for rerun_regex in rerun_except_errors:
            if not re.search(rerun_regex, report.longrepr.reprcrash.message):
                return False

    return True


def _should_not_rerun(item, report, reruns):
    xfail = hasattr(report, 'wasxfail')
    is_terminal_error = _should_hard_fail_on_error(item.session.config, report)
    condition = get_reruns_condition(item)
    return item.execution_count > reruns or not report.failed or xfail or is_terminal_error or not condition


def is_master(config):
    return not (hasattr(config, 'workerinput') or hasattr(config, 'slaveinput'))


def show_rerun(terminalreporter, lines):
    rerun = terminalreporter.stats.get('rerun')
    if rerun:
        for rep in rerun:
            pos = rep.nodeid
            lines.append(f'RERUN {pos}')


def works_with_current_xdist():
    """Return compatibility with installed pytest-xdist version.
    When running tests in parallel using pytest-xdist < 1.20.0, the first
    report that is logged will finish and terminate the current node rather
    rerunning the test. Thus we must skip logging of intermediate results under
    these circumstances, otherwise no test is rerun.
    """
    try:
        d = importlib_metadata.distribution('pytest-xdist')
    except importlib_metadata.PackageNotFoundError:
        return None
    else:
        return parse_version(d.version) >= parse_version('1.20')


def get_expected_maxfail_count_per_run(item):
    service_name = item.config.getoption('games_service')
    is_proxy_run = item.config.getoption('animals_proxy_port')
    if 'admin_module' in item.nodeid:
        return DEFAULT_ADMIN_MAXFAIL_COUNT
    else:
        services_data = EXPECTED_SERVICE_MAXFAIL_PROXY if is_proxy_run else EXPECTED_SERVICE_MAXFAIL_RU
        return services_data.get(service_name, DEFAULT_GLOBAL_MAXFAIL_COUNT)


def log_and_check_failures(item, file_path):
    lock_path = f'{file_path}.lock'
    maxfail = item.session.config.getoption(
        'maxfail', DEFAULT_GLOBAL_MAXFAIL_COUNT
    ) or get_expected_maxfail_count_per_run(item)
    failures = 0

    with FileLock(lock_path):
        try:
            with open(file_path, 'a+') as f:
                # Записываем новую ошибку
                f.write('1')
                # Перемещаем указатель в начало для чтения
                f.seek(0)
                # Читаем текущее количество ошибок
                failures = len(f.read())
        except Exception as e:
            print(f'Error handling failures file: {e}')

    # Проверяем, достигнут ли лимит
    if failures >= maxfail:
        # Останавливаем все воркеры с тестами
        item.session.shouldstop = f'Stopping due to maxfail={maxfail} reached ({failures} failures)'


def cleanup_file(file_path):
    try:
        if os.path.exists(file_path):
            os.unlink(file_path)
    except Exception as e:
        print(f'Error during {file_path} cleanup: {e}')


def get_markers_rules_from_file():
    with open('data/markers.json') as f:
        marker_rules = json.load(f)
    return marker_rules


def get_available_markers(marker_rules):
    # Получаем все уникальные маркеры из правил
    return {rule['marker'] for rule in marker_rules if 'marker' in rule}


def mark_tests_by_patterns(items: list, filter_by_marker: str) -> None:
    marker_rules = get_markers_rules_from_file()
    available_markers = get_available_markers(marker_rules)

    if not any(marker in filter_by_marker for marker in available_markers):
        return  # Ничего не делаем, если ни один маркер не совпадает с filter_by_marker

    for item in items:
        for rule in marker_rules:
            expected_pattern = rule.get('pattern')
            not_pattern = rule.get('not_pattern')

            # Проверяем соответствие положительному паттерну (если он есть)
            pattern_match = not expected_pattern or expected_pattern in item.nodeid

            # Проверяем соответствие отрицательному паттерну (если он есть)
            not_pattern_match = not not_pattern or not (not_pattern in item.nodeid)

            # Если оба условия выполнены, добавляем маркер
            if pattern_match and not_pattern_match:
                item.add_marker(rule['marker'])
