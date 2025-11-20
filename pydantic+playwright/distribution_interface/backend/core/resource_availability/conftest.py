import pytest

from common.common.api_client import ApiClient
from common.common.roles import Role
from common.services.test_data import Service
from common.users.db_actions import User
from conf_func import f_get_admin_with_fake_login


@pytest.fixture(scope="session")
def get_user_client_to_check_ra(
    role: Role, service: Service, lang: str = "ru"
) -> ApiClient:
    user = User.get_user_by_role_and_service(role=role, service=service)
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return f_get_admin_with_fake_login(user=user, lang=lang)


@pytest.fixture(scope="session")
def get_partner_client_to_check_ra(role: Role, lang: str = "ru") -> ApiClient:
    user = User.get_partner_by_role(role=role)
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    return f_get_admin_with_fake_login(user=user, lang=lang)
