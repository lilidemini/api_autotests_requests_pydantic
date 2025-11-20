import allure
import pytest

from common.core.resource_availability.helpers import ResourceAvailability

from distribution_interface.backend.core.resource_availability.test_data import ResourcesTestData


@allure.id(567163)
@allure.title("Проверка доступа {endpoint} для менеджера с ролью {role.value}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("role", "endpoint"), ResourcesTestData.MANAGER.get_resources(), scope="session"
)
def test_check_availability_resource_manager(get_manager_client, role, endpoint):
    api_client = get_manager_client
    ResourceAvailability(api_client=api_client).check_availability(
        endpoint=endpoint, role=role
    )
