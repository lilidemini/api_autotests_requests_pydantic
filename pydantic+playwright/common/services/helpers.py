from enum import Enum

from common.common.api_client import ApiClient
from common.services.models import ServicesListModelResponse
from config import conf


class ServicesEndpoints(Enum):
    GET_SERVICES = "/audi/services/"


class Services:
    def __init__(self, api_client: ApiClient, fake_login: str) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.additional_params = dict(session_id=f"fakesession:{fake_login}")

    def get_list_of_services(self) -> ServicesListModelResponse:
        return ServicesListModelResponse(
            **self.api.get(
                path=ServicesEndpoints.GET_SERVICES.value,
                headers=self.api.get_headers,
                additional_params=self.additional_params,
            ).json()
        )
