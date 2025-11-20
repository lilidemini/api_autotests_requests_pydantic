from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class ServiceData(BaseModel):
    id: StrictInt
    name: StrictStr
    title: StrictStr
    pay_for: StrictStr
    instruments: StrictStr
    links: list[dict, ...]
    partner_countries: StrictStr
    partner_organization_type: StrictStr
    partner_type: StrictStr
    trial: StrictStr
    selected: bool


class ServicesListModelResponse(BaseModel):
    data: list[ServiceData]
    result: StrictStr


class ServiceTitleModel(BaseModel):
    title: StrictStr
    dative: StrictStr | None
    instrumental: StrictStr | None
    prepositional: StrictStr | None


class ServiceConditionModel(BaseModel):
    form_types: list
    work_with_resident: bool
    work_with_non_resident: bool


class ServiceInfoModel(BaseModel):
    allow_self_employed: bool
