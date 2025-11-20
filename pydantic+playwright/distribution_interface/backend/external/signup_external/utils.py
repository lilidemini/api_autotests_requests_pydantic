import allure

from common.common.pg_actions import get_bank_info_from_db

from distribution_interface.backend.appform.models import (
    Bic,
    SignupState,
)
from distribution_interface.backend.appform.test_data import AppFormState


@allure.step("Сравнение информации о банке из внешней ручки и БД")
def check_bank_info_from_db(bic: str, actual_bic_info: Bic):
    db_bic_info = get_bank_info_from_db(bank_id=bic)
    db_bic_info = Bic(
        bic=bic,
        name=db_bic_info.name,
        city=db_bic_info.city,
        correspondent_account=db_bic_info.correspondentaccount,
    )
    assert (
        actual_bic_info == db_bic_info
    ), "Банковская информация из внешней ручке не соответствует данным из базы"


@allure.step("Преобразование состояния анкеты для внешней ручки")
def prepare_expected_state(expected_state: SignupState, state: AppFormState):
    if state == AppFormState.SUBMIT:
        expected_state.state = "submit"
    elif state in [
        AppFormState.PERSONAL,
        AppFormState.SNILS,
        AppFormState.COMPANY_DETAILS_NON_RES,
        AppFormState.COMPANY_DETAILS,
        AppFormState.SIGNER_NON_RES,
    ]:
        expected_state.state = "type"
