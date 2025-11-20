from typing import Any

from common.common.utills import generate_random_string
from common.places.models import PlaceStatusStructure
from common.registration.models import TypePlace
from common.registration.utils import generate_place_link
from pydantic import (
    StrictInt,
    StrictStr,
)
from pydantic.main import BaseModel


class Clid(BaseModel):
    clid: StrictInt
    clid_type: StrictInt


class Place(BaseModel):
    id: StrictInt
    name: StrictStr
    url: StrictStr
    reject_type: StrictStr | None
    status: StrictInt
    clids: list[Clid]
    pages: list[int]
    can_resend: bool
    ownership_check_status: StrictInt


class PlacesResponse(BaseModel):
    data: list[Place]


class PlaceRenameModel(BaseModel):
    place_id: Any
    name: StrictStr


class CreatePlaceModel(BaseModel):
    url: StrictStr
    place_type_id: StrictInt
    confirmation_code: StrictStr = ""
    confirmation_url: StrictStr = ""
    oauth_code: StrictStr = ""
    oauth_redirect_url: StrictStr = ""


class CreatePlace(BaseModel):
    id: StrictInt
    name: StrictStr
    url: StrictStr
    is_ownership_checked: bool


class CreatePlaceResponse(BaseModel):
    data: CreatePlace


class CodeCheckModel(BaseModel):
    check_url: StrictStr


class OAuthCheckModel(BaseModel):
    code: StrictStr
    redirect_url: StrictStr


class PlacesForServices(BaseModel):
    id: StrictInt
    name: StrictStr
    type_place_id: StrictInt
    type_place: StrictStr
    unique_visitors: StrictStr
    reject_type: StrictStr | None
    reject_slug: StrictStr | None
    reject_links: list[Any] | None
    url: StrictStr
    description: StrictStr | None
    partner_login: StrictStr
    pertner_segment: StrictStr | None
    status: PlaceStatusStructure
    service: StrictInt
    clids: list | None
    can_resend: bool
    cpa_paid_for: StrictInt


class PlacesForServicesResponse(BaseModel):
    data: list[PlacesForServices]


def build_create_place_body(type_place: TypePlace, *, as_link: bool = True):
    link = (
        generate_place_link(type_place=type_place)
        if as_link
        else f"@{generate_random_string()}"
    )
    return CreatePlaceModel(
        url=link,
        place_type_id=type_place.id,
    )
