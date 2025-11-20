import allure
import pytest

from common.registration.models import TypePlace
from common.services.test_data import Service
from partner_bloggers.backend.clids.helpers import check_user_autogen_info_for_pb


@pytest.mark.parametrize("service", [Service.CPA])
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.TELEGRAM)])
@allure.id(810416)
@allure.title(
    "Проверка генерации клидов для сервиса {service.name} с триальным периодом"
)
def test_clids_generation_for_trial(
    get_user_with_confirmed_place, additional_params, service
):
    api_client, user = get_user_with_confirmed_place
    check_user_autogen_info_for_pb(api_client=api_client, user=user, service=service)


@pytest.mark.parametrize("service", [Service.CPA])
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.VK_GROUP)])
@allure.id(810415)
@allure.title(
    "Проверка генерации клидов для сервиса {service.name} c автоподписанием договора"
)
def test_clids_generation_with_contract_autogen(
    get_user_with_processed_documents, additional_params, service
):
    api_client, user = get_user_with_processed_documents
    check_user_autogen_info_for_pb(api_client=api_client, user=user, service=service)
