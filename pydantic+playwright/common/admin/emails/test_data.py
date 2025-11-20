from enum import Enum

from common.admin.emails.models import EmailDbModel
from common.services.test_data import Service


class Scenario(Enum):
    MARKET_FIRST_STEP = EmailDbModel(
        scenario_type_id=3,
        execution_rate=2,
        step=1,
    )
    PLACE_ON_MODERATION = EmailDbModel(
        scenario_type_id=5,
        execution_rate=1,
        step=1,
        completed=True,
        params={"application_id": "id"},
    )
    PLACE_AFTER_APPROVE = EmailDbModel(
        scenario_type_id=6,
        execution_rate=2,
        step=2,
        completed=False,
        params={"application_id": "id"},
    )
    PLACE_REJECTED = EmailDbModel(
        scenario_type_id=9,
        execution_rate=2,
        step=1,
        completed=True,
        params={"sub_or_app_id": "id"},
    )
    MARKET_TOOLS = EmailDbModel(
        scenario_type_id=7,
        execution_rate=1,
        step=3,
        completed=True,
        params={"application_id": "id"},
    )
    TAXI_WIDGET = EmailDbModel(
        scenario_type_id=20,
        execution_rate=1,
        step=1,
        completed=True,
        params={"application_id": "id"},
    )
    VERIFICATION_APPROVED = EmailDbModel(
        scenario_type_id=25,
        execution_rate=2,
        step=1,
        completed=True,
        params={"place_id": "id"},
    )

    @classmethod
    def get_scenarios_by_service(cls, service: Service):
        additional = []
        match service:
            case Service.MARKET:
                additional = [cls.MARKET_FIRST_STEP, cls.MARKET_TOOLS]
            case Service.TAXI:
                additional = [cls.TAXI_WIDGET]
        return [cls.PLACE_ON_MODERATION, cls.PLACE_AFTER_APPROVE, *additional]
