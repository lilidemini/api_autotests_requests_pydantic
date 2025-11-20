from enum import Enum
from typing import Any

from common.common.api_client import ApiClient
from config import conf


class AutotestEndpoints(Enum):
    PROCESSING_TICKET_TASKS = "/at_endpoints/processing_ticket_tasks/"
    ACCEPT_MODERATION = "/at_endpoints/accept_by_legacy_moderation/"
    GET_PAGE_IS_CPA = "/at_endpoints/get_page_attr_is_cpa/?page_id={page_id}"


class AutotestUtils:
    def __init__(self, api_client: ApiClient) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.fake_login = conf.users.administrator.login
        self.additional_params = dict(session_id=f"fakesession:{self.fake_login}")

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    def process_ticket_tasks(self, user_login: str):
        self.api.post(
            path=AutotestEndpoints.PROCESSING_TICKET_TASKS.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json={"user_login": user_login},
        )

    def accept_moderation(self, ticket_id: str):
        self.api.post(
            path=AutotestEndpoints.ACCEPT_MODERATION.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json={"ticket_id": ticket_id},
        )

    def page_is_cpa(self, page_id: int) -> bool:
        return (
            self.api.get(
                path=AutotestEndpoints.GET_PAGE_IS_CPA.value.format(page_id=page_id),
                headers=self.get_headers,
                additional_params=self.additional_params,
            )
            .json()
            .get("data", {})
            .get("is_cpa", False)
        )
