import random

from enum import Enum

import allure

from common.appform.constants import LegalForm
from common.appform.models import AppformStateModel
from common.appform.test_data.states import AppFormState
from common.common.base_enums import (
    ClidType,
    Condition,
    FormType,
    Site,
)
from common.common.base_models import (
    PassportUserStructure,
    UserSignupFormModel,
)
from common.common.db_client import DbClient
from common.common.roles import (
    Role,
    Roles,
)
from common.common.waiters import wait_for_value_not_empty_in_db
from common.contract.test_data import Residency
from common.onboarding.common.constants import TimelineStatus
from common.pg_queries.queries import (
    AppformQueries,
    ClidsQueries,
    CommonQueries,
    ContractsQueries,
    PlacesQueries,
    UserSelectionQueries,
)
from common.places.constants import PlaceStatus
from common.places.models import (
    EmptyPlaceStructure,
    PlacesStructure,
    PlaceStatusEnum,
)
from common.registration.models import TypePlace
from common.services.test_data import Service
from common.users.test_data import get_fake_login_user
from config import conf
from partner_bloggers.backend.posts.constants import (
    PostStatus,
    ScenarioType,
)
from partner_bloggers.backend.posts.test_data import PostRejectReasons
from psycopg2.extras import (
    RealDictCursor,
    RealDictRow,
)


class UsersEndpoints(Enum):
    REMOVE_USER_BACKEND = "/assessors/real_tie_up_loose_ends/{user_name}/?session_id=fakesession:{session_id}"
    REMOVE_USER_FRONTEND = "/v2/assessors/delete/?login={user_name}"


USERS_BLACKLIST = (
    1073517350,
    24027041,
    1569834931,
    50592175,
    132976785,
    1959070647,
    654176211,
    1621051887,
    561506650,
    289551311,
    1673637697,
)
APPFORM_USERS_BLACKLIST = []
NON_RESIDENT_INVITED_USER = 392737270
ACTIVE_USER_STATUS = 3
RETRIES_COUNT = 5


class User:
    def __init__(self, structure: PassportUserStructure) -> None:
        self.structure = structure

    @staticmethod
    def get_partner_by_role(role: Role) -> str:
        with allure.step(f"Получение партнера с контрактом с ролью {role.value}"):
            query = UserSelectionQueries.PARTNER_BY_ROLE.get_query(
                role=role.value, blacklist=USERS_BLACKLIST
            )
            with DbClient() as db:
                return db.get_first_value(query=query)

    @staticmethod
    def get_user_by_role(role: Role) -> str:
        with allure.step(f"Получение пользователя с ролью {role.value}"):
            query = UserSelectionQueries.USER_BY_ROLE.get_query(
                role=role.value, status_id=ACTIVE_USER_STATUS, blacklist=USERS_BLACKLIST
            )
            with DbClient() as db:
                return db.get_first_value(query=query)

    @staticmethod
    def get_user_by_role_and_service(role: Role, service: Service) -> str:
        with allure.step(f"Получение пользователя с ролью {role.value}"):
            query = UserSelectionQueries.USER_BY_ROLE_AND_SERVICE.get_query(
                role=role.value, status_id=ACTIVE_USER_STATUS, service_id=service.value
            )
            with DbClient() as db:
                return db.get_first_value(query=query)

    @staticmethod
    @allure.step("Получение пользователя по айдишнику")
    def get_user_by_id(user_id: int) -> str:
        with DbClient() as db:
            return db.get_first_value(
                query=UserSelectionQueries.USER_BY_ID.get_query(id=user_id)
            )

    @staticmethod
    def get_manager_by_role(role: Role) -> str:
        with allure.step(f"Получение менеджера с ролью {role.value}"):
            query = UserSelectionQueries.MANAGER_BY_ROLE.get_query(
                role=role.value, status_id=1
            )
            with DbClient() as db:
                return db.get_first_value(query=query)

    @staticmethod
    @allure.step("Получение активных пользователей дистрибуции")
    def get_active_di_users(users_count: int) -> list:
        with DbClient() as db:
            return db.get_list(
                query=UserSelectionQueries.ACTIVE_DI_USERS.get_query(
                    blacklist=USERS_BLACKLIST,
                    users_count=users_count,
                )
            )

    @staticmethod
    @allure.title("Проверка наличия роли {role.value} у пользователя")
    def check_user_has_role(login: str, role: Role) -> list:
        with DbClient() as db:
            return db.get_list(
                query=UserSelectionQueries.USER_ROLE.get_query(
                    login=login, role=role.value
                )
            )

    @staticmethod
    @allure.title("Проверка статуса пользователя")
    def get_user_status(login: str) -> list:
        with DbClient() as db:
            return db.get_first_value(
                query=UserSelectionQueries.USER_STATUS.get_query(login=login)
            )

    @staticmethod
    @allure.step("Получение пользователя для проверки промо c сервисами {services}")
    def get_user_with_contract_for_check_promo(
        services: list[Service], form_type_id: FormType, promo_service: Service
    ) -> str:
        services = ", ".join(str(service.value) for service in services)
        query = UserSelectionQueries.USER_WITH_CONTRACT_AND_PROMO.get_query(
            services=services,
            form_type_id=form_type_id,
            promo_service=promo_service,
        )
        with DbClient() as db:
            return db.get_first_value(query=query)

    @staticmethod
    @allure.step("Получение пользователя с созданными креативами")
    def get_user_with_creatives():
        with DbClient() as db:
            return db.get_first_value(
                query=UserSelectionQueries.USER_WITH_CREATIVES.get_query(
                    blacklist=USERS_BLACKLIST,
                )
            )

    @staticmethod
    @allure.step("Получение пользователей с договором для сервиса {service}")
    def get_users_with_contract(service: Service):
        with DbClient() as db:
            return db.get_list(
                query=UserSelectionQueries.USER_WITH_CONTRACT.get_query(
                    service=service,
                    role_id=Roles.get_current_role().value,
                    blacklist=USERS_BLACKLIST,
                )
            )

    @staticmethod
    @allure.step(
        "Получение пользователя с действующим контрактом для сервиса {service}"
    )
    def get_user_with_active_contract(service: Service):
        with DbClient(cursor_factory=RealDictCursor) as db:
            users = User.get_users_with_contract(service)
            random.shuffle(users)
            for user in users:
                end_date_query = ContractsQueries.CONTRACT_DATES.get_query(
                    login=user, service_id=service
                )
                if not db.select_all(end_date_query)[0].get("end_date"):
                    return user
        return None

    @staticmethod
    @allure.step(
        "Получение пользователя с действующими контрактами для сервисов {services}"
    )
    def get_user_with_active_contracts(services: list[Service]):
        with DbClient() as db:
            return db.get_first_value(
                query=UserSelectionQueries.USER_WITH_ACTIVE_CONTRACTS.get_query(
                    services=", ".join(str(service.value) for service in services),
                    contracts_count=len(services),
                )
            )

    @staticmethod
    @allure.step(
        "Получение пользователя с расторгнутым договором для сервиса {service}"
    )
    def get_user_with_terminated_contract(service: Service):
        with DbClient() as db:
            return db.get_first_value(
                query=UserSelectionQueries.USER_WITH_TERMINATED_CONTRACT.get_query(
                    service=service,
                    blacklist=USERS_BLACKLIST,
                    condition=Condition.NOT_EQUAL if conf.is_pb else Condition.EQUAL,
                )
            )

    @staticmethod
    @allure.step("Получение пользователя с чистой анкетой для сервисов {services}")
    def get_user_with_trial(services: list[Service]) -> str:
        services = ", ".join(str(service.value) for service in services)
        with DbClient() as db:
            return db.get_first_value(
                query=UserSelectionQueries.USER_WITH_TRIAL_PROGRAM.get_query(
                    services=services, blacklist=USERS_BLACKLIST
                )
            )

    @staticmethod
    @allure.step("Получение пользователя с отклоненной площадкой")
    def get_user_with_rejected_place(service: Service) -> str:
        with DbClient() as db:
            return db.get_first_value(
                query=UserSelectionQueries.USER_WITH_REJECTED_PLACE.get_query(
                    service=service
                )
            )

    @staticmethod
    @allure.step("Получение пользователя для проверки промо c сервисами {services}")
    def get_user_with_terminated_contract_for_check_promo(
        services: list[Service], form_type_id: FormType, promo_service: Service
    ) -> str:
        services = ", ".join(
            f"{service.value}, {service.value}" for service in services
        )
        query = UserSelectionQueries.USER_WITH_TERMINATED_CONTRACT_AND_PROMO.get_query(
            services=services,
            form_type_id=form_type_id,
            promo_service=promo_service,
        )
        with DbClient() as db:
            return db.get_first_value(query=query)

    @staticmethod
    @allure.step("Получение пользователя с подключенным сервисом {service.name}")
    def get_user_by_added_service(service: Service) -> str:
        query = UserSelectionQueries.USER_BY_SERVICE.get_query(service=service.value)
        with DbClient() as db:
            return db.get_first_value(query=query)

    @staticmethod
    @allure.step("Получение пользователя с определенным количеством контрактов")
    def get_user_with_contracts(
        contracts_number: int, *, is_resident: Residency = Residency.RESIDENT
    ) -> str:
        query = UserSelectionQueries.USER_WITH_EXACT_NUMBER_OF_CONTRACTS.get_query(
            contracts_number=contracts_number,
            is_resident=is_resident.value,
            blacklist=USERS_BLACKLIST,
        )
        with DbClient() as db:
            return db.get_first_value(query=query)

    @staticmethod
    @allure.step(
        "Получение приглашалочного пользователя с определенным количеством контрактов"
    )
    def get_invited_user_with_contracts(contracts_number: int) -> str:
        query = (
            UserSelectionQueries.INVITED_USER_WITH_EXACT_NUMBER_OF_CONTRACTS.get_query(
                contracts_number=contracts_number
            )
        )
        with DbClient() as db:
            return db.get_first_value(query=query)

    @staticmethod
    @allure.step("Получение пользователя для проверки промо {promo_service.name}")
    def get_user_by_specific_form_type(
        promo_service: Service, form_type_id: FormType
    ) -> str:
        query = UserSelectionQueries.USER_BY_FORM_TYPE.get_query(
            promo_service=promo_service, form_type_id=form_type_id
        )
        with DbClient() as db:
            return db.get_first_value(query=query)

    @staticmethod
    @allure.step("Получение пользователя с чистой анкетой для сервисов {services}")
    def get_user_by_empty_app_form(services: list[Service]) -> str | None:
        programs = ", ".join(str(service.value) for service in services)
        query = AppformQueries.USER_WITH_EMPTY_APP_FORM.get_query(
            programs=programs, blacklist=USERS_BLACKLIST
        )
        counter = 0
        with DbClient() as db:
            while counter < RETRIES_COUNT:
                user = db.get_first_value(query=query)
                if user not in APPFORM_USERS_BLACKLIST:
                    APPFORM_USERS_BLACKLIST.append(user)
                    return user
                counter += 1
        return None

    @staticmethod
    @allure.step("Получение пользователя на определенном шаге анкеты")
    def get_user_by_appform_state(
        state: AppFormState,
        form_type: FormType,
        signup_site: Site,
        legal_form: LegalForm | None = None,
        *,
        is_ord_filled: bool = False,
    ) -> str:
        args = AppformStateModel(
            state=state.value,
            form_type=form_type.value,
            is_ord_filled=is_ord_filled,
            signup_site=signup_site.value,
        ).dict()
        if legal_form:
            query = AppformQueries.LEGAL_USER_BY_APP_FORM_STATE.get_query(
                **args, legal_form=legal_form.value
            )
        else:
            query = AppformQueries.USER_BY_APP_FORM_STATE.get_query(**args)
        with DbClient() as db:
            return db.get_first_value(query=query)

    @staticmethod
    @allure.step("Получение пользователя с площадкой в статусе {place_status}")
    def get_user_by_place_status(place_status: PlaceStatus, service: Service) -> str:
        query = UserSelectionQueries.USER_BY_PLACE_STATUS.get_query(
            status_id=place_status.value, service_id=service.value
        )
        with DbClient() as db:
            return db.get_first_value(query=query)

    @staticmethod
    @allure.step("Получение пользователя с невыплаченными актами для сервиса {service}")
    def get_users_with_not_payed_acts(service: Service) -> list[str]:
        with DbClient() as db:
            return db.get_list(
                query=UserSelectionQueries.USER_WITH_NOT_PAYED_ACTS.get_query(
                    service=service.value,
                )
            )

    @allure.step("Получение контрактов пользователя")
    def get_user_contracts(self) -> list[str]:
        with DbClient() as db:
            return db.get_list(
                query=ContractsQueries.USER_CONTRACT_IDS.get_query(
                    login=self.structure.login
                )
            )

    @allure.step("Получение действующих контрактов пользователя")
    def get_user_active_contracts(self) -> list[str]:
        with DbClient() as db:
            return db.get_list(
                query=ContractsQueries.USER_ACTIVE_CONTRACT_IDS.get_query(
                    login=self.structure.login
                )
            )

    @staticmethod
    @allure.title("Получение информации о контрактах у пользователя")
    def get_contracts_info(login: str) -> list:
        with DbClient() as db:
            return db.get_list(
                query=ContractsQueries.CONTRACTS_INFO.get_query(login=login)
            )

    @staticmethod
    @allure.title("Получение информации о контракте")
    def get_contract_info(contract_id: str) -> RealDictRow:
        with DbClient(cursor_factory=RealDictCursor) as db:
            return db.select_all(
                query=ContractsQueries.CONTRACT_INFO.get_query(contract_id=contract_id)
            )[0]

    @allure.step("Получение всех программ")
    def get_user_programs(self) -> list[int]:
        with DbClient() as db:
            return db.get_list(
                query=UserSelectionQueries.USER_PROGRAMS.get_query(
                    login=self.structure.login
                )
            )

    @allure.step("Получение программ, для которых площадки прошли модерацию")
    def get_user_moderated_programs(self) -> list[RealDictRow]:
        with DbClient(cursor_factory=RealDictCursor) as db:
            return db.select_all(
                query=UserSelectionQueries.USER_MODERATED_PROGRAMS.get_query(
                    login=self.structure.login
                )
            )

    @allure.step("Получение подключенных программ")
    def get_user_connected_programs(self) -> list[Service]:
        with DbClient(cursor_factory=RealDictCursor) as db:
            programs = db.select_all(
                query=UserSelectionQueries.USER_CONNECTED_PROGRAMS.get_query(
                    login=self.structure.login
                )
            )
        return [
            Service.get_service_by_id(program["yandex_service_id"])
            for program in programs
        ]

    @allure.step("Получение площадок")
    def get_user_places(self) -> list[RealDictRow]:
        with DbClient(cursor_factory=RealDictCursor) as db:
            return db.select_all(
                query=PlacesQueries.USER_ACTIVE_PLACES.get_query(
                    login=self.structure.login
                )
            )

    @allure.step("Получение клидов")
    def get_user_clids(
        self,
        service: Service | None = None,
        place_status: PlaceStatusEnum | None = None,
    ) -> list[RealDictRow]:
        with DbClient(cursor_factory=RealDictCursor) as db:
            return db.select_all(
                query=ClidsQueries.USER_CLIDS.get_query(
                    login=self.structure.login,
                    additional_params=self._prepare_additional_params(
                        service, place_status
                    ),
                )
            )

    @allure.step("Получение сетов")
    def get_user_sets(
        self,
        service: Service | None = None,
        place_status: PlaceStatusEnum | None = None,
    ) -> list[RealDictRow]:
        with DbClient(cursor_factory=RealDictCursor) as db:
            return db.select_all(
                query=ClidsQueries.USER_SETS.get_query(
                    login=self.structure.login,
                    additional_params=self._prepare_additional_params(
                        service, place_status
                    ),
                )
            )

    @allure.step("Получение пакетов")
    def get_user_packs(
        self,
        service: Service | None = None,
        place_status: PlaceStatusEnum | None = None,
    ) -> list[RealDictRow]:
        with DbClient(cursor_factory=RealDictCursor) as db:
            return db.select_all(
                query=ClidsQueries.USER_PACKS.get_query(
                    login=self.structure.login,
                    additional_params=self._prepare_additional_params(
                        service, place_status
                    ),
                )
            )

    @staticmethod
    @allure.step("Получение клида по типу")
    def get_clid_by_type(login: str, type_id: ClidType) -> str:
        clids = User(structure=get_fake_login_user(login)).get_user_clids(
            place_status=PlaceStatusEnum.ACCEPTED
        )
        return str(
            next(
                iter(
                    clid["clid"]
                    for clid in clids
                    if clid["clid_type_id"] == type_id.value
                )
            )
        )

    @allure.step("Получение клидов для сервиса - {service_id}")
    def get_user_clids_by_service(self, service_id) -> list[RealDictRow]:
        with DbClient() as db:
            return db.get_list(
                query=ClidsQueries.USER_CLIDS_BY_SERVICE.get_query(
                    login=self.structure.login, service_id=service_id
                )
            )

    @allure.step("Получение типов клидов")
    def get_clid_types(self, program_id: int) -> list[RealDictRow]:
        with DbClient(cursor_factory=RealDictCursor) as db:
            return db.select_all(
                query=ClidsQueries.USER_CLID_TYPES.get_query(
                    login=self.structure.login, service_id=program_id
                )
            )

    @allure.step("Получение названия типа клидов")
    def get_clid_type_id(self, program_id: int, type_id: str) -> list[RealDictRow]:
        return (
            next(
                clid_type["caption_ru"]
                for clid_type in self.get_clid_types(program_id)
                if clid_type["id"] == type_id
            )
            if type_id
            else None
        )

    @allure.step("Получение анкеты пользователя")
    def get_user_signup_form(self) -> UserSignupFormModel:
        with DbClient(cursor_factory=RealDictCursor) as db:
            result = db.select_all(
                query=UserSelectionQueries.USER_SIGNUP_FORM.get_query(
                    login=self.structure.login
                )
            )[0]
        return UserSignupFormModel(**result)

    def wait_until_clids_generated(self, service: Service):
        with allure.step(
            f"Ожидание генерации клидов пользователя {self.structure.login} для сервиса {service.name}"
        ):
            succeeded = wait_for_value_not_empty_in_db(
                query=CommonQueries.SUCCEEDED_SESSION.get_query(
                    login=self.structure.login, service=service
                ),
                timeout=500,
                step=5,
            )
            assert succeeded, f"Ошибка при генерации клидов, succeeded = {succeeded}"

    @staticmethod
    @allure.step("Получение пользователя с контрактом только в РСЯдБ")
    def get_user_with_only_pb_contract() -> str:
        with DbClient() as db:
            return db.get_first_value(
                query=UserSelectionQueries.USER_WITH_ONLY_PB_CONTRACTS.get_query()
            )

    @staticmethod
    def get_user_by_role_and_form_type(role: Role, form_type: FormType) -> str:
        with allure.step(f"Получение пользователя с ролью {role.value}"):
            query = UserSelectionQueries.USER_BY_ROLE_AND_FORM_TYPE.get_query(
                role=role.value,
                status_id=ACTIVE_USER_STATUS,
                form_type_id=form_type.value,
            )
            with DbClient() as db:
                return db.get_first_value(query=query)

    def get_user_pages_id_by_service(self, service: Service) -> list[int]:
        with allure.step(f"Получение page_id клидов для сервиса {service.name}"):
            query = ClidsQueries.USER_PAGES_ID_BY_SERVICE.get_query(
                login=self.structure.login, service_id=service.value
            )
            with DbClient() as db:
                return db.get_list(query=query)

    @allure.step("Получение валюты пользователя")
    def get_user_currency_id(self):
        with DbClient() as db:
            return db.get_first_value(
                query=UserSelectionQueries.USER_CURRENCY.get_query(
                    login=self.structure.login
                )
            )

    @staticmethod
    @allure.step("Получение информации о приложении пользователя")
    def get_application(
        login: str, place_info: EmptyPlaceStructure | PlacesStructure, service: Service
    ) -> dict:
        query = UserSelectionQueries.APPLICATION.get_query(
            login=login, service_id=service.value, place_id=place_info.id
        )
        with DbClient(cursor_factory=RealDictCursor) as db:
            return db.select_all(query=query)[0]

    @staticmethod
    def _prepare_additional_params(
        service: Service | None = None, place_status: PlaceStatusEnum | None = None
    ) -> str:
        params = []
        if service:
            params.append(f"apps.yandex_service_id = {service.value}")
        if place_status:
            params.append(f"apps.place_status_id = {place_status.id}")
        return " and " + " and ".join(params) if params else ""


class PartnerBloggersUser(User):
    @staticmethod
    @allure.step("Получение пользователя с площадкой без модерации в РСЯдБ")
    def get_pb_user_with_not_moderated_place(
        type_place: TypePlace, service: Service
    ) -> str:
        query = UserSelectionQueries.PB_USER_WITH_NOT_MODERATED_PLACE.get_query(
            type_place_id=type_place.id,
            service_id=service,
            role_id=Roles.PARTNER_BLOGGERS.value,
        )
        with DbClient() as db:
            return db.get_first_row(query=query)

    @allure.step("Получение названия площадок, добавленных в РСЯдБ")
    def get_user_pb_places_name(self) -> list[str]:
        with DbClient() as db:
            return db.get_list(
                query=PlacesQueries.USER_PB_PLACES_NAME.get_query(
                    login=self.structure.login
                )
            )

    @staticmethod
    @allure.step("Получение пользователя с одобренной площадкой в РСЯдБ")
    def get_pb_user_with_approved_place(
        type_place: TypePlace, service: Service
    ) -> tuple[str, int]:
        query = UserSelectionQueries.PB_USER_WITH_APPROVED_PLACE.get_query(
            type_place_id=type_place.id, service=service
        )
        with DbClient() as db:
            return db.get_first_row(query=query)

    @staticmethod
    @allure.step("Получение пользователя без отклоненных постов")
    def get_user_without_rejected_post(
        service: Service, type_place: TypePlace, post_status: PostStatus
    ) -> str:
        query = UserSelectionQueries.USER_WITHOUT_REJECTED_POST.get_query(
            service=service, type_place_id=type_place.id, post_status_id=post_status
        )
        with DbClient() as db:
            return db.get_first_value(query=query)

    @staticmethod
    def get_user_with_post(
        post_status: PostStatus,
        service: Service,
        scenario_type: ScenarioType,
        type_place: TypePlace,
    ) -> tuple[str, int]:
        with allure.step(
            f"Получение пользователя с постом в статусе {post_status.name}"
        ):
            query = UserSelectionQueries.USER_WITH_POST.get_query(
                post_status=post_status,
                service=service,
                scenario_type=scenario_type,
                type_place_id=type_place.id,
            )
            with DbClient() as db:
                return db.get_first_row(query=query)

    @staticmethod
    @allure.step("Получение пользователя без постов")
    def get_user_without_post(service: Service) -> str:
        with DbClient() as db:
            return db.get_first_value(
                query=UserSelectionQueries.USER_WITHOUT_POST.get_query(service=service)
            )

    @staticmethod
    @allure.step("Получение пользователя с отклоненным постом")
    def get_user_with_rejected_post(
        reject_reason: PostRejectReasons,
        scenario_type: ScenarioType,
        type_place: TypePlace,
        service: Service,
    ) -> tuple[str, int]:
        query = UserSelectionQueries.USER_WITH_REJECTED_POST.get_query(
            reject_reason=reject_reason.value.id,
            scenario_type=scenario_type,
            type_place_id=type_place.id,
            service=service,
        )
        with DbClient() as db:
            return db.get_first_row(query=query)

    @staticmethod
    def get_user_with_place_by_timeline_status(
        timeline_status: TimelineStatus, service: Service, *, is_trial: bool
    ) -> tuple[str, int]:
        with allure.step(
            f"Получение пользователя и площадки с онбордингом {timeline_status.name}"
        ):
            query = UserSelectionQueries.PB_USER_WITH_PLACE_BY_TIMELINE.get_query(
                timeline_state_id=timeline_status.value,
                service_id=service,
                is_trial=is_trial,
            )
            with DbClient() as db:
                return db.get_first_row(query=query)

    @staticmethod
    @allure.step("Получение пользователя с клидом в РСЯдБ")
    def get_pb_user_with_clid(service: Service, form_type: FormType, *, is_trial: bool) -> tuple[str, int]:
        query = UserSelectionQueries.PB_USER_WITH_CLID.get_query(
            service_id=service, is_trial=is_trial, form_type_id=form_type
        )
        with DbClient() as db:
            return db.get_first_row(query=query)
