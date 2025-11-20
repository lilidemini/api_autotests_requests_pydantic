from enum import Enum

from common.appform.models import SignupState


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
