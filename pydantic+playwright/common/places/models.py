from enum import Enum

from common.places.constants import TelegramConfirmation
from common.registration.models import TypePlace
from common.registration.utils import generate_place_link
from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class PlaceStatusEnum(Enum):
    IN_PROGRESS = (2, "in_progress", "На модерации")
    CHECKED = (3, "checked", "Ожидаем выбора вами партнёрской программы")
    ACCEPTED = (3, "accepted", "Одобрена")
    REJECTED = (4, "rejected", "Отклонена")

    def __init__(self, self_id: int, slug: str, caption: str) -> None:
        self.id = self_id
        self.slug = slug
        self.caption = caption


class PlaceStatusStructure(BaseModel):
    id: StrictInt | None
    slug: StrictStr
    caption: StrictStr


class PlaceServiceStructure(BaseModel):
    status: PlaceStatusStructure
    reject_type: StrictStr | None
    reject_links: list
    is_total: bool
    need_offer: bool
    right_confirm_timeline: StrictInt | None


class EmptyPlaceStructure(BaseModel):
    id: StrictInt
    name: StrictStr
    link: StrictStr
    type_place: StrictStr
    status: PlaceStatusStructure
    timeline_id: StrictInt | None


class PlacesStructure(BaseModel):
    id: StrictInt
    name: StrictStr
    link: StrictStr
    type_place: StrictStr
    partner_segment: StrictStr | None
    full_reject: bool
    programs: dict[str, PlaceServiceStructure] | dict


class ProgramStructure(BaseModel):
    id: StrictInt
    name: StrictStr
    logo: StrictStr
    title: StrictStr


class PlaceData(BaseModel):
    programs: list[ProgramStructure]
    places: list[PlacesStructure]


class EmptyPlaceData(BaseModel):
    places: list[EmptyPlaceStructure]


class EmptyPlaceModelResponse(BaseModel):
    data: EmptyPlaceData
    result: StrictStr


class PlaceModelResponse(BaseModel):
    data: PlaceData
    result: StrictStr


class OwnershipCheck(BaseModel):
    message: StrictStr
    enabled_manual: bool


class OwnershipCheckResponse(BaseModel):
    data: OwnershipCheck
    result: StrictStr


class CheckOwnershipModel(BaseModel):
    type_place: TypePlace
    link: StrictStr
    check_url: StrictStr | None
    conf_type: TelegramConfirmation | None
    code: StrictStr | None


class SubmitPlaceModel(BaseModel):
    type_place: StrictInt
    link: StrictStr
    name: StrictStr


class SubmitPlaceRequest(BaseModel):
    places: list[SubmitPlaceModel]


def build_submit_place_request_body(type_place: TypePlace):
    link = generate_place_link(type_place)
    return SubmitPlaceRequest(
        places=[
            SubmitPlaceModel(
                type_place=type_place.id,
                link=link,
                name=link,
            )
        ]
    )
