import allure
import pytest

from common.core.resource_availability.helpers import ResourceAvailability
from partner_bloggers.backend.resource_availability.test_data import ResourcesTestData


@pytest.mark.smoke
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize(
    ("role", "endpoint"), ResourcesTestData.ADMIN.get_resources(), scope="session"
)
@allure.id(804386)
@allure.title("Проверка доступа {endpoint} для администратора с ролью {role.value}")
def test_check_availability_resource_admin(get_admin_client, role, endpoint):
    api_client = get_admin_client
    ResourceAvailability(api_client=api_client).check_availability(
        endpoint=endpoint, role=role
    )
