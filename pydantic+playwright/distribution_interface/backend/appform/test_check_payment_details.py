from http import HTTPStatus

import allure
import pytest

from common.appform.constants import (
    ACCOUNT_FIELD,
    ACCOUNT_NUM_WITH_LEN_3,
    ACCOUNT_NUM_WITH_LEN_19,
    ACCOUNT_NUM_WITH_LEN_21,
    CurrencyCode,
    Errors,
    LegalForm,
    PaymentPatterns,
)
from common.appform.helpers import AppFormBackend
from common.appform.models import Bank
from common.appform.test_data.states import AppFormState
from common.appform.utils import get_payment_details
from common.common.base_enums import FormType
from common.common.utills import generate_random_string_with_symbols


@allure.id(822283)
@allure.title("Проверка валидации счета, при вводе недопустимого числа цифр")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "account_nr",
    [ACCOUNT_NUM_WITH_LEN_3, ACCOUNT_NUM_WITH_LEN_19, ACCOUNT_NUM_WITH_LEN_21],
)
@pytest.mark.parametrize(
    ("state", "form_type", "error", "legal_form"),
    [
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.INDIVIDUAL,
            Errors.INCORRECT_LEN_INDIVIDUAL,
            None,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.SELF_EMPLOYED,
            Errors.INCORRECT_LEN_INDIVIDUAL,
            None,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.LEGAL_ENTITY,
            Errors.INCORRECT_LEN_LEGAL,
            LegalForm.LLC,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.LEGAL_ENTITY,
            Errors.INCORRECT_LEN_IE,
            LegalForm.IE,
        ),
    ],
)
def test_check_account_number_len_validation(
    get_user_with_app_form_in_state, state, form_type, account_nr, error, legal_form
):
    api_client, login = get_user_with_app_form_in_state
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    bank_data = Bank(
        bank_type=1,
        bic=get_payment_details(form_type=form_type)["bank_id"],
        account_nr=account_nr,
    )
    app_form.check_fill_bank_error(
        form_type=form_type,
        bank_data=bank_data,
        status_code=HTTPStatus.BAD_REQUEST,
        field=ACCOUNT_FIELD,
        error=error,
    )


@allure.id(822285)
@allure.title("Проверка валидации счета, при вводе недопустимых символов")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type", "error", "legal_form"),
    [
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.INDIVIDUAL,
            Errors.INCORRECT_LEN_INDIVIDUAL,
            None,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.SELF_EMPLOYED,
            Errors.INCORRECT_LEN_INDIVIDUAL,
            None,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.LEGAL_ENTITY,
            Errors.INCORRECT_LEN_LEGAL,
            LegalForm.LLC,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.LEGAL_ENTITY,
            Errors.INCORRECT_LEN_IE,
            LegalForm.IE,
        ),
    ],
)
def test_check_account_number_symbols_validation(
    get_user_with_app_form_in_state, state, form_type, error, legal_form
):
    api_client, login = get_user_with_app_form_in_state
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    bank_data = Bank(
        bank_type=1,
        bic=get_payment_details(form_type=form_type)["bank_id"],
        account_nr=generate_random_string_with_symbols(),
    )
    app_form.check_fill_bank_error(
        form_type=form_type,
        bank_data=bank_data,
        status_code=HTTPStatus.BAD_REQUEST,
        field=ACCOUNT_FIELD,
        error=error,
    )


@allure.id(822280)
@allure.title("Проверка валидации счета с некорректным кодом валюты")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "currency", [CurrencyCode.USD.value, CurrencyCode.EURO.value, "123"]
)
@pytest.mark.parametrize(
    ("state", "form_type", "error", "legal_form"),
    [
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.INDIVIDUAL,
            Errors.INCORRECT_ACCOUNT_NUM,
            None,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.SELF_EMPLOYED,
            Errors.INCORRECT_ACCOUNT_NUM,
            None,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.LEGAL_ENTITY,
            Errors.INCORRECT_ACCOUNT_NUM,
            LegalForm.JSC,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.LEGAL_ENTITY,
            Errors.INCORRECT_ACCOUNT_NUM_IE,
            LegalForm.IE,
        ),
    ],
)
def test_check_account_number_currency_validation(
    get_user_with_app_form_in_state, state, form_type, currency, error, legal_form
):
    api_client, login = get_user_with_app_form_in_state
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    payment_details = get_payment_details(form_type=form_type)
    bank_data = Bank(
        bank_type=1,
        bic=payment_details["bank_id"],
        account_nr=payment_details[ACCOUNT_FIELD].replace(
            CurrencyCode.RUB.value, currency
        ),
    )
    app_form.check_fill_bank_error(
        form_type=form_type,
        bank_data=bank_data,
        status_code=HTTPStatus.BAD_REQUEST,
        field=ACCOUNT_FIELD,
        error=error,
    )


@allure.id(822279)
@allure.title("Проверка правильности вычисления контрольной суммы расчетного счета")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type", "legal_form"),
    [
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.INDIVIDUAL,
            None,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.SELF_EMPLOYED,
            None,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.LEGAL_ENTITY,
            LegalForm.PJSC,
        ),
    ],
)
def test_check_counting_checksum_in_account_number(
    get_user_with_app_form_in_state, state, form_type, legal_form
):
    api_client, login = get_user_with_app_form_in_state
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    payment_details = get_payment_details(form_type=form_type)
    bank_data = Bank(
        bank_type=1,
        bic=payment_details["bank_id"],
        account_nr=app_form.change_account_number(
            number=payment_details[ACCOUNT_FIELD], make_valid=False
        ),
        actual_address_same=True,
    )
    app_form.check_fill_bank_error(
        form_type=form_type,
        bank_data=bank_data,
        status_code=HTTPStatus.BAD_REQUEST,
        field=ACCOUNT_FIELD,
        error=Errors.INCORRECT_ACCOUNT_NUM_SHORT,
    )
    app_form.fill_bank(
        form_type=form_type,
        bank_data=Bank(
            bank_type=1,
            bic=payment_details["bank_id"],
            account_nr=app_form.change_account_number(
                number=payment_details[ACCOUNT_FIELD], make_valid=True
            ),
            actual_address_same=True,
        ),
    )


@allure.id(822286)
@allure.title("Проверка заполнения расчетного счета для физлица")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type"),
    [(AppFormState.PAYMENT_DETAILS, FormType.INDIVIDUAL)],
)
@pytest.mark.parametrize(
    "pattern", [PaymentPatterns.INDIVIDUAL_DEPOSIT, PaymentPatterns.INDIVIDUAL_CARD]
)
def test_check_valid_individual_account_number(
    get_user_with_app_form_in_state, state, form_type, pattern
):
    api_client, login = get_user_with_app_form_in_state
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    payment_details = get_payment_details(form_type=form_type, pattern=pattern)
    app_form.fill_bank(
        form_type=form_type,
        bank_data=Bank(
            bank_type=1,
            bic=payment_details["bank_id"],
            account_nr=payment_details[ACCOUNT_FIELD],
            actual_address_same=True,
        ),
    )


@allure.id(822278)
@allure.title("Проверка валидации расчетного счета для физлица")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type"),
    [(AppFormState.PAYMENT_DETAILS, FormType.INDIVIDUAL)],
)
@pytest.mark.parametrize("pattern", PaymentPatterns.get_invalid_for_individual())
def test_check_individual_account_number_validation(
    get_user_with_app_form_in_state, state, form_type, pattern
):
    api_client, login = get_user_with_app_form_in_state
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    payment_details = get_payment_details(form_type=form_type, pattern=pattern)
    bank_data = Bank(
        bank_type=1,
        bic=payment_details["bank_id"],
        account_nr=payment_details[ACCOUNT_FIELD],
        actual_address_same=True,
    )
    app_form.check_fill_bank_error(
        form_type=form_type,
        bank_data=bank_data,
        status_code=HTTPStatus.BAD_REQUEST,
        field=ACCOUNT_FIELD,
        error=Errors.ACCOUNT_NUM_WITH_CARD,
    )


@allure.id(822284)
@allure.title("Проверка заполнения расчетного счета для юр лица")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type"),
    [(AppFormState.SUBMIT, FormType.LEGAL_ENTITY)],
)
@pytest.mark.parametrize(
    "legal_form", [LegalForm.LLC, LegalForm.JSC, LegalForm.PJSC, LegalForm.OTHER]
)
@pytest.mark.parametrize("pattern", [PaymentPatterns.LEGAL_GOV, PaymentPatterns.LEGAL])
def test_check_valid_legal_account_number(
    get_user_with_app_form_in_state, state, form_type, pattern, legal_form
):
    api_client, login = get_user_with_app_form_in_state
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    payment_details = get_payment_details(form_type=form_type, pattern=pattern)
    app_form.fill_bank(
        form_type=form_type,
        bank_data=Bank(
            bank_type=1,
            bic=payment_details["bank_id"],
            account_nr=payment_details[ACCOUNT_FIELD],
            actual_address_same=True,
        ),
    )


@allure.id(822282)
@allure.title("Проверка валидации расчетного счета для юр лица")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type"),
    [(AppFormState.SUBMIT, FormType.LEGAL_ENTITY)],
)
@pytest.mark.parametrize(
    "legal_form", [LegalForm.LLC, LegalForm.JSC, LegalForm.PJSC, LegalForm.OTHER]
)
@pytest.mark.parametrize("pattern", PaymentPatterns.get_invalid_for_legal())
def test_check_legal_account_number_validation(
    get_user_with_app_form_in_state, state, form_type, pattern, legal_form
):
    api_client, login = get_user_with_app_form_in_state
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    payment_details = get_payment_details(form_type=form_type, pattern=pattern)
    bank_data = Bank(
        bank_type=1,
        bic=payment_details["bank_id"],
        account_nr=payment_details[ACCOUNT_FIELD],
        actual_address_same=True,
    )
    app_form.check_fill_bank_error(
        form_type=form_type,
        bank_data=bank_data,
        status_code=HTTPStatus.BAD_REQUEST,
        field=ACCOUNT_FIELD,
        error=Errors.ACCOUNT_NUM_LEGAL,
    )


@allure.id(822287)
@allure.title("Проверка заполнения расчетного счета для ИП")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type", "legal_form"),
    [(AppFormState.PAYMENT_DETAILS, FormType.LEGAL_ENTITY, LegalForm.IE)],
)
@pytest.mark.parametrize("pattern", [PaymentPatterns.LEGAL_IE])
def test_check_valid_ie_account_number(
    get_user_with_app_form_in_state, state, form_type, pattern, legal_form
):
    api_client, login = get_user_with_app_form_in_state
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    payment_details = get_payment_details(form_type=form_type, pattern=pattern)
    app_form.fill_bank(
        form_type=form_type,
        bank_data=Bank(
            bank_type=1,
            bic=payment_details["bank_id"],
            account_nr=payment_details[ACCOUNT_FIELD],
            actual_address_same=True,
        ),
    )


@allure.id(822281)
@allure.title("Проверка валидации расчетного счета для ИП")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type", "legal_form"),
    [(AppFormState.SUBMIT, FormType.LEGAL_ENTITY, LegalForm.IE)],
)
@pytest.mark.parametrize("pattern", PaymentPatterns.get_invalid_for_ie())
def test_check_ie_account_number_validation(
    get_user_with_app_form_in_state, state, form_type, pattern, legal_form
):
    api_client, login = get_user_with_app_form_in_state
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    payment_details = get_payment_details(form_type=form_type, pattern=pattern)
    bank_data = Bank(
        bank_type=1,
        bic=payment_details["bank_id"],
        account_nr=payment_details[ACCOUNT_FIELD],
        actual_address_same=True,
    )
    app_form.check_fill_bank_error(
        form_type=form_type,
        bank_data=bank_data,
        status_code=HTTPStatus.BAD_REQUEST,
        field=ACCOUNT_FIELD,
        error=Errors.ACCOUNT_NUM_IE,
    )


@allure.id(822296)
@allure.title("Проверка заполнения расчетного счета с пробелами")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("state", "form_type", "legal_form", "pattern"),
    [
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.INDIVIDUAL,
            None,
            PaymentPatterns.INDIVIDUAL_CARD,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.SELF_EMPLOYED,
            None,
            PaymentPatterns.INDIVIDUAL_DEPOSIT,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.LEGAL_ENTITY,
            LegalForm.JSC,
            PaymentPatterns.LEGAL,
        ),
        (
            AppFormState.PAYMENT_DETAILS,
            FormType.LEGAL_ENTITY,
            LegalForm.IE,
            PaymentPatterns.LEGAL_IE,
        ),
    ],
)
def test_check_valid_account_number_with_spaces(
    get_user_with_app_form_in_state, state, form_type, pattern, legal_form
):
    api_client, login = get_user_with_app_form_in_state
    app_form = AppFormBackend(api_client=api_client, fake_login=login)
    payment_details = get_payment_details(form_type=form_type, pattern=pattern)
    account_nr = payment_details[ACCOUNT_FIELD]
    middle = int(len(account_nr) / 2)
    app_form.fill_bank(
        form_type=form_type,
        bank_data=Bank(
            bank_type=1,
            bic=payment_details["bank_id"],
            account_nr=f" {account_nr[:middle]} {account_nr[middle:]} ",
            actual_address_same=True,
        ),
    )
