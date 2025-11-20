from http import HTTPStatus

import allure
import pytest

from distribution_interface.backend.external.constants import (
    WRONG_ID,
    WRONG_VALUE,
    ErrorMessages,
)
from distribution_interface.backend.external.users_external.helpers import UsersExternal


@allure.id(852370)
@allure.title("Проверка существования пользователя в БД")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [{}])
def test_exists(get_registered_user_for_external, additional_params):
    api_client, user = get_registered_user_for_external
    exists = UsersExternal(
        api_client=api_client, fake_login=user.login
    ).check_user_exist()
    assert exists.exists, "Пользователь не существует в БД"


@allure.id(852367)
@allure.title("Проверка отсутствия пользователя в БД")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [{}])
def test_not_exists(get_registered_user_for_external, additional_params):
    api_client, user = get_registered_user_for_external
    exists = UsersExternal(
        api_client=api_client, fake_login=user.login
    ).check_user_exist(uid=WRONG_ID)
    assert not exists.exists, "Пользователь существует в БД"


@allure.id(852365)
@allure.title("Проверка существования пользователя в БД с неверным UID")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [{}])
def test_exists_negative(get_registered_user_for_external, additional_params):
    api_client, user = get_registered_user_for_external
    response = UsersExternal(
        api_client=api_client, fake_login=user.login
    ).check_user_exist(uid=WRONG_VALUE, status_code=HTTPStatus.INTERNAL_SERVER_ERROR)
    assert response["data"] == ErrorMessages.WRONG_EXISTS.format(
        uid=WRONG_VALUE
    ), "Неверное сообщение об ошибке"
