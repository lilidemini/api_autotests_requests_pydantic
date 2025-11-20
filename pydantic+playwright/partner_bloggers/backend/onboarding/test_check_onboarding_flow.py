import allure
import pytest

from common.assessor.helpers import Assessor
from common.onboarding.common.constants import TimelineStatus
from common.places.helpers import Places
from common.registration.models import TypePlace
from common.services.test_data import Service
from partner_bloggers.backend.onboarding.helpers import PartnerBloggersOnboarding


@allure.id(862359)
@allure.title("Онбординг (начальные шаги) площадки {additional_params[type_place]}")
@pytest.mark.parametrize(
    "additional_params",
    [
        (dict(type_place=TypePlace.VK_GROUP)),
        (dict(type_place=TypePlace.TELEGRAM)),
        (dict(type_place=TypePlace.RUTUBE_CHANNEL)),
        (dict(type_place=TypePlace.YOUTUBE)),
    ],
)
def test_check_onboarding_flow_beginning(get_registered_user, additional_params):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    place_info = places.get_empty_places_info()[0]
    onboarding = PartnerBloggersOnboarding(api_client=api_client, fake_login=user.login)
    onboarding.verify_onboarding_board(
        step=TimelineStatus.PLACE_ADDED, place_info=place_info
    )
    places.confirm_place()
    onboarding.verify_onboarding_board(
        step=TimelineStatus.PLACE_CONFIRMED, place_info=place_info
    )


@allure.id(862360)
@allure.title(
    "Онбординг {timeline_status.name} площадки {additional_params[type_place]}"
)
@pytest.mark.parametrize(
    "timeline_status",
    [
        TimelineStatus.PLACE_CHECKED,
        TimelineStatus.SIGNUP_FORM_FILLED,
        TimelineStatus.TOOL_PLACED,
        TimelineStatus.AUDI_ACTIONS,
        TimelineStatus.REJECTED,
        TimelineStatus.COMPLETE_REJECTED,
    ],
)
@pytest.mark.parametrize(
    "additional_params",
    [
        (dict(type_place=TypePlace.VK_GROUP)),
        (dict(type_place=TypePlace.TELEGRAM)),
        (dict(type_place=TypePlace.RUTUBE_CHANNEL)),
        (dict(type_place=TypePlace.YOUTUBE)),
    ],
)
def test_check_onboarding_flow(
    get_user_with_confirmed_place, additional_params, timeline_status
):
    api_client, user = get_user_with_confirmed_place
    place_info = Places(api_client=api_client, fake_login=user.login).get_places_info()[
        0
    ]
    Assessor(api_client=api_client).set_timeline_state(
        place_id=place_info.id,
        service_name=Service.CPA.name.lower(),
        timeline_state=timeline_status.value,
    )
    PartnerBloggersOnboarding(
        api_client=api_client, fake_login=user.login
    ).verify_onboarding_board(step=timeline_status, place_info=place_info)


@allure.id(866570)
@allure.title("Онбординг {timeline_status.name} пользователя с договором")
@pytest.mark.parametrize("timeline_status", TimelineStatus.pb_statuses_with_contract())
@pytest.mark.parametrize("is_trial", [True, False])
def test_check_onboarding_with_referral_link(
    get_user_with_place_by_timeline, timeline_status, is_trial
):
    api_client, login, place_id = get_user_with_place_by_timeline
    place_info = Places(
        api_client=api_client, fake_login=login
    ).get_place_with_program_by_place_id(place_id=place_id)
    PartnerBloggersOnboarding(
        api_client=api_client, fake_login=login
    ).verify_onboarding_board(
        step=timeline_status, place_info=place_info, is_trial=is_trial
    )
