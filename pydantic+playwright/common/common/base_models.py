from __future__ import annotations

from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class PassportUserStructure(BaseModel):
    login: str
    password: str
    firstname: str
    lastname: str
    language: str
    country: str
    tags: list[str, ...]
    tus_consumer: str
    env: str
    uid: str | None = None


class UserSignupFormModel(BaseModel):
    id: int
    is_resident: bool
    is_individual: bool


class BankInfo(BaseModel):
    name: StrictStr
    city: StrictStr
    correspondentaccount: StrictStr


class PlaceStatuses(BaseModel):
    ownership_check_status_id: StrictInt
    place_status_id: StrictInt
