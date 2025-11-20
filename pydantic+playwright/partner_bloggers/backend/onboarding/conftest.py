import pytest

from common.onboarding.common.constants import TimelineStatus
from common.services.test_data import Service
from common.users.db_actions import PartnerBloggersUser


@pytest.fixture
def get_user_with_place_by_timeline(
    get_dev_client,
    *,
    is_trial: bool,
    timeline_status: TimelineStatus,
):
    user_with_place_by_timeline = PartnerBloggersUser.get_user_with_place_by_timeline_status(
        timeline_status=timeline_status, service=Service.CPA, is_trial=is_trial
    )
    if not user_with_place_by_timeline:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, *user_with_place_by_timeline
