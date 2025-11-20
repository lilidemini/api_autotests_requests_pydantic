import allure
import pytest

from common.appform.test_data.form_types_data import FormTypesData
from partner_bloggers.backend.registration.helpers import ReferralRegistration


@pytest.mark.parametrize(
    "form_type", [FormTypesData.LEGAL_ENTITY_RU, FormTypesData.SELF_EMPLOYED_RU]
)
@pytest.mark.parametrize("is_trial", [True, False])
@pytest.mark.parametrize("is_fraud", [True, False])
@allure.id(869174)
@allure.title("Проверка регистрации по реферальной ссылке")
def test_referral_registration(
    get_referrer_with_fraud_conditions, is_trial, is_fraud, form_type: FormTypesData
):
    api_client, login, clid = get_referrer_with_fraud_conditions
    ReferralRegistration(
        api_client=api_client, fake_login=login
    ).verify_referral_registration(clid=clid, is_fraud=is_fraud, form_type=form_type)
