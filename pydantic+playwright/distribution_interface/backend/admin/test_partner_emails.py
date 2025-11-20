import allure
import pytest

from common.admin.emails.helpers import Emails
from common.admin.emails.test_data import Scenario
from common.assessor.enums import StTransition
from common.assessor.test_data import FormTypeLabel
from common.contract.test_data import ContractsStatus
from common.registration.models import TypePlace
from common.services.test_data import Service
from flaky import flaky


@allure.id(834370)
@allure.title("Проверка отправки писем для нового пользователя")
@pytest.mark.parametrize(
    ("service", "form_type"), [(Service.GAMES, FormTypeLabel.OFFER)]
)
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.CONTENT_SITE)])
@flaky(max_runs=2)
def test_emails_for_generated_user(
    get_user_with_processed_documents, additional_params, service, form_type
):
    api_client, user = get_user_with_processed_documents
    Emails(fake_login=user.login, api_client=api_client).verify_emails(
        scenarios=[
            Scenario.VERIFICATION_APPROVED,
            Scenario.PLACE_ON_MODERATION,
            Scenario.PLACE_AFTER_APPROVE,
        ],
        service=service,
    )


@allure.id(834369)
@allure.title("Проверка писем у существующего пользователя")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "service",
    [Service.MARKET, Service.TRAVEL, Service.TAXI, Service.GAMES],
)
@pytest.mark.parametrize("status", [ContractsStatus.ACTIVE])
@flaky(max_runs=2)
def test_emails_for_existing_user(get_user_with_contract, service, status):
    api_client, user = get_user_with_contract
    Emails(fake_login=user, api_client=api_client).verify_emails(
        scenarios=Scenario.get_scenarios_by_service(service=service),
        service=service,
        with_wait=False,
        status=StTransition.AGREEMENT_CONCLUDED,
    )


@allure.id(835075)
@allure.title("Проверка письма об отклонении площадки у существующего пользователя")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("service", "form_type"), [(Service.MARKET, FormTypeLabel.OFFER)]
)
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.CONTENT_SITE)])
@flaky(max_runs=2)
def test_place_rejected_email(
    get_user_with_rejected_place, additional_params, service, form_type
):
    api_client, user = get_user_with_rejected_place
    Emails(fake_login=user, api_client=api_client).verify_emails(
        scenarios=[Scenario.PLACE_REJECTED],
        service=service,
        with_wait=False,
        status=StTransition.REJECTED,
    )
