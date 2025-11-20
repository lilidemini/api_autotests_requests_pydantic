import allure

from common.admin.emails.models import EmailDbModel
from common.admin.emails.test_data import Scenario
from common.assessor.enums import StTransition
from common.common.api_client import ApiClient
from common.common.db_client import DbClient
from common.common.waiters import wait_for
from common.pg_queries.queries import AdminQueries
from common.places.helpers import Places
from common.services.test_data import Service
from common.users.db_actions import User
from psycopg2.extras import RealDictCursor

APP_ID = "application_id"
SUB_APP_ID = "sub_application_id"


class Emails:
    def __init__(
        self, api_client: ApiClient | None = None, fake_login: str | None = None
    ):
        self.api = api_client
        self.fake_login = fake_login

    @allure.step("Получение всех писем пользователя")
    def get_user_emails(self) -> list[EmailDbModel]:
        with DbClient(cursor_factory=RealDictCursor) as db:
            notifications = db.select_all(
                query=AdminQueries.USER_EMAILS.get_query(login=self.fake_login)
            )
        return [EmailDbModel(**notification) for notification in notifications]

    @allure.step("Получение писем со сценарием - {scenario}")
    def get_emails_by_scenario(self, scenario: Scenario) -> list[EmailDbModel]:
        return [
            email
            for email in self.get_user_emails()
            if email.scenario_type_id == scenario.value.scenario_type_id
        ]

    @allure.step("Получение письма со сценарием - {scenario}")
    def get_email_by_scenario(self, scenario: Scenario) -> EmailDbModel:
        emails = self.get_emails_by_scenario(scenario=scenario)
        assert emails, f"Письмо не найдено - {scenario.name}"
        return next(iter(emails))

    @allure.step("Ожидание письма со сценарием - {scenario}")
    def wait_for_email(self, scenario: Scenario) -> list[EmailDbModel]:
        return wait_for(lambda: self.get_emails_by_scenario(scenario=scenario))

    @allure.step("Проверка отправки писем")
    def verify_emails(
        self,
        scenarios: list[Scenario],
        service: Service,
        status: StTransition = StTransition.ACCEPTED,
        *,
        with_wait: bool = True,
    ):
        expected_emails = self.prepare_expected_emails(
            scenarios=scenarios, service=service, status=status
        )
        actual_emails = self.prepare_actual_emails(
            scenarios=scenarios, with_wait=with_wait
        )
        if not with_wait:
            for email in expected_emails:
                email.completed = None
            for email in actual_emails:
                email.completed = None
        assert all(
            expected_email in actual_emails for expected_email in expected_emails
        ), f"Письма не найдены {expected_emails} != {actual_emails}"

    @allure.step("Подготовка реально отправленных писем")
    def prepare_actual_emails(self, scenarios: list[Scenario], *, with_wait: bool):
        actual_emails = []
        for scenario in scenarios:
            emails = (
                self.wait_for_email(scenario=scenario)
                if with_wait
                else self.get_emails_by_scenario(scenario=scenario)
            )
            actual_emails.extend(emails)
        return actual_emails

    @allure.step("Подготовка ожидаемых писем")
    def prepare_expected_emails(
        self, scenarios: list[Scenario], service: Service, status: StTransition
    ):
        place_info = Places(
            api_client=self.api, fake_login=self.fake_login
        ).get_place_by_program(program=service.get_program_name(), status_slug=status)
        expected_emails = []
        for scenario in scenarios:
            expected_email = scenario.value
            if expected_email.params.get("place_id"):
                expected_email.params["place_id"] = place_info.id
            elif expected_email.params.get(APP_ID):
                expected_email.params[APP_ID] = User.get_application(
                    login=self.fake_login, place_info=place_info, service=service
                )[APP_ID]
            elif expected_email.params.get("sub_or_app_id"):
                expected_email.params.popitem()
                application = User.get_application(
                    login=self.fake_login, place_info=place_info, service=service
                )
                param = SUB_APP_ID if application["moderation_out"] else APP_ID
                expected_email.params[param] = application[param]
            expected_emails.append(expected_email)
        return expected_emails
