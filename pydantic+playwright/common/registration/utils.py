import random
import string

from typing import Any

import allure

from common.common.db_client import DbClient
from common.common.utills import (
    generate_random_digits,
    generate_random_string,
)
from common.pg_queries.queries import PlacesQueries
from common.registration.models import (
    RegistrationPlace,
    TypePlace,
)
from faker import Faker

from distribution_interface.frontend.constants import DEFAULT_RETRIES


def generate_internal_key(key_len: int = 10) -> str:
    return "".join(
        [random.choice(string.ascii_letters + string.digits) for _ in range(key_len)]
    )


def generate_places(
    places_len: int = 1, **kwargs: dict[str, Any]
) -> list[RegistrationPlace, ...]:
    type_place = kwargs.get("type_place", TypePlace.AGGREGATOR)
    return [
        RegistrationPlace(
            key=None,
            name=kwargs.get("name", ""),
            type_place=type_place.id,
            link=kwargs.get("link", generate_place_link(type_place)),
            trial_agree=kwargs.get("trial_agree", True),
            internal_key=kwargs.get("internal_key", generate_internal_key()),
            has_name_been_manually_changed=kwargs.get(
                "has_name_been_manually_changed", True
            ),
        )
        for _ in range(places_len)
    ]


def generate_place_link(type_place: TypePlace):
    counter = 0
    while counter < DEFAULT_RETRIES:
        link = get_random_place_link(type_place)
        if not get_place_info_by_link(link=link):
            return link
        counter += 1
    raise AssertionError("Не удалось сгенерировать ссылку на площадку")


def get_random_place_link(type_place: TypePlace) -> str:
    prefix = get_place_type_prefix(type_place=type_place)
    if prefix:
        link = (
            generate_random_digits()
            if type_place == TypePlace.RUTUBE_CHANNEL
            else generate_random_string()
        )
        return f"{prefix}{link}"
    return Faker().dga(length=20)


def get_place_type_prefix(type_place: TypePlace) -> str:
    prefixes = {
        TypePlace.TELEGRAM: "t.me/",
        TypePlace.VK_GROUP: "vk.com/",
        TypePlace.YOUTUBE: "www.youtube.com/",
        TypePlace.TIKTOK: "tiktok.com/@",
        TypePlace.RUTUBE_CHANNEL: "rutube.ru/channel/",
    }
    return prefixes.get(type_place) if isinstance(type_place, TypePlace) else None


@allure.step("Получение информации о площадке по ссылке из БД")
def get_place_info_by_link(link: str):
    with DbClient() as db:
        return db.get_first_value(
            query=PlacesQueries.PLACE_BY_LINK.get_query(link=link)
        )
