from enum import Enum

from pydantic import (
    BaseModel,
    HttpUrl,
    StrictInt,
    StrictStr,
)


class AppFormPage(Enum):
    PDF = "pdf"


class ServiceStructure(BaseModel):
    individual_disclaimer: bool
    is_selected: bool
    name: StrictStr
    title: StrictStr


class QueryAppForm(BaseModel):
    legal_url: HttpUrl
    services: list[ServiceStructure, ...]


class AppFormPageRequest(BaseModel):
    page: StrictStr
    query: QueryAppForm


class CountriesStructure(BaseModel):
    id: StrictInt
    label: StrictStr
    is_banned: bool


class FormTypes(BaseModel):
    id: StrictStr
    label: StrictStr
    description: StrictStr


class UnsupportedService(BaseModel):
    form_type: StrictStr
    is_resident: bool
    is_individual: bool
    unsupported_services: list
    supported_services: list


class UnsupportedType(BaseModel):
    form_type: StrictStr
    is_resident: bool
    is_individual: bool


class SignupType(BaseModel):
    disabled_fields: list = []
    is_partially_filled: bool = False
    country: StrictInt | None
    form_type: StrictStr
    possible_countries: list[CountriesStructure, ...] | None
    possible_form_types: list[FormTypes, ...] | None
    unsupported_services: list[UnsupportedService, ...] | None


class SignupTypeResponse(BaseModel):
    data: SignupType
    result: StrictStr


class SignupState(BaseModel):
    state: StrictStr
    blocks: list[str]
    last_block: StrictStr | None
    is_closed: bool


class SignupStateResponse(BaseModel):
    data: SignupState
    result: StrictStr


class LegalForm(BaseModel):
    id: StrictInt
    label: StrictStr
    slug: StrictStr


class LegalEntity(BaseModel):
    disabled_fields: list = []
    is_partially_filled: bool = False
    possible_legal_forms: list[LegalForm, ...] | None
    possible_vat_rates: list[LegalForm, ...] | None
    legal_form: StrictInt | None
    vat_rate: StrictInt | None
    business_name: StrictStr | None
    ogrn_or_inn: StrictStr | None
    ogrn: StrictStr | None
    inn: StrictStr | None
    kpp: StrictStr | None
    legal_address: StrictStr | None
    legal_address_postcode: StrictStr | None
    company_name: StrictStr | None
    registration_nr: StrictStr | None
    registration_scan: dict | None
    registration_scan_key: StrictInt | None
    vat_nr: StrictStr | None


class LegalEntityResponse(BaseModel):
    data: LegalEntity
    result: StrictStr


class Signer(BaseModel):
    disabled_fields: list = []
    is_partially_filled: bool = False
    possible_document_types: list[LegalForm, ...] | None
    full_name: StrictStr | None
    position: StrictStr | None
    document_type: StrictInt | None
    document_scan: dict | None
    document_scan_key: StrictInt | None


class SignerResponse(BaseModel):
    data: Signer
    result: StrictStr


class Bank(BaseModel):
    disabled_fields: list = []
    is_partially_filled: bool = False
    possible_bank_types: list[LegalForm, ...] | None
    bic: StrictStr | None
    iban: StrictStr | None
    account_nr: StrictStr | None
    correspondent_account_nr: StrictStr | None
    bank_name: StrictStr | None
    actual_address_same: bool | None
    actual_address: StrictStr | None
    actual_address_postcode: StrictStr | None
    bank_type: StrictInt | None
    account_type: StrictInt | None
    swift_code: StrictStr | None
    swift_code_cor: StrictStr | None
    bank_name_cor: StrictStr | None
    beneficiary_bank_nr_in_cor: StrictStr | None
    bik_of_correspondent_bank: StrictStr | None
    currency: StrictInt | None
    possible_account_types: list[LegalForm, ...] | None
    possible_currencies: list[LegalForm, ...] | None


class BankResponse(BaseModel):
    data: Bank
    result: StrictStr


class Bic(BaseModel):
    bic: StrictStr
    name: StrictStr
    city: StrictStr
    correspondent_account: StrictStr


class BicResponse(BaseModel):
    data: Bic
    result: StrictStr


class ServiceModel(BaseModel):
    name: StrictStr | None
    title: StrictStr | None
    is_selected: bool
    individual_disclaimer: bool


class Pdf(BaseModel):
    legal_url: StrictStr | None
    services: list[ServiceModel] | None


class PdfResponse(BaseModel):
    data: Pdf
    result: StrictStr


class PdfDownload(BaseModel):
    data: StrictStr
    filename: StrictStr


class PdfDownloadResponse(BaseModel):
    data: PdfDownload
    result: StrictStr


class Scan(BaseModel):
    key: StrictInt
    filename: StrictStr
    content_type: StrictStr


class Personal(BaseModel):
    disabled_fields: list = []
    is_partially_filled: bool = False
    birth_date: StrictStr | None
    first_name: StrictStr | None
    inn: StrictStr | None
    issue_date: StrictStr | None
    issued_by: StrictStr | None
    issuer_code: StrictStr | None
    last_name: StrictStr | None
    legal_address: StrictStr | None
    legal_address_apt: StrictStr | None
    legal_address_postcode: StrictStr | None
    pass_number: StrictStr | None
    patronym: StrictStr | None
    pass_main_scan: Scan | None
    pass_main_scan_key: StrictInt | None


class PersonalResponse(BaseModel):
    data: Personal
    result: StrictStr


class Snils(BaseModel):
    disabled_fields: list = []
    is_partially_filled: bool = False
    snils: StrictStr | None
    snils_scan: Scan | None
    snils_scan_key: StrictInt | None


class SnilsResponse(BaseModel):
    data: Snils
    result: StrictStr


class SelfEmployed(BaseModel):
    disabled_fields: list = []
    is_partially_filled: bool = False
    inn: StrictStr | None
    fns_status: StrictStr | None
    service_name: StrictStr | None


class SelfEmployedResponse(BaseModel):
    data: SelfEmployed
    result: StrictStr


class AppFormBlock(BaseModel):
    signup_state: SignupState
    bank: Bank
    legal_entity: LegalEntity | None
    signer: Signer | None
    self_employed: SelfEmployed | None
    pdf: Pdf


class PaymentData(BaseModel):
    field: StrictStr | None
    description: StrictStr | None


class PaymentResponse(BaseModel):
    data: list[PaymentData] | dict


class AppformStateModel(BaseModel):
    state: StrictInt
    form_type: StrictInt
    is_ord_filled: bool
    signup_site: StrictInt
