from enum import Enum
from typing import Any

import allure

from common.assessor.test_data import service_to_user_mapper
from common.common.api_client import ApiClient
from common.common.db_client import DbClient
from common.common.pg_actions import get_bank_info_from_db
from common.common.waiters import wait_for
from common.contract.models import (
    ContractForm,
    ContractFormResponse,
    ContractInfoModel,
    ContractModel,
    ContractsResponse,
    ContractStatus,
    InvitedContractInfoModel,
    TestContractModel,
    TestSelfEmployedStatus,
)
from common.contract.test_data import (
    ContractsStatus,
    PaymentDetailsTestData,
    Residency,
    modify_contract_fields,
    service_to_contract_program,
)
from common.pg_queries.queries import ContractsQueries
from common.services.models import ServiceTitleModel
from common.services.test_data import (
    Service,
    ServiceTitle,
)
from common.users.db_actions import User
from common.users.test_data import get_fake_login_user
from config import conf
from psycopg2.extras import RealDictCursor


class ContractEndpoints(Enum):
    CONTRACT_SUBMIT = "/contract/form/{login}/submit/"
    CONTRACT_FORM = "/contract/form/{login}/"
    CONTRACTS = "/contract/contracts/"
    DOWNLOAD = "/contract/contract_files/{contract_id}/download"
    LIST_FILES = "/contract/contract_files/{contract_id}/list_files"


class Contract:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str | None = None,
        service: Service | None = None,
        lang: str | None = None,
    ) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.service = service
        self.lang = lang or "RU"
        self.fake_login = fake_login if fake_login else service_to_user_mapper(service)
        self.additional_params = dict(
            session_id=f"fakesession:{self.fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение формы для заполнения договора")
    def get_contract_form(self, login: str) -> ContractForm:
        return ContractFormResponse(
            **self.api.get(
                path=ContractEndpoints.CONTRACT_FORM.value.format(login=login),
                headers=self.get_headers,
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Получение всех контрактов пользователя")
    def get_contracts(self) -> list[ContractModel]:
        return ContractsResponse(
            **self.api.get(
                path=ContractEndpoints.CONTRACTS.value,
                headers=self.get_headers,
                additional_params=self.additional_params,
            ).json()
        ).data.contracts

    @allure.step("Получение контракта для сервиса")
    def get_contract(self, service: Service, status: ContractsStatus) -> ContractModel:
        contracts = [
            contract
            for contract in self.get_contracts()
            if contract.service_id == service.value
            and contract.status.slug == status.value
        ]
        assert contracts, "Контракт не найден"
        return next(iter(contracts))

    @allure.step("Ожидание формы для заполнения договора")
    def wait_for_contract_form(self, login: str) -> ContractForm:
        wait_for(
            lambda: [
                contract_field
                for contract_field in self.get_contract_form(login).blocks[0].fields
                if contract_field.label == service_to_contract_program(self.service)
            ]
        )
        return self.get_contract_form(login)

    @allure.step("Заполнение договора")
    def submit_contract(self, login: str):
        form_data = self.wait_for_contract_form(login=login)
        modify_contract_fields(form_data, self.service)
        self.api.post(
            path=ContractEndpoints.CONTRACT_SUBMIT.value.format(login=login),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=form_data.dict(),
        )

    @allure.step("Проверка договоров пользователя")
    def verify_user_contracts(self, service: Service, status: ContractsStatus):
        actual_contract = TestContractModel(**self.get_contract(service, status).dict())
        expected_contract = self.prepare_user_contracts_info(
            contract_id=actual_contract.contract_id_nr
        )
        for detail, value in actual_contract.payment_details.items():
            actual_contract.payment_details[detail] = value if value else None
        assert (
            actual_contract == expected_contract
        ), f"Контракт не равен ожидаемому: {actual_contract} != {expected_contract}"

    @allure.step("Проверка договоров приглашенного пользователя")
    def verify_invited_user_contracts(self, is_resident: Residency):
        actual_contracts = self.get_contracts().sort(key=lambda x: x.contract_id_nr)
        expected_contracts = self.prepare_invited_user_contracts_info(
            is_resident=is_resident.value,
        ).sort(key=lambda x: x.contract_id_nr)
        assert (
            actual_contracts == expected_contracts
        ), f"Контракты не равны ожидаемым: {actual_contracts} != {expected_contracts}"

    @allure.step("Получение информации о договорах из БД")
    def get_contracts_info_from_db(self, *, is_resident: bool):
        query = (
            ContractsQueries.CONTRACTS_INFO
            if is_resident
            else ContractsQueries.NON_RESIDENT_CONTRACT_INFO
        )
        with DbClient(cursor_factory=RealDictCursor) as db:
            return db.select_all(query=query.get_query(login=self.fake_login))

    @allure.step("Получение информации о договоре из БД")
    def get_contract_info_from_db(self, contract_id: int, *, is_resident: bool):
        info = [
            ContractInfoModel(**info)
            for info in self.get_contracts_info_from_db(is_resident=is_resident)
            if info["id"] == contract_id
        ]
        assert info, "Информация о контракте не найдена"
        return next(iter(info))

    @allure.step("Получение информации о валюте из БД")
    def get_currency_info_from_db(self, currency_id: int):
        with DbClient(cursor_factory=RealDictCursor) as db:
            return db.select_all(
                query=ContractsQueries.CURRENCY_INFO.get_query(currency_id=currency_id)
            )

    @staticmethod
    @allure.step("Вычисление статуса самозанятости")
    def get_self_employed_status(
        contract_info: ContractInfoModel,
        signup_form_info: dict,
        service_info: ServiceTitleModel,
        contract_status: ContractStatus,
    ) -> TestSelfEmployedStatus | None:
        service_info_from_db = Service.get_service_info(
            service_id=contract_info.yandex_service_id
        )
        self_employed_status = None
        if (
            contract_status.slug == ContractsStatus.ACTIVE.value
            and service_info_from_db.allow_self_employed
            and signup_form_info.is_individual
            and contract_info.is_resident
        ):
            self_employed_status = TestSelfEmployedStatus(
                group_offer_id=contract_info.go_id,
                service_name_instrumental=service_info.instrumental,
            )
        return self_employed_status

    @allure.step("Получение ожидаемых платежных реквизитов")
    def get_payment_details(self, contract_info: ContractInfoModel, i18n: dict) -> dict:
        payment_details = {}
        bank_info = None
        if contract_info.is_resident:
            if contract_info.bank_type_id == 1:
                data = i18n["bank_account"]
                bank_info = get_bank_info_from_db(bank_id=contract_info.bank_id)
            else:
                data = i18n["umoney_account"]
        else:
            data = i18n["BIC"]
            if contract_info.currency_id:
                currency_info = self.get_currency_info_from_db(
                    currency_id=contract_info.currency_id
                )[0]
                payment_details[i18n["currency_title"]] = currency_info[
                    i18n["currency"]
                ]
            key = getattr(contract_info, i18n["extra_bic_param"]).replace(
                "Account", "Bank account"
            )
            payment_details[key] = contract_info.account_nr
        for key, value in data.items():
            payment_details[key] = (
                getattr(bank_info, value)
                if bank_info and getattr(bank_info, value, None)
                else getattr(contract_info, value)
            )
        return payment_details

    @allure.step("Получение всей информации о договоре")
    def get_contract_info(self, contract_id):
        signup_form_info = User(
            structure=get_fake_login_user(self.fake_login)
        ).get_user_signup_form()
        contract_info = self.get_contract_info_from_db(
            contract_id=contract_id, is_resident=signup_form_info.is_resident
        )
        return signup_form_info, contract_info

    @allure.step("Получение всей информации о договоре")
    def get_invited_contracts_info(self) -> list[InvitedContractInfoModel]:
        with DbClient(cursor_factory=RealDictCursor) as db:
            contracts_info = db.select_all(
                query=ContractsQueries.INVITED_CONTRACT_INFO.get_query(
                    login=self.fake_login
                )
            )
        assert contracts_info, "Информация о контракте не найдена"
        return [InvitedContractInfoModel(**info) for info in contracts_info]

    @allure.step("Получение статуса разрешения отзыва контракта")
    def get_revoke_allowed_status(self) -> bool:
        with DbClient(cursor_factory=RealDictCursor) as db:
            revoke_allowed = db.select_all(
                query=ContractsQueries.USER_REVOKE_ALLOWED_STATUS.get_query(
                    login=self.fake_login
                )
            )
            form_offers = db.select_all(
                query=ContractsQueries.CONTRACT_FORM_OFFERS.get_query(
                    login=self.fake_login
                )
            )
        return bool(revoke_allowed and not form_offers)

    @allure.step("Проверка наличия контрактов для сервисов")
    def check_contracts_services(self, services: list[Service]):
        wait_for(lambda: len(self.get_contracts()) == len(services))
        for service in services:
            assert service.value in [
                contract.service_id for contract in self.get_contracts()
            ], "Проверка наличия сервиса в контрактах"

    @allure.step("Подготовка ожидаемых данных о контрактах пользователя")
    def prepare_user_contracts_info(self, contract_id: int) -> TestContractModel:
        signup_form_info, contract_info = self.get_contract_info(contract_id)
        service_id = contract_info.yandex_service_id
        contract_id = contract_info.contract_id
        start_dt = contract_info.contract_start_dt_actual
        end_dt = contract_info.contract_end_dt_actual
        service_info = ServiceTitle.get_service_title(
            service=Service.get_service_by_id(service_id=service_id), lang=self.lang
        )
        test_data = PaymentDetailsTestData(lang=self.lang).i18n
        status = (
            test_data["terminated_status"]
            if contract_info.contract_end_dt_actual
            else test_data["active_status"]
        )
        self_employed_status = self.get_self_employed_status(
            contract_info, signup_form_info, service_info, status
        )
        return TestContractModel(
            service_id=service_id,
            service=service_info.title,
            contract_id=contract_info.external_id,
            contract_id_nr=contract_info.id,
            contract_start_dt_actual=start_dt.strftime("%d.%m.%Y")
            if start_dt
            else None,
            contract_end_dt_actual=end_dt.strftime("%d.%m.%Y") if end_dt else None,
            status=status,
            payment_details=self.get_payment_details(contract_info, test_data),
            is_resident=contract_info.is_resident,
            download_files_url=ContractEndpoints.DOWNLOAD.value.format(
                contract_id=contract_id
            ),
            list_files_url=ContractEndpoints.LIST_FILES.value.format(
                contract_id=contract_id
            ),
            self_employed_status=self_employed_status,
            revoke_allowed=self.get_revoke_allowed_status(),
        )

    @allure.step("Подготовка ожидаемых данных о контрактах приглашенного пользователя")
    def prepare_invited_user_contracts_info(
        self, *, is_resident: bool
    ) -> list[TestContractModel]:
        contracts_info = self.get_invited_contracts_info()
        contracts = []
        for external_id in {info.external_id for info in contracts_info}:
            contract_info = [
                info for info in contracts_info if info.external_id == external_id
            ]
            assert contract_info, "Информация о договоре не найдена"
            contract_info = next(iter(contract_info))

            start_dt = contract_info.contract_start_dt_actual
            end_dt = contract_info.contract_end_dt_actual
            test_data = PaymentDetailsTestData(lang=self.lang).i18n
            contracts.append(
                TestContractModel(
                    service_id=contract_info.firm_id,
                    service=contract_info.__getattribute__(
                        test_data["extra_bic_param"]
                    ),
                    contract_id=contract_info.external_id,
                    contract_id_nr=contract_info.id,
                    contract_start_dt_actual=start_dt.strftime("%d.%m.%Y")
                    if start_dt
                    else None,
                    contract_end_dt_actual=end_dt.strftime("%d.%m.%Y")
                    if end_dt
                    else None,
                    status=test_data["active_status"],
                    is_resident=is_resident,
                    download_files_url=ContractEndpoints.DOWNLOAD.value.format(
                        contract_id=contract_info.id
                    ),
                    list_files_url=ContractEndpoints.LIST_FILES.value.format(
                        contract_id=contract_info.id
                    ),
                    revoke_allowed=False,
                )
            )
        return contracts
