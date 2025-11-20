from common.appform.test_data.form_types_data import FormTypesData
from common.appform.test_data.test_data import (
    DEFAULT_INN,
    INDIVIDUAL_INN,
)

FORM_TYPE_TABLE_MAPPING = {
    FormTypesData.LEGAL_ENTITY_RU: dict(
        table_name="signup_residentlegalblock", inn=DEFAULT_INN
    ),
    FormTypesData.SELF_EMPLOYED_RU: dict(
        table_name="signup_residentpersonalblock", inn=INDIVIDUAL_INN
    ),
}
