from datetime import date
from typing import Any

from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class FieldValues(BaseModel):
    id: StrictStr
    label: StrictStr
    value: Any


class Field(BaseModel):
    id: StrictStr
    label: StrictStr
    value: list[FieldValues] | Any


class ContractFields(BaseModel):
    id: StrictStr
    label: StrictStr
    fields: list[Field]


class ContractForm(BaseModel):
    blocks: list[ContractFields]
    title: StrictStr


class ContractFormResponse(BaseModel):
    data: ContractForm
    result: StrictStr


class ContractStatus(BaseModel):
    caption: StrictStr
    slug: StrictStr


class SelfEmployedStatus(BaseModel):
    group_offer_id: StrictInt
    service_name_instrumental: StrictStr
    has_collaterals: bool
    enabled: bool
    show_button: bool


class ContractModel(BaseModel):
    service_id: StrictInt
    service: StrictStr
    contract_id: StrictStr | None
    contract_id_nr: StrictInt | None
    contract_start_dt_actual: StrictStr | None
    contract_end_dt_actual: StrictStr | None
    status: ContractStatus
    payment_details: dict | None
    is_resident: bool
    download_files_url: StrictStr | None
    list_files_url: StrictStr | None
    self_employed_status: SelfEmployedStatus | None
    revoke_allowed: bool


class Contracts(BaseModel):
    contracts: list[ContractModel]


class ContractsResponse(BaseModel):
    data: Contracts
    result: StrictStr


class TestSelfEmployedStatus(BaseModel):
    group_offer_id: StrictInt
    service_name_instrumental: StrictStr


class TestContractModel(BaseModel):
    service_id: StrictInt
    service: StrictStr
    contract_id: StrictStr | None
    contract_id_nr: StrictInt | None
    contract_start_dt_actual: StrictStr | None
    contract_end_dt_actual: StrictStr | None
    status: ContractStatus
    payment_details: dict | None
    is_resident: bool
    download_files_url: StrictStr | None
    list_files_url: StrictStr | None
    self_employed_status: TestSelfEmployedStatus | None
    revoke_allowed: bool


class ContractInfoModel(BaseModel):
    id: StrictInt
    external_id: StrictStr
    contract_start_dt_actual: date | None
    contract_end_dt_actual: date | None
    contract_id: StrictInt
    contract_type: StrictInt
    go_id: StrictInt
    is_self_employed: bool
    paymentdata_ptr_id: StrictInt | None
    yandex_service_id: StrictInt
    account_nr: StrictStr | None
    bank_id: StrictStr | None
    bank_name: StrictStr | None
    bank_type_id: StrictInt | None
    is_resident: bool
    revoke_allowed: bool
    currency_id: StrictInt | None
    caption_ru: StrictStr | None
    caption_en: StrictStr | None
    account_nr: StrictStr | None
    correspondentaccount: StrictStr | None
    name: StrictStr | None
    beneficiary_bank_nr_in_cor: StrictStr | None
    swift_code: StrictStr | None
    bik_of_correspondent_bank: StrictStr | None
    account_name: StrictStr | None
    account_type_id: StrictInt | None


class InvitedContractInfoModel(BaseModel):
    id: StrictInt
    external_id: StrictStr
    contract_start_dt_actual: date
    contract_end_dt_actual: date | None
    caption_ru: StrictStr | None
    caption_en: StrictStr | None
    firm_id: StrictInt | None
