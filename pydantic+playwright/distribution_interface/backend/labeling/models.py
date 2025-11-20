from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class SignupFormRequest(BaseModel):
    country: StrictStr
    inn: StrictStr
    legal_form: int | None
    first_name: str | None
    last_name: str | None
    program: StrictStr
    subject_type: StrictStr
    vat_rate: int | None


class CreateCreativeRequest(BaseModel):
    clid: StrictStr
    description: StrictStr
    form: StrictStr
    media_data: list
    product: dict
    program: StrictStr
    text_data: list[str]


class UpdateCreativeRequest(BaseModel):
    description: StrictStr
    form: StrictStr
    media_data: list
    text_data: list[str]
    has_invalid_media: bool | None
    ord_successful: bool


class Program(BaseModel):
    title: StrictStr
    clids: dict


class PlacesForCreative(BaseModel):
    title: StrictStr
    programs: dict[str, Program]


class PlacesForCreativeResponse(BaseModel):
    data: list[PlacesForCreative]
    result: StrictStr


class Creative(BaseModel):
    id: StrictInt
    service: StrictStr
    program: StrictStr
    description: StrictStr
    place: StrictStr
    token: StrictStr


class Creatives(BaseModel):
    results: list[Creative]


class CreativesResponse(BaseModel):
    data: Creatives
    result: StrictStr


class SignupFillData(BaseModel):
    description: str


class SignupFillResponse(BaseModel):
    data: list[SignupFillData] | None
    result: str


class CreatedCreative(BaseModel):
    clid: StrictInt
    service: StrictStr
    program: StrictStr
    token: StrictStr
    type: StrictStr
    full_url: str | None
    promocode: str | None


class CreateCreativeResponse(BaseModel):
    data: CreatedCreative
    result: StrictStr


class CreatedCreativeNegative(BaseModel):
    clid: StrictInt | None
    description: str


class CreateCreativeNegativeResponse(BaseModel):
    data: CreatedCreativeNegative | list
    result: StrictStr


class UpdateCreativeResponse(BaseModel):
    data: dict
    result: str


def build_signup_fill_request_body(program, creative_task):
    return SignupFormRequest(
        country=creative_task.country,
        inn=creative_task.inn,
        program=program,
        subject_type=creative_task.subject_type,
        vat_rate=creative_task.vat_rate,
        legal_form=creative_task.legal_form,
        first_name=creative_task.first_name,
        last_name=creative_task.last_name,
    ).dict()


def build_create_creative_request_body(program, clid, creative_task):
    return CreateCreativeRequest(
        clid=clid,
        description=creative_task.description,
        form=creative_task.form,
        media_data=creative_task.media_data,
        product=creative_task.product | {"program": program},
        program=program,
        text_data=creative_task.text_data,
    ).dict()


def build_update_creative_request_body(creative_task):
    return UpdateCreativeRequest(
        description=creative_task.description,
        form=creative_task.form,
        media_data=creative_task.media_data,
        text_data=creative_task.text_data,
        has_invalid_media=True,
        ord_successful=True,
    ).dict()
