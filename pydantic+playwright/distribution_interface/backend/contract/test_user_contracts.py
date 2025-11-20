import allure
import pytest

from common.assessor.test_data import FormTypeLabel
from common.contract.helpers import Contract
from common.contract.test_data import (
    ContractsStatus,
    Residency,
)
from common.registration.models import TypePlace
from common.services.test_data import Service
from common.users.helpers import Users


@allure.id(754760)
@allure.title(
    "Проверка договоров пользователя для сервиса {service.name} в статусе {status} на языке {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("service", Service.get_actual_services())
@pytest.mark.parametrize("status", ContractsStatus.get_statuses())
def test_check_user_contracts(get_user_with_contract, lang, service, status):
    api_client, user = get_user_with_contract
    Contract(api_client=api_client, fake_login=user, lang=lang).verify_user_contracts(
        service=service, status=status
    )


@allure.id(759875)
@allure.title(
    "Проверка договоров приглашенного пользователя на языке {lang} (резидент = {residency})"
)
@pytest.mark.smoke
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("residency", Residency.get_options())
def test_check_invited_user_contracts(get_invited_user_with_contract, lang, residency):
    api_client, user = get_invited_user_with_contract
    Contract(
        api_client=api_client, fake_login=user, lang=lang
    ).verify_invited_user_contracts(is_resident=residency)


@allure.id(804826)
@allure.title(
    "Проверка отображения только нужных договоров, при наличии договора с CPA"
)
@pytest.mark.smoke
@pytest.mark.parametrize("services", [[Service.MARKET, Service.CPA]])
def test_check_contracts_with_cpa(get_user_with_active_contracts, services):
    api_client, user = get_user_with_active_contracts
    market_service, cpa_service = services
    contracts_service_ids = [
        contract.service_id
        for contract in Contract(api_client=api_client, fake_login=user).get_contracts()
    ]
    assert (
        market_service in contracts_service_ids
    ), f"Не найден контракт для сервиса - {market_service}"
    assert (
        cpa_service not in contracts_service_ids
    ), f"Найден контракт для сервиса - {cpa_service}"


@allure.id(804825)
@allure.title("Проверка отсутствия договоров, при наличии договора только с CPA")
@pytest.mark.smoke
@pytest.mark.parametrize("service", [Service.CPA])
def test_check_contracts_only_with_cpa(get_user_with_active_contract, service):
    api_client, user = get_user_with_active_contract
    assert not Contract(
        api_client=api_client, fake_login=user
    ).get_contracts(), "Найден контракт для CPA"


@allure.id(802369)
@allure.title("Проверка возможности поменять ставку НДС")
@pytest.mark.parametrize(
    ("service", "form_type"), [(Service.MARKET, FormTypeLabel.OFFER)]
)
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.CONTENT_SITE)])
def test_clids_generation_with_no_contract_autogen(
    get_user_with_processed_documents, service, form_type, additional_params
):
    api_client, user = get_user_with_processed_documents
    Users(api_client=api_client, fake_login=user.login).check_set_vat_rate()
