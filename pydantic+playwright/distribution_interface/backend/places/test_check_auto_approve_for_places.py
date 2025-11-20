import allure
import pytest

from common.places.helpers import Places
from common.places.models import PlaceStatusEnum
from common.programs.helpers import Programs
from common.registration.models import TypePlace
from common.services.test_data import Service


@allure.id(837122)
@allure.title(
    "Проверка автоподключения площадки с типом {additional_params[type_place]}"
)
@pytest.mark.parametrize(
    "additional_params", [dict(type_place=TypePlace.SERVICE_SERVICES)]
)
def test_check_auto_accept_for_places(get_registered_user, additional_params):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    Programs(api_client=api_client, fake_login=user.login).connect_to_programs(
        services=[Service.CORP_BROWSER, Service.DESKTOP],
        place_id=places.get_empty_places_info()[0].id,
    )
    places.check_all_programs_in_status(status=PlaceStatusEnum.ACCEPTED)
