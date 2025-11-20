import allure
import pytest

from common.assessor.test_data import FormTypeLabel
from common.contract.helpers import Contract
from common.core.clids.helpers import (
    check_user_autogen_info,
    get_autogen_info,
    validate_autogen_info,
)
from common.core.clids.test_data import ExpectedAutogenData
from common.registration.models import TypePlace
from common.services.test_data import Service


@allure.id(34207)
@allure.title(
    "Проверка правильности генерации шаблона автогена для сервиса - {expected_structure.name}"
)
@pytest.mark.parametrize(
    "expected_structure",
    ExpectedAutogenData.get_all_expected_autogen_data(),
)
def test_check_autogen_template(expected_structure):
    actual_structure = get_autogen_info(Service[expected_structure.name].value)
    validate_autogen_info(actual_structure, expected_structure)


@allure.id(691249)
@allure.title("Проверка генерации клидов для сервисов с триальным периодом")
@pytest.mark.parametrize("service", Service.get_trial_services())
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.CONTENT_SITE)])
@pytest.mark.no_rerun
def test_clids_generation_for_trial(
    get_user_with_connected_program, additional_params, service
):
    _, user = get_user_with_connected_program
    check_user_autogen_info(user=user, service=service)


@allure.id(692932)
@allure.title("Проверка генерации клидов для сервисов без автоподписания договора")
@pytest.mark.parametrize(
    ("service", "form_type"), [(Service.GAMES, FormTypeLabel.OFFER)]
)
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.CONTENT_SITE)])
@pytest.mark.no_rerun
def test_clids_generation_with_no_contract_autogen(
    get_user_with_processed_documents, additional_params, service, form_type
):
    api_client, user = get_user_with_processed_documents
    Contract(api_client=api_client, service=service).submit_contract(login=user.login)
    check_user_autogen_info(user=user, service=service)


@allure.id(692933)
@allure.title("Проверка генерации клидов для сервисов c автоподписанием договора")
@pytest.mark.parametrize(
    "service", [Service.MAIL360, Service.MARKET_B2B, Service.PREMIUM_360]
)
@pytest.mark.parametrize(
    ("additional_params", "form_type"),
    [(dict(type_place=TypePlace.CONTENT_SITE), FormTypeLabel.OFFER)],
)
@pytest.mark.no_rerun
def test_clids_generation_with_contract_autogen(
    get_user_with_processed_documents, additional_params, service, form_type
):
    _, user = get_user_with_processed_documents
    check_user_autogen_info(user=user, service=service)
