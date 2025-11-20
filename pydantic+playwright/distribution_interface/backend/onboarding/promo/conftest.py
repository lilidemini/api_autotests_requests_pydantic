import allure
import pytest

from common.common.base_enums import FormType
from common.common.db_client import DbClient
from common.pg_queries.queries import PromoQueries
from common.services.test_data import Service
from common.users.db_actions import User


def clear_user_promo(
    login: str,
) -> None:
    with DbClient() as db:
        if ids := db.get_list(
            query=PromoQueries.GET_NOTIFICATION.get_query(login=login)
        ):
            with allure.step(f"Очистка данных пользователя {login} после тестирования"):
                db.cursor.execute(
                    query=PromoQueries.DELETE_NOTIFICATION.get_query(
                        ids=",".join(str(_id) for _id in ids)
                    )
                )


@pytest.fixture
def get_user_for_check_promo(
    services: list[Service], form_type_id: FormType, promo_service: Service
):
    with allure.step("Получение пользователя для проверки промо"):
        login = User.get_user_with_contract_for_check_promo(
            services=services, form_type_id=form_type_id, promo_service=promo_service
        )
        if not login:
            pytest.skip("Не найден подходящий пользователь")
    yield login
    clear_user_promo(login=login)


@pytest.fixture
def get_user_with_terminated_contract_for_check_promo(
    services: list[Service], form_type_id: FormType, promo_service: Service
):
    with allure.step(
        "Получение пользователя для проверки промо с расторженным договором"
    ):
        login = User.get_user_with_terminated_contract_for_check_promo(
            services=services,
            promo_service=promo_service,
            form_type_id=form_type_id,
        )
        if not login:
            pytest.skip("Не найден подходящий пользователь")
    yield login
    clear_user_promo(login=login)
