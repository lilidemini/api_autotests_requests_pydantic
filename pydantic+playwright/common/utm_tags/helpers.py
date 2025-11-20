from random import (
    choices,
    randint,
)

import allure

from common.common.db_client import DbClient
from common.common.utills import generate_random_string
from common.common.waiters import wait_for
from common.pg_queries.queries import CommonQueries
from common.registration.models import ServiceSelfBranch
from common.services.test_data import Service
from common.utm_tags.test_data import UtmTag
from psycopg2.extras import (
    RealDictCursor,
    RealDictRow,
)


class UtmTags:
    def __init__(
        self,
        fake_login: str,
    ) -> None:
        self.fake_login = fake_login

    @allure.step("Получение utm меток пользователя")
    def get_user_tags(self) -> RealDictRow:
        with DbClient(cursor_factory=RealDictCursor) as db:
            return db.select_all(
                query=CommonQueries.UTM_TAGS.get_query(login=self.fake_login)
            )[0]

    @allure.step("Ожидание проставления utm меток")
    def wait_for_tags(self, utm_tags: dict) -> RealDictRow:
        first_tag = next(iter(utm_tags.keys()))
        wait_for(lambda: self.get_user_tags()[first_tag], timeout=30)
        return self.get_user_tags()

    @allure.step("Проверка utm меток пользователя")
    def check_tags(self, utm_tags: dict):
        actual_tags = self.wait_for_tags(utm_tags)
        for tag, value in utm_tags.items():
            assert actual_tags[tag] == value, f"Значение метки {tag} не равно {value}"

    @allure.step("Проверка utm_service метки пользователя")
    def check_service_tag(self, branch: ServiceSelfBranch):
        actual_tags = self.get_user_tags()
        assert actual_tags[UtmTag.SERVICE.value] == str(
            Service.get_service_by_name(branch.name)
        ), "Значение utm_service не равно ожидаемому"

    @allure.step("Проверка, что метки не заполнены")
    def check_empty_tags(self, utm_tags: list[UtmTag]):
        actual_tags = self.get_user_tags()
        for tag in utm_tags:
            assert not actual_tags[tag.value], "Значение метки не пустое"

    @staticmethod
    def generate_tags() -> dict:
        custom_tags = UtmTag.get_custom_tags()
        selected_tags = choices(custom_tags, k=randint(1, len(custom_tags)))
        return {tag.value: generate_random_string() for tag in selected_tags}

    @staticmethod
    def generate_extra_tags() -> dict:
        return {
            f"utm_{generate_random_string()}": generate_random_string()
            for _ in range(randint(1, 5))
        }
