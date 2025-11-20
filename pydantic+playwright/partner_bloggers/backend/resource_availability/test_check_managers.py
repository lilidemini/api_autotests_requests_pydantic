import allure
import pytest

from common.core.resource_availability.helpers import ResourceAvailability
from partner_bloggers.backend.resource_availability.test_data import ResourcesTestData


@pytest.mark.smoke
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize(
    ("role", "endpoint"), ResourcesTestData.MANAGER.get_resources(), scope="session"
)
@allure.id(804388)
@allure.title("Проверка доступа {endpoint} для менеджера с ролью {role.value}")
def test_check_availability_resource_manager(get_manager_client, role, endpoint):
    api_client = get_manager_client
    ResourceAvailability(api_client=api_client).check_availability(
        endpoint=endpoint, role=role
    )
