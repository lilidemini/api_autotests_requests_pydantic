import allure
import pytest

from common.assessor.helpers import Assessor
from common.onboarding.common.constants import TimelineStatus
from common.onboarding.common.helpers import Onboarding
from common.places.helpers import Places
from common.programs.helpers import Programs
from common.registration.models import TypePlace
from common.services.test_data import Service
from common.users.db_actions import User

from distribution_interface.backend.appform.test_data import FormTypesData


@allure.id(745117)
@allure.title("Онбординг {service.name} (начальные шаги)")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "additional_params",
    [(dict(type_place=TypePlace.CONTENT_SITE))],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    "service",
    [
        Service.MARKET,
        Service.TRAVEL,
        Service.TAXI,
        Service.GAMES,
        Service.CORP_BROWSER,
        Service.EDA,
    ],
)
def test_check_onboarding_flow_beginning(
    get_registered_user, additional_params, service, lang
):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    place_info = places.get_empty_places_info()[0]
    onboarding = Onboarding(api_client=api_client, fake_login=user.login, lang=lang)
    onboarding.verify_onboarding_board(TimelineStatus.PLACE_ADDED, place_info, service)
    places.confirm_place()
    onboarding.verify_onboarding_board(
        TimelineStatus.PLACE_CONFIRMED, place_info, service
    )
    Programs(api_client=api_client, fake_login=user.login).connect_to_programs(
        services=[service], place_id=place_info.id
    )
    onboarding.verify_onboarding_board(
        TimelineStatus.PROGRAMS_CONNECTED, places.get_places_info()[0], service
    )


@allure.id(745119)
@allure.title("Онбординг {service.name} - {timeline_status.name}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "timeline_status",
    [
        TimelineStatus.PLACE_CHECKED,
        TimelineStatus.TOOL_PLACED,
        TimelineStatus.AUDI_ACTIONS,
        TimelineStatus.SIGNUP_FORM_FILLED,
        TimelineStatus.CONTRACT_CONCLUDED,
        TimelineStatus.FIRST_PAYMENT,
        TimelineStatus.REJECTED,
        TimelineStatus.COMPLETE_REJECTED,
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    "service",
    [
        Service.MARKET,
        Service.TRAVEL,
        Service.TAXI,
        Service.GAMES,
        Service.CORP_BROWSER,
        Service.EDA,
    ],
)
@pytest.mark.parametrize(
    "additional_params",
    [(dict(type_place=TypePlace.CONTENT_SITE))],
)
def test_check_onboarding_flow(
    get_user_with_connected_program, additional_params, service, timeline_status, lang
):
    api_client, user = get_user_with_connected_program
    place_info = Places(api_client=api_client, fake_login=user.login).get_places_info()[
        0
    ]
    Assessor(api_client=api_client).set_timeline_state(
        place_id=place_info.id,
        service_name=service.name.lower(),
        timeline_state=timeline_status.value,
    )
    Onboarding(
        api_client=api_client, fake_login=user.login, lang=lang
    ).verify_onboarding_board(timeline_status, place_info, service=service)


@allure.id(815265)
@allure.title("Проверка клидов в ссылках для карточек Десктопа")
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("additional_params", "services", "form_type"),
    [
        (
            dict(type_place=TypePlace.TELEGRAM),
            [Service.DESKTOP],
            FormTypesData.LEGAL_ENTITY_RU,
        )
    ],
)
@pytest.mark.no_rerun
def test_check_desktop_cards_clids(
    get_registered_user_with_app_form, additional_params, services, form_type, lang
):
    api_client, user = get_registered_user_with_app_form
    desktop_service = services[0]
    User(user).wait_until_clids_generated(service=desktop_service)
    Onboarding(
        api_client=api_client, fake_login=user.login, lang=lang
    ).verify_desktop_clids()
