import allure

from common.at_endpoints.helpers import AutotestUtils
from common.common.api_client import ApiClient
from common.common.base_models import PassportUserStructure
from common.core.clids.helpers import check_user_autogen_info
from common.services.test_data import Service
from common.users.db_actions import User


@allure.step("Проверка сгенерированных клидов пользователя в РСЯдБ")
def check_user_autogen_info_for_pb(
    api_client: ApiClient, user: PassportUserStructure, service: Service
):
    check_user_autogen_info(user=user, service=service)
    page_id = User(user).get_user_pages_id_by_service(service=service)[0]
    assert AutotestUtils(api_client=api_client).page_is_cpa(
        page_id=page_id
    ), f"Пейдж с page_id={page_id} не создан из РСЯдБ"
