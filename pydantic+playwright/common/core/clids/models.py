from typing import Any

from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class PlaceCLidsAndPages(BaseModel):
    clid: StrictInt
    clid_type_id: StrictInt
    page_id: StrictInt


class AutogenInfoModel(BaseModel):
    soft_id: StrictInt
    clid_type_id: StrictInt
    is_payable: StrictInt
    pay_type: tuple[int, ...]


class ReportClidsModel(BaseModel):
    dimensions: list[StrictStr]
    filters: list


class Item(BaseModel):
    name: StrictStr
    value: Any


class ClidsPacksSetsModel(BaseModel):
    clids: list[list[Item]]
    packs: list[list[Item]]
    sets: list[list[Item]]


class ReportClidsResponse(BaseModel):
    data: ClidsPacksSetsModel


class Dimension(BaseModel):
    type: Any
    label: str
    db_field: str


class FilterModel(BaseModel):
    label: StrictStr
    symbol: StrictStr
    value: Any


def build_autogen_info_model(db_info: tuple) -> AutogenInfoModel:
    return AutogenInfoModel(
        soft_id=db_info[0],
        clid_type_id=db_info[1],
        is_payable=db_info[2],
        pay_type=tuple(sorted(map(int, db_info[3].split(",")))),
    )
