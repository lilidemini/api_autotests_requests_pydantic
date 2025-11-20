from common.appform.models import (
    Bank,
    Bic,
    CountriesStructure,
    LegalEntity,
    Personal,
)

RESIDENT_COUNTRY = CountriesStructure(
    id=225,
    label="Россия",
    is_banned=False,
)
NOT_RESIDENT_COUNTRY = CountriesStructure(
    id=21239,
    label="Ботсвана",
    is_banned=False,
)
DEFAULT_INN = "7704640507"
INDIVIDUAL_INN = "526317984689"
DEFAULT_OGRN = "234234234324"
DEFAULT_KPP = "772201001"
BIC = "044525225"
ACCOUNT_NUMBER = "42306810438051506694"
SNILS = "00680695353"
ADDRESS = "г. Москва, ул. Лётчика Ульянина, д.7, пом.338, оф.3"
POSTCODE = "108850"
POSITION = "Генеральный директор"
BOUND_STATUS = "BOUND"
UNBOUND_STATUS = "UNBOUND"
SELF_EMPLOYED_ID = 4
CHAPTER_ID = 6
PASSPORT = "4506842520"
DEFAULT_FULL_NAME = "Иванов Иван Иванович"
DEFAULT_PERSONAL_DATA = Personal(
    first_name="Иван",
    last_name="ИНН",
    birth_date="1990-12-11",
    pass_number=PASSPORT,
    issue_date="2010-07-04",
    issued_by="ОВД города Москвы",
    issuer_code="772002",
    legal_address="Москва, ул. Льва Толстого, 16",
    legal_address_postcode="123456",
)
DEFAULT_PERSONAL_DATA_NON_RES = Personal(
    first_name="IVAN",
    last_name="IVANOV",
    birth_date="1990-12-11",
    pass_number=PASSPORT,
    legal_address="Address 007",
    legal_address_postcode="123456",
)
LEGAL_RES_BANK = Bank(
    bic=BIC,
    account_nr=ACCOUNT_NUMBER,
    actual_address=ADDRESS,
    actual_address_postcode=POSTCODE,
    actual_address_same=True,
    bank_type=1,
)
LEGAL_NON_RES_BANK = Bank(
    account_nr="DE89370400440532013000",
    account_type=2,
    bank_name="DEUTSCHE BANK AG",
    swift_code="DEUTDEFFXXX",
    currency=1,
)
COMPANY_NAME = "Gr company"
REGISTRATION_NR = "123123SFF"
DOCUMENT_NR = "345678"
LEGAL_NON_RES_ENTITY = LegalEntity(
    company_name="Gr company",
    registration_nr="123123SFF",
    legal_address="New-York, str. Abc 123",
    legal_address_postcode="123456",
    registration_scan={"filename": "image.png"},
    registration_scan_key=12345,
    vat_nr="111111111",
)
DEFAULT_BANK_INFO = Bic(
    bic=BIC,
    name="ПАО Сбербанк",
    city="Москва",
    correspondent_account="30101810400000000225",
)
RU_SEPARATOR = " и "
EN_SEPARATOR = " and "

EXCLUDED_COUNTRIES = (
    10104,
    108137,
    20957,
    10017,
    10536,
    10542,
)
