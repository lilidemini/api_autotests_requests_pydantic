import allure
import pytest

from common.places.helpers import Places
from common.places.models import PlaceStatusEnum
from common.programs.helpers import Programs
from common.registration.models import TypePlace
from common.services.test_data import Service


@allure.id(163894)
@allure.title(
    "Проверка автоотклонения площадки с типом {additional_params[type_place]}"
)
@pytest.mark.parametrize(
    ("additional_params", "services"),
    [
        (
            {"type_place": TypePlace.CASH_BACK_SERVICE},
            [
                Service.MARKET,
                Service.ADAPTER,
                Service.BUSINESS,
                Service.MARKET_B2B,
                Service.CORP_BROWSER,
                Service.DIRECT,
            ],
        ),
        (
            {"type_place": TypePlace.SOCIAL_NETWORK},
            [
                Service.ADAPTER,
            ],
        ),
        (
            {"type_place": TypePlace.ZEN_BLOG},
            [
                Service.ADAPTER,
                Service.MAIL360,
            ],
        ),
        (
            {"type_place": TypePlace.TELEGRAM},
            [
                Service.ADAPTER,
            ],
        ),
        (
            {"type_place": TypePlace.TIKTOK},
            [
                Service.ADAPTER,
                Service.MAIL360,
            ],
        ),
        (
            {"type_place": TypePlace.TWITCH},
            [
                Service.ADAPTER,
                Service.MAIL360,
            ],
        ),
        (
            {"type_place": TypePlace.YOUTUBE},
            [
                Service.ADAPTER,
            ],
        ),
        (
            {"type_place": TypePlace.RUTUBE_CHANNEL},
            [
                Service.ADAPTER,
                Service.GAMES,
            ],
        ),
        (
            {"type_place": TypePlace.AGGREGATOR},
            [
                Service.ADAPTER,
            ],
        ),
        (
            {"type_place": TypePlace.CONTENT_SITE},
            [
                Service.ADAPTER,
            ],
        ),
        (
            {"type_place": TypePlace.COUPON_AGGREGATOR},
            [
                Service.ADAPTER,
            ],
        ),
        (
            {"type_place": TypePlace.AFFILATE_NETWORK},
            [
                Service.ADAPTER,
            ],
        ),
        (
            {"type_place": TypePlace.SOFTWARE_MANUFACTURERS},
            [
                Service.ADAPTER,
            ],
        ),
        (
            {"type_place": TypePlace.WEBSITES_WITH_PAID},
            [
                Service.ADAPTER,
            ],
        ),
        (
            {"type_place": TypePlace.BOOKING_SERVICES},
            [
                Service.ADAPTER,
                Service.PREMIUM_360,
                Service.CORP_BROWSER,
            ],
        ),
        (
            {"type_place": TypePlace.SHOW_CASE},
            [
                Service.ADAPTER,
                Service.MAIL360,
                Service.PREMIUM_360,
                Service.CORP_BROWSER,
            ],
        ),
        (
            {"type_place": TypePlace.BANKS},
            [
                Service.ADAPTER,
            ],
        ),
        (
            {"type_place": TypePlace.OTHER},
            [
                Service.ADAPTER,
                Service.PREMIUM_360,
            ],
        ),
        (
            {"type_place": TypePlace.SERVICE_SERVICES},
            [
                Service.MARKET,
                Service.MARKET_FOR_STORES,
                Service.TRAVEL,
                Service.TAXI,
                Service.GAMES,
                Service.MAIL360,
                Service.MARKET_B2B,
                Service.PREMIUM_360,
                Service.EDA,
                Service.YA_BROWSER_CASHBACK,
                Service.RSYA,
            ],
        ),
    ],
)
@pytest.mark.no_rerun
def test_check_auto_reject_for_places(additional_params, services, get_registered_user):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    programs = Programs(api_client=api_client, fake_login=user.login)
    if additional_params["type_place"] != TypePlace.SERVICE_SERVICES:
        places.confirm_place()
    place_id = places.get_empty_places_info()[0].id
    programs.connect_to_programs(services=services, place_id=place_id)
    places.check_all_programs_in_status(status=PlaceStatusEnum.REJECTED)
