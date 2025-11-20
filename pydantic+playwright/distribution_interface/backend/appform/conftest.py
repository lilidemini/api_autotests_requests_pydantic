import pytest

from common.common.api_client import ApiClient
from common.places.helpers import Places
from common.programs.helpers import Programs
from common.registration.models import TypePlace
from common.services.test_data import Service
from common.users.db_actions import User
from conf_func import f_process_moderation_and_review


@pytest.fixture
def get_user_with_contract_in_pb_and_empty_app_form(
    get_dev_client, services: list[Service]
) -> tuple[ApiClient, str]:
    user = User.get_user_with_only_pb_contract()
    if not user:
        pytest.skip("Не найден подходящий пользователь")
    places = Places(api_client=get_dev_client, fake_login=user)
    new_place_info = places.add_new_place(type_place=TypePlace.CONTENT_SITE)
    places.confirm_place(place_link=new_place_info.link)
    places_info = next(
        iter(
            place
            for place in places.get_empty_places_info()
            if place.link == new_place_info.link
        )
    )
    Programs(api_client=get_dev_client, fake_login=user).connect_to_programs(
        services=services, place_id=places_info.id
    )
    f_process_moderation_and_review(
        api_client=get_dev_client,
        services=services,
        user_login=user,
        places_info=places_info,
    )
    return get_dev_client, user
