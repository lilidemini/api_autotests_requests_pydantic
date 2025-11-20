import allure
import pytest

from common.core.resource_availability.helpers import ResourceAvailability
from partner_bloggers.backend.resource_availability.test_data import ResourcesTestData


@pytest.mark.smoke
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize(
    ("role", "form_type", "endpoint"),
    ResourcesTestData.OFFER_PARTNER.get_resources(),
    scope="session",
)
@allure.id(804385)
@allure.title(
    "Проверка доступа {endpoint} для партнера оффертника с ролью {role.value}"
)
def test_check_availability_resource_for_offer_partner(
    get_api_client_for_user_by_form_type, role, form_type, endpoint
):
    api_client = get_api_client_for_user_by_form_type
    ResourceAvailability(api_client=api_client).check_availability(
        endpoint=endpoint, role=role
    )


@pytest.mark.smoke
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize(
    ("role", "endpoint"),
    ResourcesTestData.TRIAL_OFFER_PARTNER.get_resources(),
    scope="session",
)
@allure.id(804387)
@allure.title(
    "Проверка доступа {endpoint} для триального партнера оффертника с ролью {role.value}"
)
def test_check_availability_resource_for_trial_partner(
    get_api_client_for_user_by_role, role, endpoint
):
    api_client = get_api_client_for_user_by_role
    ResourceAvailability(api_client=api_client).check_availability(
        endpoint=endpoint, role=role
    )
