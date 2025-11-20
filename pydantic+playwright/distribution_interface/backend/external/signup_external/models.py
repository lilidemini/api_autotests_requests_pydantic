from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)

from distribution_interface.backend.appform.models import (
    Bank,
    Bic,
)
from distribution_interface.backend.appform.test_data import (
    ADDRESS,
    DEFAULT_INN,
    DEFAULT_PERSONAL_DATA,
    POSTCODE,
    SNILS,
    FormTypesData,
)
from distribution_interface.backend.appform.utils import select_country


class SignupState(BaseModel):
    state: StrictStr
    is_closed: bool


class SignupStateExternalResponse(BaseModel):
    data: SignupState
    result: StrictStr


class PersonalData(BaseModel):
    first_name: StrictStr | None
    last_name: StrictStr | None
    patronym: StrictStr | None
    birth_date: StrictStr | None
    pass_number: StrictStr | None
    issue_date: StrictStr | None
    issuer_code: StrictStr | None
    issued_by: StrictStr | None
    legal_address: StrictStr
    legal_address_postcode: StrictStr
    snils: StrictStr | None


class LegalData(BaseModel):
    legal_form: StrictInt | None
    vat_rate: StrictInt | None
    ogrn_or_inn: StrictStr | None
    legal_address: StrictStr
    legal_address_postcode: StrictStr


class SignupType(BaseModel):
    country: StrictInt | None
    form_type: StrictStr
    personal_data: PersonalData | None
    legal_data: LegalData | None


class SignupTypeResponse(BaseModel):
    data: SignupType
    result: StrictStr


class Block(BaseModel):
    disabled_fields: list = []
    is_partially_filled: bool = False
    first_name: StrictStr | None
    last_name: StrictStr | None
    patronym: StrictStr | None
    birth_date: StrictStr | None
    pass_number: StrictStr | None
    issue_date: StrictStr | None
    issuer_code: StrictStr | None
    issued_by: StrictStr | None
    legal_address: StrictStr | None
    legal_address_postcode: StrictStr | None
    inn: StrictStr | None


class EsiaData(BaseModel):
    block: Block
    is_complete: bool


class EsiaDataResponse(BaseModel):
    data: EsiaData


def build_signup_type_body(form_type: FormTypesData, **kwargs) -> SignupType:
    personal_data, legal_data = None, None
    if form_type == FormTypesData.LEGAL_ENTITY_RU:
        legal_data = LegalData(
            legal_form=1,
            vat_rate=4,
            ogrn_or_inn=DEFAULT_INN,
            legal_address=ADDRESS,
            legal_address_postcode=POSTCODE,
        )
    else:
        personal_data = PersonalData(
            **DEFAULT_PERSONAL_DATA.dict() | {"snils": SNILS} | kwargs
        )
    return SignupType(
        country=select_country(is_resident=True).id,
        form_type=form_type.value.get("id"),
        personal_data=personal_data,
        legal_data=legal_data,
    )


def build_bank_body(payment_details, bic_info: Bic):
    return Bank(
        bic=payment_details["bank_id"],
        account_nr=payment_details["account_nr"],
        actual_address=ADDRESS,
        actual_address_postcode=POSTCODE,
        actual_address_same=True,
        bank_name=bic_info.name,
        correspondent_account_nr=bic_info.correspondent_account,
    )
