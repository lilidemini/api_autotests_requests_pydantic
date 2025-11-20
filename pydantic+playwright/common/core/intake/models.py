from enum import Enum
from typing import Any

from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class IntakeChoices(BaseModel):
    id: StrictInt
    label: StrictStr


class IntakeStatusStructure(BaseModel):
    slug: StrictStr
    caption: StrictStr


class IntakeField(BaseModel):
    label: StrictStr
    value: Any
    id: StrictStr
    param_name: StrictStr | None
    type: StrictStr
    choices: list[IntakeChoices] | None


class IntakeBlock(BaseModel):
    id: StrictStr
    fields: list[IntakeField]
    label: None


class IntakeStructure(BaseModel):
    id: StrictInt
    user_created: dict
    dt_create: StrictStr
    period_from: StrictStr
    period_to: StrictStr
    intake: StrictStr
    intake_object: StrictStr | None
    object: StrictStr | None
    object_type: StrictStr | None
    status: IntakeStatusStructure
    last_success: StrictStr | None


class IntakeSubmitModelRequest(BaseModel):
    blocks: list[IntakeBlock]


class IntakeSubmitDataResponse(BaseModel):
    blocks: list[IntakeBlock]
    intake_launches_data: list[IntakeStructure] | None
    title: None


class IntakeSubmitModelResponse(BaseModel):
    data: IntakeSubmitDataResponse
    result: StrictStr


class IntakeGetDataResponse(BaseModel):
    intakes: list[IntakeStructure]


class IntakeGetModelResponse(BaseModel):
    data: IntakeGetDataResponse
    result: StrictStr


class IntakeStatusEnum(Enum):
    COMPLETED = ("done", "Завершен")
    ERROR = ("failed", "Ошибка")
    SCHEDULED = ("scheduled", "В ожидании")
    IN_PROGRESS = ("pending", "В процессе")

    def __init__(self, slug: str, caption: str) -> None:
        self.slug = slug
        self.caption = caption
