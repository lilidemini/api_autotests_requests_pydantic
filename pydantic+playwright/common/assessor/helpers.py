from __future__ import annotations

import time

from enum import Enum
from typing import Any

import allure

from common.assessor.enums import (
    ModerationStatus,
    StTransition,
)
from common.assessor.test_data import (
    FormTypeLabel,
    service_to_user_mapper,
)
from common.at_endpoints.helpers import AutotestUtils
from common.common.api_client import ApiClient
from common.common.db_client import DbClient
from common.common.roles import Role
from common.common.waiters import (
    wait_for,
    wait_for_all_values_in_db,
    wait_for_value_not_empty_in_db,
)
from common.pg_queries.queries import (
    AssessorQueries,
    CommonQueries,
)
from common.places.models import (
    EmptyPlaceStructure,
    PlacesStructure,
)
from common.services.test_data import Service
from config import conf
from partner_bloggers.backend.posts.constants import PostStatus
from partner_bloggers.backend.posts.models import RejectReasons
from partner_bloggers.backend.posts.test_data import PostRejectReasons


class AssessorEndpoints(Enum):
    CHANGE_STATUS_IN_ST = "/assessors/signup/action/"
    CHECK_OWNERSHIP = "/assessors/signup/ownership_check/"
    FILL_SIGNUP_FORM = "/assessors/signup/fill_new/"
    SET_TIMELINE_STATE = "/assessors/signup/set_timeline_state/"
    UPDATE_POST_STATUS = "/cpa/cpa_posts/{salted_post_id}/update_status/"


class Assessor:
    def __init__(self, api_client: ApiClient, lang: str | None = None) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.fake_login = conf.users.administrator.login
        self.lang = lang or "RU"
        self.additional_params = dict(
            session_id=f"fakesession:{self.fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @property
    def utils(self):
        return AutotestUtils(self.api)

    @allure.step("Изменение статуса на {transition} тикету {st_ticket_id}")
    def change_status_in_startrek(
        self, st_ticket_id: str, transition: StTransition, service: Service | str
    ) -> None:
        self.api.post(
            path=AssessorEndpoints.CHANGE_STATUS_IN_ST.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json={
                "ticket_id": st_ticket_id,
                "login": service_to_user_mapper(service),
                "transition": transition.value,
            },
        )

    @staticmethod
    @allure.step("Ожидание создания тикетов")
    def wait_ticket_ids(places_links: list[str, ...]) -> list[str, ...]:
        query = AssessorQueries.TICKET_ID.get_query(
            places_links_str=", ".join(places_links)
        )
        wait_for_all_values_in_db(query, timeout=60)
        with DbClient() as db:
            return db.get_list(query=query)

    @allure.step("Подтверждение площадки {place_link}")
    def confirm_place_ownership(
        self, place_link: str, user_login: str, **kwargs
    ) -> None:
        self.utils.process_ticket_tasks(user_login)
        st_ticket_id = self.wait_ticket_ids([place_link])[0]
        assert st_ticket_id, f"не найден тикет для площадки {place_link}"
        return self.api.post(
            path=AssessorEndpoints.CHECK_OWNERSHIP.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json={
                "ticket_id": st_ticket_id,
            },
            **kwargs,
        )

    @allure.step(
        "Подтверждение тикета на сервис {service} для пользователя {user_login}"
    )
    def approve_st_ticket(
        self, user_login: str, service: Service | str, place_info: PlacesStructure
    ) -> None:
        st_ticket_id = wait_for_value_not_empty_in_db(
            query=AssessorQueries.TICKET_ID_BY_USER.get_query(
                user_login=user_login, service=service, place_name=place_info.name
            )
        )
        assert (
            st_ticket_id
        ), f"не найден тикет для подтверждения на сервис {service.name}"
        if Service.with_auto_approve(service=service):
            time.sleep(5)
            return
        self.check_moderation_status(st_ticket_id, place_info)
        self.change_status_in_startrek(
            st_ticket_id=st_ticket_id, service=service, transition=StTransition.ACCEPTED
        )

    @staticmethod
    @allure.step("Ожидание завершения review для {place_name}")
    def check_review(place_name: str, service: Service):
        review_result = wait_for_value_not_empty_in_db(
            query=AssessorQueries.REVIEW_RESULT.get_query(
                place_name=place_name, service_id=service.value
            ),
            timeout=500,
        )
        assert (
            review_result
        ), f"не получены результаты review {review_result} для {place_name}"

    @allure.step("Заполнение анкеты с типом {form_type} для пользователя {user_login}")
    def fill_signup_form(
        self, user_login, form_type: FormTypeLabel = FormTypeLabel.OFFER_SELF_EMPLOYED
    ):
        self.api.post(
            path=AssessorEndpoints.FILL_SIGNUP_FORM.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json={
                "login": user_login,
                "form_type": form_type.value,
            },
        )

    @staticmethod
    def add_role(role: Role, login: str) -> None:
        with allure.step(f"Добавление роли {role.value}"), DbClient() as db:
            user_id = db.get_first_value(
                query=AssessorQueries.USER_ID.get_query(login=login)
            )
            role_id = db.get_first_value(
                query=AssessorQueries.ROLE_ID.get_query(role=role.value)
            )
            db.cursor.execute(
                query=AssessorQueries.INSERT_RIGHTS_MROLEUSER.get_query(
                    role_id=role_id, user_id=user_id
                )
            )

    @allure.step("Процесс оферты для тикета на модерацию")
    def process_moderation(
        self,
        user_login: str,
        service: Service | str,
        place_info: EmptyPlaceStructure | PlacesStructure,
    ) -> None:
        st_ticket_id = self.wait_for_place_ready_for_moderation(
            user_login, service, place_info
        )
        assert st_ticket_id, f"не найден тикет на модерацию пользователя {user_login}"
        self.utils.accept_moderation(st_ticket_id)

    @allure.step("Ожидание пока площадка будет готова к модерации")
    def wait_for_place_ready_for_moderation(
        self, user_login: str, service: Service | str, place_info: EmptyPlaceStructure
    ) -> str:
        self.utils.process_ticket_tasks(user_login)
        ticket_id = wait_for_value_not_empty_in_db(
            query=AssessorQueries.TICKET_ID_BY_USER.get_query(
                user_login=user_login, service=service, place_name=place_info.link
            )
        )
        self.check_moderation_status(ticket_id, place_info)
        return ticket_id

    @staticmethod
    @allure.step("Ожидание корректного статуса модерации")
    def check_moderation_status(ticket_id: str, place_info: EmptyPlaceStructure):
        query = CommonQueries.MODERATION_STATUS.get_query(ticket_id=ticket_id)
        moderation_status = wait_for_value_not_empty_in_db(query=query)
        assert moderation_status, f"Статус модерации - {moderation_status}"
        with DbClient() as db:
            assert wait_for(
                lambda: db.get_first_value(query=query)
                in ModerationStatus.get_moderation_statuses()
            ), f"Площадка не готова к модерации: place_id={place_info.id}, ticket={ticket_id}"

    @allure.step("Процесс оферты для тикета на проверку документов")
    def process_documents(self, user_login: str):
        st_ticket_id = wait_for_value_not_empty_in_db(
            query=AssessorQueries.DOCUMENT_TICKET.get_query(user_login=user_login)
        )
        assert (
            st_ticket_id
        ), f"не найден тикет на проверку документов пользователя {user_login}"

    @allure.title("Изменить шаг таймлайна")
    def set_timeline_state(self, place_id: int, service_name: str, timeline_state: int):
        self.api.post(
            path=AssessorEndpoints.SET_TIMELINE_STATE.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json={
                "place_id": place_id,
                "service_name": service_name,
                "timeline_state": str(timeline_state),
            },
        )

    @allure.step("Ожидание тикета на модерацию площадки")
    def wait_ticket_on_place_moderation(
        self, user_login: str, service: Service, place_id: int
    ) -> str:
        return wait_for_value_not_empty_in_db(
            query=AssessorQueries.TICKET_ID_BY_PLACE_ID.get_query(
                user_login=user_login, service=service, place_id=place_id
            )
        )

    @allure.step("Модерация поста в статус {status}")
    def moderate_post(
        self,
        salted_post_id: str,
        status: PostStatus,
        reject_reasons: list[RejectReasons] | None = None,
    ):
        payload = {"status": status}
        if status == PostStatus.REJECTED:
            reject_reasons = reject_reasons or [PostRejectReasons.NO_ADVERTISING_PHRASE]
            reject_reasons_ids = {
                "reject_reasons": [rejection.value.id for rejection in reject_reasons]
            }
            payload = payload | reject_reasons_ids
        self.api.post(
            path=AssessorEndpoints.UPDATE_POST_STATUS.value.format(
                salted_post_id=salted_post_id
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=payload,
        )
