from copy import deepcopy
from enum import (
    Enum,
    unique,
)

from common.common.base_enums import FormType
from common.services.test_data import Service

from distribution_interface.backend.appform.models import (
    AppFormBlock,
    Bank,
    Bic,
    CountriesStructure,
    FormTypes,
    LegalEntity,
    LegalForm,
    Pdf,
    Personal,
    SelfEmployed,
    Signer,
    SignupState,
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


@unique
class FormTypesData(Enum):
    INDIVIDUAL_RU = dict(
        id="individual",
        label="Физическое лицо",
        description="Вы не самозанятый, не индивидуальный предприниматель и не представитель компании.",
    )
    INDIVIDUAL_EN = dict(
        id="individual",
        label="Individual",
        description="You are not self-employed, an individual entrepreneur or a company representative.",
    )
    SELF_EMPLOYED_RU = dict(
        id="self_employed",
        label="Самозанятый или физическое лицо",
        description="Вы можете работать как самозанятый с {services} уже сейчас. "
        "С остальными сервисами — как физическое лицо.",
    )
    SELF_EMPLOYED_EN = dict(
        id="self_employed",
        label="Self-employed or individual",
        description="You can work as a self-employed person with {services} now. "
        "With other services — as an individual.",
    )
    LEGAL_ENTITY_RU = dict(
        id="legal_entity",
        label="Юридическое лицо или индивидуальный предприниматель",
        description="",
    )
    LEGAL_ENTITY_EN = dict(
        id="legal_entity",
        label="Legal entity or Individual entrepreneur",
        description="",
    )

    @classmethod
    def get_data(
        cls, lang: str, services_str: str, form_types: list[FormType]
    ) -> list[FormTypes, ...]:
        have_self_employed = FormType.SELF_EMPLOYED in form_types
        return [
            FormTypes(
                id=form_type.value.get("id"),
                label=form_type.value.get("label"),
                description=form_type.value.get("description").format(
                    services=services_str
                ),
            )
            for form_type in cls
            if form_type.name.endswith(lang.upper())
            and (
                not form_type.name.startswith(FormType.SELF_EMPLOYED.name)
                or have_self_employed
            )
        ]


EXCLUDED_COUNTRIES = (
    10104,
    108137,
    20957,
    10017,
    10536,
    10542,
)


def get_all_conditions(service: Service):
    conditions = (
        (FormType.INDIVIDUAL, False),
        (FormType.SELF_EMPLOYED, True),
        (FormType.LEGAL_ENTITY, True),
        (FormType.LEGAL_ENTITY, False),
    )
    if Service.without_resident_individuals(service=service):
        return conditions
    return *conditions, (FormType.INDIVIDUAL, True)


class States(Enum):
    START = SignupState(
        state="type",
        blocks=["type"],
        is_closed=False,
    )
    LEGAL = SignupState(
        state="legal_entity",
        blocks=["type", "legal_entity", "signer", "bank", "pdf"],
        last_block="pdf",
        is_closed=False,
    )
    LEGAL_NON_RES = SignupState(
        state="legal_entity_nonresident",
        blocks=[
            "type",
            "legal_entity_nonresident",
            "signer_nonresident",
            "bank_nonresident",
            "pdf",
        ],
        last_block="pdf",
        is_closed=False,
    )
    PERSONAL = SignupState(
        state="personal",
        blocks=["type", "personal", "snils", "bank", "pdf"],
        last_block="pdf",
        is_closed=False,
    )
    PERSONAL_NON_RES = SignupState(
        state="personal_nonresident",
        blocks=["type", "personal_nonresident", "bank_nonresident", "pdf"],
        last_block="pdf",
        is_closed=False,
    )
    SELF_EMPLOYED = SignupState(
        state="self_employed",
        blocks=["type", "personal", "self_employed", "snils", "bank", "pdf"],
        last_block="pdf",
        is_closed=False,
    )
    SNILS = SignupState(
        state="snils",
        blocks=["type", "personal", "self_employed", "snils", "bank", "pdf"],
        last_block="pdf",
        is_closed=False,
    )
    BANK = SignupState(
        state="bank",
        blocks=["type", "personal", "self_employed", "snils", "bank", "pdf"],
        last_block="pdf",
        is_closed=False,
    )
    LAST_STEP = SignupState(
        state="pdf",
        blocks=["pdf"],
        last_block="pdf",
        is_closed=True,
    )
    CHANGE_BANK_STATE = SignupState(
        state="bank_nonresident",
        blocks=["bank_nonresident", "pdf"],
        last_block="pdf",
        is_closed=True,
    )


class BlocksRU(Enum):
    LEGAL_ENTITY = LegalEntity(
        vat_rate=3,
        possible_legal_forms=[
            LegalForm(id=1, label="ООО", slug="llc"),
            LegalForm(id=2, label="АО", slug="jsc"),
            LegalForm(id=3, label="ПАО", slug="pjsc"),
            LegalForm(id=4, label="ИП", slug="ie"),
            LegalForm(id=5, label="Прочее", slug="other"),
        ],
        possible_vat_rates=[
            LegalForm(id=4, label="Не облагается НДС", slug="not_vat"),
            LegalForm(id=6, label="5%", slug="percent_5"),
            LegalForm(id=7, label="7%", slug="percent_7"),
            LegalForm(id=3, label="20%", slug="percent_20"),
        ],
    )
    SIGNER = Signer(
        document_type=6,
        possible_document_types=[
            LegalForm(id=6, label="Устава", slug="chapter"),
            LegalForm(id=7, label="Доверенности", slug="power_of_attorney"),
        ],
    )
    SIGNER_NON_RES = Signer(
        document_type=6,
        possible_document_types=[
            LegalForm(id=6, label="Устава", slug="chapter"),
            LegalForm(id=7, label="Доверенности", slug="power_of_attorney"),
            LegalForm(
                id=14,
                label="Выписки из торгового реестра",
                slug="trade_register_certificate",
            ),
        ],
    )
    BANK = Bank(
        bank_type=1,
        actual_address_same=True,
        possible_bank_types=[
            LegalForm(id=1, label="Расчётный счёт", slug="bank"),
        ],
    )
    BANK_NON_RES = Bank(
        account_type=2,
        possible_account_types=[
            LegalForm(id=2, label="IBAN", slug="iban"),
            LegalForm(id=3, label="Расчетный счет", slug="checking"),
        ],
        possible_currencies=[
            LegalForm(id=1, label="Доллар США", slug="usd"),
            LegalForm(id=3, label="Евро", slug="eur"),
        ],
    )
    BANK_INDIVIDUAL = Bank(
        bank_type=1,
        actual_address_same=True,
        possible_bank_types=[
            LegalForm(id=1, label="Расчётный счёт", slug="bank"),
        ],
    )
    PDF = Pdf(
        legal_url="https://yandex.ru/legal/distribution_agreement/",
        services=[],
    )
    PDF_NON_RES = Pdf(
        legal_url="https://yandex.com/legal/distribution_agreement/",
        services=[],
    )
    SELF_EMPLOYED = SelfEmployed(
        inn=INDIVIDUAL_INN,
        fns_status="BOUND",
    )


class BlocksEN(Enum):
    LEGAL_ENTITY = LegalEntity(
        vat_rate=3,
        possible_legal_forms=[
            LegalForm(id=1, label="LLC", slug="llc"),
            LegalForm(id=2, label="JSC", slug="jsc"),
            LegalForm(id=3, label="PJSC", slug="pjsc"),
            LegalForm(id=4, label="Individual entrepreneur", slug="ie"),
            LegalForm(id=5, label="Other", slug="other"),
        ],
        possible_vat_rates=[
            LegalForm(id=4, label="Not subject to VAT", slug="not_vat"),
            LegalForm(id=6, label="5%", slug="percent_5"),
            LegalForm(id=7, label="7%", slug="percent_7"),
            LegalForm(id=3, label="20%", slug="percent_20"),
        ],
    )
    SIGNER = Signer(
        document_type=6,
        possible_document_types=[
            LegalForm(id=6, label="Charter", slug="chapter"),
            LegalForm(id=7, label="Power of attorney", slug="power_of_attorney"),
        ],
    )
    SIGNER_NON_RES = Signer(
        document_type=6,
        possible_document_types=[
            LegalForm(id=6, label="Charter", slug="chapter"),
            LegalForm(id=7, label="Power of attorney", slug="power_of_attorney"),
            LegalForm(
                id=14,
                label="Trade register certificate",
                slug="trade_register_certificate",
            ),
        ],
    )
    BANK = Bank(
        bank_type=1,
        actual_address_same=True,
        possible_bank_types=[
            LegalForm(id=1, label="Payment account", slug="bank"),
        ],
    )
    BANK_NON_RES = Bank(
        account_type=2,
        possible_account_types=[
            LegalForm(id=2, label="IBAN", slug="iban"),
            LegalForm(id=3, label="Account", slug="checking"),
        ],
        possible_currencies=[
            LegalForm(id=1, label="US Dollar", slug="usd"),
            LegalForm(id=3, label="Euro", slug="eur"),
        ],
    )
    BANK_INDIVIDUAL = Bank(
        bank_type=1,
        actual_address_same=True,
        possible_bank_types=[
            LegalForm(id=1, label="Payment account", slug="bank"),
        ],
    )
    PDF = Pdf(
        legal_url="https://yandex.ru/legal/distribution_agreement/",
        services=[],
    )
    PDF_NON_RES = Pdf(
        legal_url="https://yandex.com/legal/distribution_agreement/",
        services=[],
    )
    SELF_EMPLOYED = SelfEmployed(
        inn=INDIVIDUAL_INN,
        fns_status="BOUND",
    )


BLOCKS = {"ru": BlocksRU, "en": BlocksEN}


def get_blocks(lang: str, *, is_resident: bool, form_type: FormTypesData):
    blocks = BLOCKS.get(lang)
    match form_type:
        case FormTypesData.LEGAL_ENTITY_RU:
            return AppFormBlock(
                signup_state=(
                    States.LEGAL if is_resident else States.LEGAL_NON_RES
                ).value,
                bank=(blocks.BANK if is_resident else blocks.BANK_NON_RES).value,
                legal_entity=blocks.LEGAL_ENTITY.value
                if is_resident
                else LegalEntity(),
                signer=(blocks.SIGNER if is_resident else blocks.SIGNER_NON_RES).value,
                pdf=deepcopy(blocks.PDF if is_resident else blocks.PDF_NON_RES).value,
            )
        case FormTypesData.INDIVIDUAL_RU:
            return AppFormBlock(
                signup_state=(
                    States.PERSONAL if is_resident else States.PERSONAL_NON_RES
                ).value,
                bank=(
                    blocks.BANK_INDIVIDUAL if is_resident else blocks.BANK_NON_RES
                ).value,
                pdf=deepcopy(blocks.PDF if is_resident else blocks.PDF_NON_RES).value,
            )
        case FormTypesData.SELF_EMPLOYED_RU:
            personal = deepcopy(States.PERSONAL.value)
            personal.blocks.insert(2, "self_employed")
            return AppFormBlock(
                signup_state=personal,
                bank=(
                    blocks.BANK_INDIVIDUAL if is_resident else blocks.BANK_NON_RES
                ).value,
                self_employed=deepcopy(blocks.SELF_EMPLOYED.value),
                pdf=deepcopy(blocks.PDF if is_resident else blocks.PDF_NON_RES).value,
            )


class ErrorMessages:
    ONLY_FROM_RUS = "Можно выбрать только Россию"


class AppFormState(Enum):
    PERSONAL = 2
    SNILS = 3
    PAYMENT_DETAILS = 4
    COMPANY_DETAILS = 5
    SIGNER = 6
    SIGNER_NON_RES = 7
    PAYMENT_DETAILS_LEGAL = 8
    COMPANY_DETAILS_NON_RES = 9
    SUBMIT = 99
