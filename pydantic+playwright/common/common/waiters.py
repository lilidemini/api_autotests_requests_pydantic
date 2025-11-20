import time

from common.common.db_client import DbClient


def wait_for_value_not_empty_in_db(query: str, timeout: int = 150, step: int = 2):
    with DbClient() as db:
        return wait_for(lambda: db.get_first_value(query), timeout, step)


def wait_for_all_values_in_db(query: str, timeout: int = 150, step: int = 2):
    with DbClient() as db:
        wait_for(lambda: all(elem for elem in db.get_list(query=query)), timeout, step)


def wait_for_equals_in_db(
    query: str, expected_value: str | int, timeout: int = 150, step: int = 2
):
    with DbClient() as db:
        wait_for(lambda: db.get_first_value(query) == expected_value, timeout, step)


def wait_for(
    lambda_function, timeout: int = 150, step: int = 2, *, strict: bool = True
):
    timeout = time.time() + timeout
    while not lambda_function() and time.time() <= timeout:
        time.sleep(step)
    if strict:
        assert lambda_function(), "Ожидаемое условие не выполнено"
    return lambda_function()
