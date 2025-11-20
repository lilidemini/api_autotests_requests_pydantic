from http import HTTPStatus

import allure
import pytest

from common.core.clids.constants import ErrorMessages
from common.core.clids.helpers import ClidsApi
from common.core.clids.test_data import (
    Dimensions,
    Filters,
)
from common.services.test_data import Service


@allure.id(856791)
@allure.title("Проверка получения отчета по клидам")
@pytest.mark.parametrize("service", [Service.MARKET])
@pytest.mark.parametrize(
    "dimensions",
    [
        Dimensions.get_all(),
        [Dimensions.CLID, Dimensions.CLID_TYPE_ID],
    ],
)
@pytest.mark.parametrize(
    "filters",
    [
        Filters.get_all(),
        [Filters.LOGIN, Filters.CLID_TYPE],
    ],
)
def test_report_clids(get_user_with_active_contract, service, dimensions, filters):
    api_client, login = get_user_with_active_contract
    ClidsApi(api_client=api_client, fake_login=login).check_report_clids(
        service=service, dimensions=dimensions, filters=filters
    )


@allure.id(856795)
@allure.title("Проверка получения отчета по клидам с пустыми фильтрами")
@pytest.mark.parametrize("service", [Service.MARKET])
def test_report_clids_empty_filters(get_user_with_active_contract, service):
    api_client, login = get_user_with_active_contract
    response = ClidsApi(api_client=api_client, fake_login=login).report_clids(
        service=service,
        dimensions=Dimensions.get_all(),
        filters=[],
        status_code=HTTPStatus.BAD_REQUEST,
    )
    assert ErrorMessages.FILTERS_REQUIRED.value in response["data"]


@allure.id(856796)
@allure.title("Проверка получения отчета с пустыми размерностями")
@pytest.mark.parametrize("service", [Service.MARKET])
def test_report_clids_empty_dimensions(get_user_with_active_contract, service):
    api_client, login = get_user_with_active_contract
    ClidsApi(api_client=api_client, fake_login=login).check_report_clids(
        service=service, dimensions=[], filters=Filters.get_all()
    )
