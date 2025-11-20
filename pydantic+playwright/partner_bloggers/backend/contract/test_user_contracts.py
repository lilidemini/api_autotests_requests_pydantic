import allure
import pytest

from common.contract.helpers import Contract
from common.contract.test_data import ContractsStatus
from common.services.test_data import Service


@allure.id(784358)
@allure.title(
    "Проверка договоров пользователя для сервиса {service.name} в статусе {status} на языке {lang}"
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("service", Service.get_partner_bloggers_services())
@pytest.mark.parametrize("status", ContractsStatus.get_statuses())
def test_check_user_contracts(get_user_with_contract, lang, service, status):
    api_client, user = get_user_with_contract
    Contract(api_client=api_client, fake_login=user, lang=lang).verify_user_contracts(
        service=service, status=status
    )
