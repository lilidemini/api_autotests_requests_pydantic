import allure
import pytest

from common.common.base_enums import FormType
from common.registration.models import ServiceSelfBranch
from common.services.test_data import Service
from common.users.db_actions import User


@pytest.fixture
def get_user_with_service(branch: ServiceSelfBranch):
    with allure.step("Получение пользователя для проверки регистрационного промо"):
        login = User.get_user_by_added_service(service=Service[branch.name])
        if not login:
            pytest.skip("Не найден подходящий пользователь")
    return login


@pytest.fixture
def get_user_with_specific_form_type(
    promo_branch: ServiceSelfBranch, form_type_id: FormType
):
    with allure.step(
        f"Получение пользователя для проверки регистрационного промо с типом партнера {form_type_id}"
    ):
        login = User.get_user_by_specific_form_type(
            promo_service=Service[promo_branch.name],
            form_type_id=form_type_id,
        )
        if not login:
            pytest.skip("Не найден подходящий пользователь")
    return login
