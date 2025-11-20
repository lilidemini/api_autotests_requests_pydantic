import allure
import pytest

from common.core.resource_availability.helpers import ResourceAvailability

from distribution_interface.backend.core.resource_availability.test_data import ResourcesTestData


@allure.id(567172)
@allure.title("Проверка доступа {endpoint} для партнера УДД с ролью {role.value}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("role", "endpoint"), ResourcesTestData.PARTNER.get_resources(), scope="session"
)
def test_check_availability_resource_for_partner(
    get_partner_client_to_check_ra, role, endpoint
):
    api_client = get_partner_client_to_check_ra
    ResourceAvailability(api_client=api_client).check_availability(
        endpoint=endpoint, role=role
    )
