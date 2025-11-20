from collections.abc import Callable
from datetime import (
    datetime,
    timedelta,
)
from enum import Enum
from typing import Any

import allure

from common.common.api_client import ApiClient
from common.common.db_client import DbClient
from common.onboarding.promo.models import (
    PromoCancelResponse,
    PromoInfoResponse,
)
from common.onboarding.promo.test_data import (
    get_empty_structure,
    get_promo_info,
)
from common.pg_queries.queries import CommonQueries
from common.services.test_data import Service
from config import conf


class PromoInfoEndpoints(Enum):
    GET_PROMO_ONBOARDING_INFO = (
        "/notifications/notifications/get_promo/?data={location}"
    )
    CANCEL_CURRENT_PROMO = "/notifications/notifications/{promo_block_id}/close_promo/"


class PromoInfo:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str,
        lang: str | None = "ru",
        get_promo_function: Callable | None = None,
    ) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.lang = lang
        self.fake_login = fake_login
        self.additional_params = dict(
            session_id=f"fakesession:{self.fake_login}", lang=self.lang
        )
        self.get_promo_function = get_promo_function or get_promo_info

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение информации о промо блоке")
    def get_promo_info(self) -> PromoInfoResponse:
        return PromoInfoResponse(
            **self.api.get(
                path=PromoInfoEndpoints.GET_PROMO_ONBOARDING_INFO.value.format(
                    location='{"location":"onboarding", "place": "under_header"}',
                ),
                additional_params=self.additional_params,
            ).json()
        )

    @allure.step("Закрытие текущего промо окна")
    def cancel_current_promo_block(self, promo_block_id) -> PromoCancelResponse:
        return PromoCancelResponse(
            **self.api.post(
                path=PromoInfoEndpoints.CANCEL_CURRENT_PROMO.value.format(
                    promo_block_id=promo_block_id,
                ),
                additional_params=self.additional_params,
                headers=self.get_headers,
                data={},
            ).json()
        )

    @allure.step("Переход на следующий блок промо")
    def move_to_next_promo(self, current_promo_block):
        self.cancel_current_promo_block(promo_block_id=current_promo_block)
        with DbClient() as db:
            db.cursor.execute(
                query=CommonQueries.UPDATE_NOTIFICATIONS.get_query(
                    dt_readed=datetime.utcnow() - timedelta(hours=1),
                    login=self.fake_login,
                    current_promo_block=current_promo_block,
                )
            )

    @allure.step("Проверка отсутствия определенного промо блока по сервису")
    def check_invisible_promo_block(self, invisible_service: Service) -> None:
        current_promo_block = self.get_promo_info()
        first_elem = next(iter(current_promo_block.data), None)
        invisible_block = self.get_promo_function(
            temp_id=first_elem.id if first_elem else 0,
            service=invisible_service,
            lang=self.lang,
        )
        while current_promo_block != get_empty_structure():
            invisible_block.id = current_promo_block.data[0].id
            assert (
                current_promo_block.data[0] != invisible_block
            ), f"Получено промо для сервиса {invisible_service.name}, который должен быть скрыт {current_promo_block}"
            self.move_to_next_promo(current_promo_block=current_promo_block.data[0].id)
            current_promo_block = self.get_promo_info()

    @allure.step("Проверка наличия определенного промо блока по сервису")
    def check_visible_promo_block(self, visible_service: Service) -> None:
        current_promo_block = self.get_promo_info()
        first_elem = next(iter(current_promo_block.data), None)
        visible_block = self.get_promo_function(
            temp_id=first_elem.id if first_elem else 0,
            service=visible_service,
            lang=self.lang,
        )
        while current_promo_block != get_empty_structure():
            visible_block.id = current_promo_block.data[0].id
            if current_promo_block.data[0] == visible_block:
                return
            self.move_to_next_promo(current_promo_block=current_promo_block.data[0].id)
            current_promo_block = self.get_promo_info()
        raise AssertionError(f"Промо по сервису {visible_service.name} не найдено")

    @allure.step("Проверка отсутствия промо блоков")
    def check_empty_promo_block(self, structure: PromoInfoResponse) -> None:
        assert (
            structure == get_empty_structure()
        ), f"ожидалось отсутствие промо блока, \n но получен блок {structure}"

    @allure.step("Проверка промо блока для сервиса {promo_service}")
    def check_promo_block(
        self, promo_service: Service, actual_structure: PromoInfoResponse
    ) -> None:
        first_elem = next(iter(actual_structure.data), None)
        expected_structure = self.get_promo_function(
            service=promo_service,
            lang=self.lang,
            temp_id=first_elem.id if first_elem else 0,
        )
        assert (
            first_elem == expected_structure
        ), f"Получено промо {first_elem}, \n Ожидаемое промо {expected_structure}"

    @allure.step("Проверка отсутствия промо блока для сервиса {promo_service}")
    def check_promo_block_not_displayed(
        self, promo_service: Service, actual_structure: PromoInfoResponse
    ) -> None:
        first_elem = next(iter(actual_structure.data), None)
        expected_structure = self.get_promo_function(
            service=promo_service,
            lang=self.lang,
            temp_id=first_elem.id if first_elem else 0,
        )
        assert (
            first_elem != expected_structure
        ), f"Получено промо {first_elem}, \n ожидалось его отсутствие"
