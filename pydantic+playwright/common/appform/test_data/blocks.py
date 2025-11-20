from copy import deepcopy
from enum import Enum

from common.appform.models import (
    AppFormBlock,
    Bank,
    LegalEntity,
    LegalForm,
    Pdf,
    SelfEmployed,
    Signer,
)
from common.appform.test_data.form_types_data import FormTypesData
from common.appform.test_data.states import States
from common.appform.test_data.test_data import INDIVIDUAL_INN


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
