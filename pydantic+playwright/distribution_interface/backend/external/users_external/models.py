from common.common.base_enums import FormType
from common.common.pg_actions import get_user_id
from common.common.utills import generate_random_string
from common.registration.models import TypePlace
from common.registration.utils import generate_places
from common.services.test_data import Service
from faker.generator import random
from pydantic import (
    Field,
    StrictInt,
    StrictStr,
)
from pydantic.main import BaseModel

from distribution_interface.backend.appform.test_data import (
    ACCOUNT_NUMBER,
    ADDRESS,
    COMPANY_NAME,
    DEFAULT_BANK_INFO,
    DEFAULT_FULL_NAME,
    DEFAULT_INN,
    DEFAULT_KPP,
    DEFAULT_OGRN,
    DOCUMENT_NR,
    POSITION,
    POSTCODE,
    RESIDENT_COUNTRY,
)


class Exists(BaseModel):
    exists: bool


class ExistsResponse(BaseModel):
    data: Exists


class RegisterWithPlaceModel(BaseModel):
    uid: StrictStr
    place: StrictStr
    place_type: StrictInt
    place_name: StrictStr


class RegisteredWithPlace(BaseModel):
    signup_needed: bool
    place_id: StrictInt


class RegisterWithPlaceResponse(BaseModel):
    data: RegisteredWithPlace


class AutoCreateLegalModel(BaseModel):
    place: StrictStr
    country_id: StrictInt
    form_type_id: StrictInt
    service_id: StrictInt
    firm_id: StrictInt
    payment_type: StrictInt
    legal_form: StrictInt = Field(alias="legal_form__pk")
    vat_rate: StrictInt = Field(alias="vat_rate__pk")
    document_type: StrictInt = Field(alias="document_type__pk")
    partner_assets: StrictStr
    account_nr: StrictStr = Field(alias="bank_block__account_nr")
    bank_name: StrictStr = Field(alias="bank_block_bank_name")
    bic: StrictStr = Field(alias="bank_block__bank__bic")
    correspondent_account: StrictStr = Field(
        alias="bank_block__bank__correspondent_account"
    )
    email: StrictStr = Field(alias="form__contactsblock__email")
    document_date: StrictStr = Field(
        alias="form__representativeblock__document_date__ru"
    )
    document_nr: StrictStr = Field(alias="form__representativeblock__document_nr")
    business_name: StrictStr = Field(alias="form__residentlegalblock__business_name")
    ogrn: StrictStr = Field(alias="form__residentlegalblock__ogrn")
    inn: StrictStr = Field(alias="form__residentlegalblock__inn")
    kpp: StrictStr = Field(alias="form__residentlegalblock__kpp")
    legal_address_postcode: StrictStr = Field(
        alias="form__addressblock__legal_address_postcode"
    )
    legal_address: StrictStr = Field(alias="form__addressblock__legal_address")
    full_name: StrictStr = Field(alias="form__representativeblock__full_name")
    position: StrictStr = Field(alias="form__representativeblock__position")

    class Config:
        allow_population_by_field_name = True


def build_auto_create_body(
    form_type: FormType, service: Service, *, is_resident: bool = True
) -> AutoCreateLegalModel:
    place = generate_places()[0]
    if (
        form_type == FormType.LEGAL_ENTITY
        and service == Service.MARKET_FOR_RETAILERS
        and is_resident
    ):
        return AutoCreateLegalModel(
            place=place.link,
            country_id=RESIDENT_COUNTRY.id,
            form_type_id=form_type.value,
            service_id=service.value,
            firm_id=2021,
            payment_type=1,
            business_name=COMPANY_NAME,
            inn=DEFAULT_INN,
            ogrn=DEFAULT_OGRN,
            kpp=DEFAULT_KPP,
            legal_address_postcode=POSTCODE,
            legal_address=ADDRESS,
            legal_form=1,
            vat_rate=3,
            document_type=6,
            full_name=DEFAULT_FULL_NAME,
            position=POSITION,
            partner_assets=place.link,
            account_nr=ACCOUNT_NUMBER,
            bank_name=DEFAULT_BANK_INFO.name,
            bic=DEFAULT_BANK_INFO.bic,
            correspondent_account=DEFAULT_BANK_INFO.correspondent_account,
            email=f"{generate_random_string()}@yandex.ru",
            document_date="12.12.2012",
            document_nr=DOCUMENT_NR,
        )
    raise AssertionError("В текущей реализации эта ручка так не умеет :(")


def build_registered_with_place_body(login: str) -> RegisterWithPlaceModel:
    type_place = random.choice(TypePlace.get_all_types_place())
    place = generate_places(kwargs=dict(type_place=type_place.id))[0]
    return RegisterWithPlaceModel(
        uid=str(get_user_id(login=login)),
        place=place.link,
        place_type=type_place.id,
        place_name=generate_random_string(),
    )
