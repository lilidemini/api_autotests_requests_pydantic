import allure

from common.appform.test_data.form_types_data import FormTypesData
from common.common.base_models import PassportUserStructure
from common.common.db_client import DbClient
from common.common.waiters import (
    wait_for_equals_in_db,
    wait_for_value_not_empty_in_db,
)
from common.pg_queries.queries import RegistrationQueries
from common.registration.helpers import Registration
from common.registration.models import (
    BaseRegistrationPlace,
    TypePlace,
)
from common.services.test_data import Service
from common.users.db_actions import PartnerBloggersUser
from common.users.test_data import get_fake_login_user
from conf_func import f_get_client_with_new_user
from partner_bloggers.conf_func import (
    f_approve_place,
    f_fill_signup_form,
)


class PartnerBloggersRegistration(Registration):
    @allure.step("Проверка создания площадки при регистрации в РСЯдБ")
    def check_creation_of_pb_place_after_reg(
        self, reg_places: list[BaseRegistrationPlace]
    ) -> None:
        pb_places_name = sorted(
            PartnerBloggersUser(
                structure=get_fake_login_user(self.fake_login)
            ).get_user_pb_places_name()
        )
        reg_places.sort(key=lambda place: place.link)
        assert len(reg_places) == len(pb_places_name), (
            f"Количество площадок, созданных при регистрации в РСЯдБ "
            f"{len(pb_places_name)} != ожидаемому {len(reg_places)}"
        )
        assert all(
            place.link == place_name
            for place, place_name in zip(reg_places, pb_places_name, strict=False)
        ), f"Название площадки {pb_places_name} != ссылке, указанной при регистрации {reg_places}"


class ReferralRegistration(PartnerBloggersRegistration):
    @allure.step("Регистрация пользователя по реферальной программе")
    def create_referral_user(
        self, clid: int, form_type: FormTypesData
    ) -> PassportUserStructure:
        api, referral = f_get_client_with_new_user()
        additional_params = dict(
            referrer=f"{Service.CPA.name.lower()}?clid={clid}",
            type_place=TypePlace.VK_GROUP,
        )
        f_approve_place(
            api_client=api, user=referral, service=Service.CPA, **additional_params
        )
        f_fill_signup_form(
            api_client=api,
            user=referral,
            service=Service.CPA,
            form_type=form_type,
        )
        return referral

    @staticmethod
    @allure.step("Получение клида реферера из БД")
    def get_referrer_clid(referral: PassportUserStructure) -> int:
        query = RegistrationQueries.GET_REFERRER_CLID.get_query(
            referral_id=referral.uid, service_id=Service.CPA
        )
        return wait_for_value_not_empty_in_db(query=query)

    @staticmethod
    @allure.step("Изменение дефолтного фрода реферальной регистрации")
    def change_default_fraud(referral: PassportUserStructure) -> None:
        query = RegistrationQueries.UPDATE_REFERRAL_REGISTRATION_FRAUD.get_query(
            referral_id=referral.uid, possible_fraud=False
        )
        with DbClient() as db:
            db.cursor.execute(query=query)

    @staticmethod
    @allure.step("Ожидание проверки фрода реферальной регистрации")
    def wait_for_fraud_check(
        referral: PassportUserStructure, *, is_fraud: bool
    ) -> None:
        query = RegistrationQueries.REFERRAL_REGISTRATION_FRAUD.get_query(
            referral_id=referral.uid, service_id=Service.CPA
        )
        wait_for_equals_in_db(query=query, expected_value=is_fraud)

    @allure.step("Проверка регистрации по реферальной ссылке")
    def verify_referral_registration(
        self, clid: int, form_type: FormTypesData, *, is_fraud: bool
    ) -> None:
        referral = self.create_referral_user(clid=clid, form_type=form_type)
        assert clid == self.get_referrer_clid(
            referral=referral
        ), "Не совпадает клид реферальной регистрации"
        if is_fraud:
            self.change_default_fraud(referral=referral)
        self.wait_for_fraud_check(referral=referral, is_fraud=is_fraud)
