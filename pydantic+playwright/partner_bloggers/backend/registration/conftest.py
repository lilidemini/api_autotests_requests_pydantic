import allure
import pytest

from common.appform.test_data.form_types_data import FormTypesData
from common.common.base_enums import FormType
from common.common.db_client import DbClient
from common.pg_queries.queries import PlacesQueries
from common.registration.models import TypePlace
from common.services.test_data import Service
from common.users.db_actions import PartnerBloggersUser
from partner_bloggers.backend.registration.utils import (
    delete_appforms_by_inn,
    update_appform_inn,
)


@pytest.fixture
@allure.step("Получение ссылки на площадку из БД")
def get_existing_place_link(type_place: TypePlace):
    query = PlacesQueries.PLACE_LINK_BY_TYPE_PLACE.get_query(
        type_place_id=type_place.id
    )
    with DbClient() as db:
        link = db.get_first_value(query=query)
    assert link, "Не удалось получить ссылку на площадку из БД"
    return link


@pytest.fixture
def get_referrer_with_fraud_conditions(
    get_admin_client, form_type: FormTypesData, *, is_trial: bool, is_fraud: bool
):
    referrer_with_clid = PartnerBloggersUser.get_pb_user_with_clid(
        service=Service.CPA,
        is_trial=is_trial,
        form_type=FormType.get_type_by_form_types_data(form_type),
    )
    if not referrer_with_clid:
        pytest.skip("Не найден подходящий пользователь")

    with allure.step("Подготовка условий для проверки фрода реферальной регистрации"):
        login, clid = referrer_with_clid
        if is_fraud:
            update_appform_inn(form_type=form_type, login=login)
        else:
            delete_appforms_by_inn(form_type=form_type)

    return get_admin_client, login, clid
