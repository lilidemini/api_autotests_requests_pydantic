import pytest

from common.assessor.test_data import FormTypeLabel
from common.common.api_client import ApiClient
from common.common.roles import Role
from common.users.db_actions import User
from conf_func import f_get_admin_with_fake_login


@pytest.fixture(scope="session")
def get_api_client_for_user_by_form_type(
    role: Role, form_type: FormTypeLabel, lang: str = "ru"
) -> ApiClient:
    user = User.get_user_by_role_and_form_type(role=role, form_type=form_type)
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return f_get_admin_with_fake_login(user=user, lang=lang)


@pytest.fixture(scope="session")
def get_api_client_for_user_by_role(role: Role, lang: str = "ru") -> ApiClient:
    user = User.get_user_by_role(role=role)
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return f_get_admin_with_fake_login(user=user, lang=lang)
