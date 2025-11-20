from enum import Enum
from typing import Any

import allure

from common.common.api_client import (
    ApiClient,
    Headers,
)
from common.common.roles import Role
from common.core.resource_availability.test_data import Resources
from config import conf


class ResourceAvailabilityEndpoints(Enum):
    BASE_URL = "/v2/{endpoint}/"


class ResourceAvailability:
    def __init__(self, api_client: ApiClient) -> None:
        self.api = api_client
        self.api.base_url = conf.base_url

    def check_availability(
        self, endpoint: Resources, role: Role, **kwargs: Any
    ) -> None:
        with allure.step(f"Проверка доступа к {endpoint.value} с ролью {role.value}"):
            path = ResourceAvailabilityEndpoints.BASE_URL.value.format(
                endpoint=endpoint.value
            )
            self.api.get(
                path=path,
                headers=Headers.HTML_TYPE.value,
                without_error_message=True,
                **kwargs,
            )
            assert (
                path in self.api.latest_request.url
            ), f"Выполнен редирект на страницу {self.api.latest_request.url}"
