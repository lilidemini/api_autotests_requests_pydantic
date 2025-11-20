from http import HTTPStatus

import allure
import pytest

from common.common.roles import Role
from common.core.resource_availability.helpers import ResourceAvailability
from common.core.resource_availability.test_data import Resources
from common.services.test_data import Service

from distribution_interface.backend.core.resource_availability.test_data import ResourcesTestData


@allure.id(567143)
@allure.title(
    "Проверка доступа {endpoint} для партнера оффертника с ролью {role.value}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("role", "service", "endpoint"),
    ResourcesTestData.OFFER_PARTNER.get_full_resources(),
    scope="session",
)
def test_check_availability_resource_for_offer_partner(
    get_user_client_to_check_ra, role, service, endpoint
):
    api_client = get_user_client_to_check_ra
    ResourceAvailability(api_client=api_client).check_availability(
        endpoint=endpoint, role=role
    )


@allure.id(804828)
@allure.title(
    "Проверка доступа к контрактам для партнера оффертника, при наличии договора с CPA"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "status_code"),
    [
        ([Service.MARKET, Service.CPA], HTTPStatus.OK),
        ([Service.CPA], HTTPStatus.FORBIDDEN),
    ],
    scope="session",
)
def test_check_contracts_with_cpa_availability(
    get_partner_with_active_contracts, services, status_code
):
    api_client = get_partner_with_active_contracts
    ResourceAvailability(api_client=api_client).check_availability(
        endpoint=Resources.FINANCE, role=Role.PARTNER_CPA, status_code=status_code
    )
