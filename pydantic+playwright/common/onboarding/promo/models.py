from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class ButtonsData(BaseModel):
    index: StrictInt
    label: StrictStr
    link: StrictStr
    full_close: bool
    once_close: bool
    new_window: bool


class AdditionalParamsData(BaseModel):
    locations: list[str]
    service_id: StrictInt
    service_name: StrictStr


class TrialAgreementInstrumental(BaseModel):
    type: StrictStr
    href: StrictStr
    text: StrictStr


class TextParams(BaseModel):
    service: StrictStr
    services: StrictStr
    trial_agreement_instrumental: TrialAgreementInstrumental | None


class PromoData(BaseModel):
    id: StrictInt
    title: StrictStr
    text: StrictStr
    additional_text: None
    legal_text: StrictStr | None
    is_read: bool
    is_promo: bool
    view: StrictStr
    place: StrictStr
    content_type: StrictStr
    text_params: TextParams
    buttons: list[ButtonsData]
    options: AdditionalParamsData
    image: None


class PromoInfoResponse(BaseModel):
    data: list[PromoData, ...] | None
    result: StrictStr


class PromoCancelResponse(BaseModel):
    data: None
    result: StrictStr
