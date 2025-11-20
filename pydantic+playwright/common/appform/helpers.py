import random

from copy import deepcopy
from datetime import datetime
from enum import Enum
from http import HTTPStatus
from pathlib import Path
from typing import Any

import allure

from common.appform.constants import Errors
from common.appform.models import (
    AppFormBlock,
    AppFormPage,
    AppFormPageRequest,
    Bank,
    BankResponse,
    Bic,
    BicResponse,
    LegalEntity,
    LegalEntityResponse,
    PaymentResponse,
    Pdf,
    PdfDownload,
    PdfDownloadResponse,
    PdfResponse,
    Personal,
    PersonalResponse,
    QueryAppForm,
    Scan,
    SelfEmployed,
    SelfEmployedResponse,
    ServiceModel,
    ServiceStructure,
    Signer,
    SignerResponse,
    SignupState,
    SignupStateResponse,
    SignupType,
    SignupTypeResponse,
    Snils,
    SnilsResponse,
    UnsupportedService,
    UnsupportedType,
)
from common.appform.test_data.blocks import get_blocks
from common.appform.test_data.form_types_data import (
    FormTypesData,
    get_all_conditions,
)
from common.appform.test_data.states import States
from common.appform.test_data.test_data import (
    ADDRESS,
    BOUND_STATUS,
    CHAPTER_ID,
    COMPANY_NAME,
    DEFAULT_INN,
    DEFAULT_PERSONAL_DATA,
    DEFAULT_PERSONAL_DATA_NON_RES,
    EN_SEPARATOR,
    INDIVIDUAL_INN,
    LEGAL_NON_RES_BANK,
    POSTCODE,
    REGISTRATION_NR,
    RU_SEPARATOR,
    SELF_EMPLOYED_ID,
    SNILS,
)
from common.appform.utils import (
    get_countries_from_db,
    get_payment_details,
    make_personal_filled_by_esia,
    select_country,
)
from common.blob.helpers import Blob
from common.blob.models import FileUpload
from common.common.api_client import ApiClient
from common.common.base_enums import FormType
from common.common.utills import sort_values
from common.services.test_data import (
    Service,
    ServiceCondition,
    ServiceTitle,
)
from common.users.db_actions import User
from common.users.test_data import get_fake_login_user
from config import conf
from faker import Faker
from requests import Response

TEST_IMAGE = "test_data/test_image.png"


class AppFormEndpoints(Enum):
    SUBMIT_PROGRAMS = "/v2/appform/block/"
    SIGNUP_STATE = "/signup/state/"
    SIGNUP_TYPE = "/signup/type/"
    SIGNUP_LEGAL_ENTITY = "/signup/legal_entity{non_res}/"
    SIGNUP_SIGNER = "/signup/signer{non_res}/"
    BANK = "/signup/bank{non_res}/"
    BIC = "/signup/bic/{bic}/"
    PDF = "/signup/pdf/"
    PDF_DOWNLOAD = "/signup/pdf/download/"
    PERSONAL = "/signup/personal{non_res}/"
    SNILS = "/signup/snils/"
    SELF_EMPLOYED = "/signup/self_employed/"

    def get_formatted_url(self, is_resident):
        return self.value.format(non_res="" if is_resident else "_nonresident")


class AppForm:
    def __init__(self, api_client: ApiClient, lang: str | None = None) -> None:
        self.api = api_client
        self.api.base_url = conf.base_url
        self.lang = lang or "ru"

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    def submit_programs(self, programs: list[Service, ...]) -> Response:
        programs = [
            ServiceStructure(
                individual_disclaimer=False,
                is_selected=True,
                name=program.name.lower(),
                title=ServiceTitle.get_service_title(
                    service=program, lang=self.lang
                ).title,
            )
            for program in programs
        ]
        return self.api.post(
            path=AppFormEndpoints.SUBMIT_PROGRAMS.value,
            headers=self.get_headers,
            json=AppFormPageRequest(
                page=AppFormPage.PDF.value,
                query=QueryAppForm(
                    legal_url=conf.production.legal_url, services=programs
                ),
            ).dict(),
        )


class AppFormBackend:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str,
        lang: str | None = None,
        *,
        is_resident: bool = True,
    ):
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.lang = lang or "ru"
        self.fake_login = fake_login
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )
        self.is_resident = is_resident
        self.blob = Blob(api_client=self.api, fake_login=self.fake_login)
        self.faker = Faker(["ru_RU"] if self.is_resident else None)

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение текущего состояния анкеты")
    def get_signup_state(self) -> SignupState:
        return SignupStateResponse(
            **self.api.get(
                path=AppFormEndpoints.SIGNUP_STATE.value,
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Получение информации c первого шага signup form")
    def get_signup_type(self) -> SignupType:
        return SignupTypeResponse(
            **self.api.get(
                path=AppFormEndpoints.SIGNUP_TYPE.value,
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Заполнение страны и типа сотрудничества")
    def set_signup_type(
        self, form_type: FormTypesData, country: int | None = None, **kwargs: Any
    ):
        return self.api.post(
            path=AppFormEndpoints.SIGNUP_TYPE.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=SignupType(
                country=country,
                form_type=form_type.value["id"],
            ).dict(),
            **kwargs,
        )

    @allure.step("Заполнение первого шага анкеты")
    def fill_signup_type(self, form_type: FormTypesData) -> int:
        country = select_country(lang=self.lang, is_resident=self.is_resident).id
        self.set_signup_type(form_type, country)
        return country

    @allure.step("Получение персональных данных")
    def get_personal(self) -> Personal:
        return PersonalResponse(
            **self.api.get(
                path=AppFormEndpoints.PERSONAL.get_formatted_url(self.is_resident),
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Заполнение персональных данных")
    def fill_personal(self, **kwargs) -> FileUpload:
        data, blob_info = self.prepare_personal(**kwargs)
        self.api.post(
            path=AppFormEndpoints.PERSONAL.get_formatted_url(self.is_resident),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=data.dict(),
        )
        return blob_info

    @allure.step("Подготовка персональных данных")
    def prepare_personal(self, **kwargs) -> tuple:
        if self.is_resident:
            return Personal(**DEFAULT_PERSONAL_DATA.dict() | kwargs), None
        blob_info = self.blob.upload_file(
            path_to_file=Path(__file__).parent / TEST_IMAGE
        )
        data = deepcopy(DEFAULT_PERSONAL_DATA_NON_RES)
        data.pass_main_scan_key = blob_info.key
        return data, blob_info

    @allure.step("Получение данных снилса")
    def get_snils(self) -> Snils:
        return SnilsResponse(
            **self.api.get(
                path=AppFormEndpoints.SNILS.value,
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Заполнение снилса")
    def fill_snils(self) -> FileUpload:
        blob_info = self.blob.upload_file(
            path_to_file=Path(__file__).parent / TEST_IMAGE
        )
        self.api.post(
            path=AppFormEndpoints.SNILS.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=Snils(
                snils=SNILS,
                snils_scan_key=blob_info.key,
            ).dict(),
        )
        return blob_info

    @allure.step("Получение данных организации")
    def get_legal_entity(self) -> LegalEntity:
        return LegalEntityResponse(
            **self.api.get(
                path=AppFormEndpoints.SIGNUP_LEGAL_ENTITY.get_formatted_url(
                    self.is_resident
                ),
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Заполнение данных организации")
    def fill_legal_entity(self):
        self.api.post(
            path=AppFormEndpoints.SIGNUP_LEGAL_ENTITY.get_formatted_url(
                self.is_resident
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=self.prepare_legal_entity().dict(),
        )

    @allure.step("Подготовка данных об организации")
    def prepare_legal_entity(self) -> LegalEntity:
        if self.is_resident:
            values = self.get_legal_entity()
            possible_legal_forms = [
                value
                for value in values.possible_legal_forms
                if value.id != SELF_EMPLOYED_ID
            ]
            legal_entity = LegalEntity(
                legal_form=random.choice(possible_legal_forms).id,
                vat_rate=random.choice(values.possible_vat_rates).id,
                ogrn_or_inn=DEFAULT_INN,
            )
        else:
            blob_info = self.blob.upload_file(
                path_to_file=Path(__file__).parent / TEST_IMAGE
            )
            legal_entity = LegalEntity(
                company_name=COMPANY_NAME,
                registration_nr=REGISTRATION_NR,
                legal_address=self.faker.address(),
                legal_address_postcode=str(self.faker.random_number(6)),
                registration_scan_key=blob_info.key,
                vat_nr=str(self.faker.random_number(8)),
            )
        return legal_entity

    @allure.step("Получение данных о подписанте")
    def get_signer(self) -> Signer:
        return SignerResponse(
            **self.api.get(
                path=AppFormEndpoints.SIGNUP_SIGNER.get_formatted_url(self.is_resident),
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Заполнение данных подписанта")
    def fill_signer(self, *, auto_check: bool = False) -> Signer:
        signer = self.prepare_signer(auto_check=auto_check)
        self.api.post(
            path=AppFormEndpoints.SIGNUP_SIGNER.get_formatted_url(self.is_resident),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=signer.dict(),
        )
        return signer

    @allure.step("Подготовка данных подписанта")
    def prepare_signer(self, *, auto_check: bool = False) -> Signer:
        document_type = (
            CHAPTER_ID
            if auto_check
            else random.choice(self.get_signer().possible_document_types).id
        )
        signer = Signer(
            position=self.faker.text(max_nb_chars=10),
            full_name=self.faker.name(),
            document_type=document_type,
        )
        if signer.document_type in (7, 14):
            blob_info = self.blob.upload_file(
                path_to_file=Path(__file__).parent / TEST_IMAGE
            )
            signer.document_scan_key = blob_info.key
        return signer

    @allure.step("Получение банковских реквизитов")
    def get_bank(self) -> Bank:
        return BankResponse(
            **self.api.get(
                path=AppFormEndpoints.BANK.get_formatted_url(self.is_resident),
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Получение БИК банка")
    def get_bic(self, bic) -> Bic:
        return BicResponse(
            **self.api.get(
                path=AppFormEndpoints.BIC.value.format(bic=bic),
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Заполнение банковских реквизитов")
    def fill_bank(
        self,
        form_type: FormType | FormTypesData,
        bank_data: Bank | None = None,
        **kwargs: Any,
    ) -> tuple[Bank | None, PaymentResponse]:
        bank_data = bank_data or self.prepare_bank_info(form_type=form_type)
        response = self.api.post(
            path=AppFormEndpoints.BANK.get_formatted_url(self.is_resident),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=bank_data.dict(),
            **kwargs,
        )
        return bank_data, PaymentResponse(**response.json())

    @allure.step("Подготовка банковских реквизитов")
    def prepare_bank_info(
        self, form_type: FormType | FormTypesData | None = None
    ) -> Bank:
        if self.is_resident:
            payment_details = get_payment_details(form_type=form_type)
            bic_info = self.get_bic(bic=payment_details["bank_id"])
            return Bank(
                bic=payment_details["bank_id"],
                account_nr=payment_details["account_nr"],
                actual_address=ADDRESS,
                actual_address_postcode=POSTCODE,
                actual_address_same=True,
                bank_name=bic_info.name,
                bank_type=1,
                correspondent_account_nr=bic_info.correspondent_account,
            )
        return LEGAL_NON_RES_BANK

    @allure.step("Получение данных по самозанятости")
    def get_self_employed(self) -> SelfEmployed:
        return SelfEmployedResponse(
            **self.api.get(
                path=AppFormEndpoints.SELF_EMPLOYED.value,
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Заполнение данных о самозанятости")
    def fill_self_employed(self, **kwargs):
        return self.api.post(
            path=AppFormEndpoints.SELF_EMPLOYED.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        ).json()

    @allure.step("Получение заявки")
    def get_pdf(self) -> Pdf:
        return PdfResponse(
            **self.api.get(
                path=AppFormEndpoints.PDF.value,
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Отправка заявки")
    def fill_pdf(self, services: list[Service], form_type: FormTypesData):
        blocks = get_blocks(
            lang=self.lang, is_resident=self.is_resident, form_type=form_type
        )
        pdf_block = self.prepare_expected_pdf_block(
            blocks, form_type=form_type, services=services
        )
        self.api.post(
            path=AppFormEndpoints.PDF.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=pdf_block.dict(),
        )

    @allure.step("Скачать заявку на договор")
    def download_pdf(self) -> PdfDownload:
        return PdfDownloadResponse(
            **self.api.get(
                path=AppFormEndpoints.PDF_DOWNLOAD.value,
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Проверка скачивания заявки на договор")
    def check_download_pdf(self):
        downloaded_pdf = self.download_pdf()
        assert downloaded_pdf.data, "Проверка данных"
        assert (
            f"offers_{datetime.now().strftime('%Y_%m_%d')}" in downloaded_pdf.filename
        ), "Проверка названия файла"

    @allure.step("Заполнение анкеты")
    def fill_appform(self, form_type: FormTypesData, *, auto_check: bool = False):
        self.fill_signup_type(form_type)
        if form_type == FormTypesData.LEGAL_ENTITY_RU:
            self.fill_legal_entity()
            self.fill_signer(auto_check=auto_check)
        elif form_type == FormTypesData.SELF_EMPLOYED_RU:
            self.fill_personal()
            self.fill_self_employed()
            self.fill_snils()
            if auto_check:
                make_personal_filled_by_esia(self.fake_login)
        else:
            self.fill_personal()
            if self.is_resident:
                self.fill_snils()
        self.fill_bank(form_type=form_type)

    @allure.step("Проверка заполнения анкеты юридического лица")
    def check_fill_legal_entity_appform(self, service: Service):
        country = self.fill_signup_type(form_type=FormTypesData.LEGAL_ENTITY_RU)
        self.check_signup_type(
            expected_country=country, expected_form_type=FormTypesData.LEGAL_ENTITY_RU
        )
        self.fill_legal_entity()
        signer = self.fill_signer()
        self.check_signer(expected_signer=signer)
        bank_data, _ = self.fill_bank(form_type=FormType.LEGAL_ENTITY)
        self.check_bank_info(expected_bank_data=bank_data)
        self.check_pdf_block(
            form_type=FormTypesData.LEGAL_ENTITY_RU, services=[service]
        )

    @allure.step("Проверка заполнения анкеты")
    def check_fill_appform(self, form_type: FormTypesData, service: Service):
        country = self.fill_signup_type(form_type=form_type)
        self.check_signup_type(expected_country=country, expected_form_type=form_type)
        blob_info = self.fill_personal()
        self.check_personal_data(blob_info=blob_info)
        if form_type == FormTypesData.SELF_EMPLOYED_RU:
            self.fill_self_employed()
            self.check_self_employed()
        if self.is_resident:
            blob_info = self.fill_snils()
            self.check_snils_info(blob_info=blob_info)
        bank_data, _ = self.fill_bank(form_type=form_type)
        self.check_bank_info(expected_bank_data=bank_data)
        self.check_pdf_block(form_type=form_type, services=[service])

    @allure.step("Проверка данных в signup data")
    def check_signup_data(self, service: Service):
        services = User(
            structure=get_fake_login_user(self.fake_login)
        ).get_user_connected_programs()
        result = self.get_signup_type()
        with allure.step("Сравнение полученных стран"):
            self._data_comparison(
                expected_values=get_countries_from_db(lang=self.lang),
                actual_values=result.possible_countries,
            )
        with allure.step("Сравнение полученных типов сотрудничества"):
            self._data_comparison(
                expected_values=self._get_form_types(
                    main_service=service, services=services
                ),
                actual_values=result.possible_form_types,
            )
        with allure.step(
            "Сравнение полученных возможностей работы с сервисом в зависимости от типа сотрудничества"
        ):
            expected_values = self.get_expected_unsupported_services(services=services)
            actual_values = result.unsupported_services
            sort_values(
                values=actual_values,
                attributes=["supported_services", "unsupported_services"],
            )
            sort_values(
                values=expected_values,
                attributes=["supported_services", "unsupported_services"],
            )
            self._data_comparison(
                expected_values=expected_values,
                actual_values=actual_values,
            )

    @allure.step("Проверка заполнения первого шага анкеты")
    def check_signup_type(
        self, expected_country: int, expected_form_type: FormTypesData
    ):
        signup_type = self.get_signup_type()
        assert signup_type.country == expected_country, "Проверка страны"
        assert (
            signup_type.form_type == expected_form_type.value["id"]
        ), "Проверка типа сотрудничества"

    @allure.step("Проверка заполнения данных подписанта")
    def check_signer(self, expected_signer: Signer):
        actual_signer = self.get_signer()
        actual_signer.possible_document_types = None
        actual_signer.document_scan = None
        assert actual_signer == expected_signer, "Проверка данных подписанта"

    @allure.step("Проверка банковских реквизитов")
    def check_bank_info(self, expected_bank_data: Bank):
        actual_bank_data = self.get_bank()
        actual_bank_data.possible_bank_types = None
        actual_bank_data.possible_account_types = None
        actual_bank_data.possible_currencies = None
        assert (
            actual_bank_data == expected_bank_data
        ), "Банковские реквизиты не совпадают"

    @allure.step("Проверка заполнения данных о самозанятости")
    def check_self_employed(self):
        self_employed = self.get_self_employed()
        assert self_employed.inn == INDIVIDUAL_INN, "Проверка ИНН"
        assert self_employed.fns_status == BOUND_STATUS, "Проверка статуса ФНС"

    @allure.step("Проверка информации о снилсе")
    def check_snils_info(self, blob_info: FileUpload):
        expected_snils_data = Snils(
            snils=SNILS,
            snils_scan=Scan(
                key=blob_info.key,
                filename=blob_info.filename,
                content_type=blob_info.content_type,
            ),
            snils_scan_key=blob_info.key,
        )
        assert self.get_snils() == expected_snils_data, "Проверка данных снилса"

    @allure.step("Проверка персональных данных")
    def check_personal_data(self, blob_info: FileUpload = None):
        if self.is_resident:
            expected_data = deepcopy(DEFAULT_PERSONAL_DATA)
            expected_data.inn = INDIVIDUAL_INN
        else:
            expected_data = deepcopy(DEFAULT_PERSONAL_DATA_NON_RES)
            expected_data.pass_main_scan_key = blob_info.key
            expected_data.pass_main_scan = Scan(
                key=blob_info.key,
                filename=blob_info.filename,
                content_type=blob_info.content_type,
            )
        assert self.get_personal() == expected_data, "Проверка персональных данных"

    @allure.step("Проверка базовых блоков анкеты")
    def check_base_blocks(self, form_type: FormTypesData):
        blocks = get_blocks(
            lang=self.lang, is_resident=self.is_resident, form_type=form_type
        )
        assert (
            self.get_signup_state() == States.START.value
        ), "Проверка начального состояния анкеты"
        self.fill_signup_type(form_type=form_type)
        assert (
            self.get_signup_state() == blocks.signup_state
        ), "Проверка текущего состояния анкеты"
        assert self.get_bank() == blocks.bank, "Проверка банковских реквизитов"
        return blocks

    @allure.step("Проверка блока отправления заявки")
    def check_pdf_block(self, form_type: FormTypesData, services: list[Service]):
        blocks = get_blocks(
            lang=self.lang, is_resident=self.is_resident, form_type=form_type
        )

        expected_pdf = self.prepare_expected_pdf_block(
            blocks=blocks, form_type=form_type, services=services
        )
        expected_pdf.services.sort(key=lambda x: x.name)
        actual_pdf = self.get_pdf()
        actual_pdf.services.sort(key=lambda x: x.name)
        assert (
            actual_pdf == expected_pdf
        ), f"Проверка формы отправления заявки: {actual_pdf} != {expected_pdf}"

    @allure.step("Проверка блоков анкеты")
    def check_appform_blocks(self, form_type: FormTypesData, service: Service):
        blocks = self.check_base_blocks(form_type=form_type)
        if form_type == FormTypesData.LEGAL_ENTITY_RU:
            assert (
                self.get_legal_entity() == blocks.legal_entity
            ), "Проверка данных организации"
            assert self.get_signer() == blocks.signer, "Проверка данных о подписанте"
        elif form_type == FormTypesData.SELF_EMPLOYED_RU:
            self.fill_personal()
            expected_self_employed = self.prepare_self_employed_block(
                blocks.self_employed, service
            )
            assert (
                self.get_self_employed() == expected_self_employed
            ), f"Проверка данных о самозанятости {expected_self_employed}"

    @allure.step("Подготовка ожидаемого блока самозанятости")
    def prepare_self_employed_block(
        self, self_employed_block: SelfEmployed, service: Service
    ):
        self_employed_block.service_name = ServiceTitle.get_service_title(
            service=service, lang=self.lang
        ).prepositional
        if service in (Service.TRAVEL, Service.TAXI, Service.EDA):
            self_employed_block.service_name = ""
        return self_employed_block

    @allure.step("Подготовка неподдерживаемого сервиса")
    def prepare_unsupported_services(self, form_type: FormTypesData, service: Service):
        return UnsupportedService(
            form_type=form_type.value["id"],
            is_individual=form_type.value["id"]
            in (
                FormTypesData.INDIVIDUAL_RU.value["id"],
                FormTypesData.SELF_EMPLOYED_RU.value["id"],
            ),
            is_resident=self.is_resident,
            supported_services=[],
            unsupported_services=[
                ServiceTitle.get_service_title(service=service, lang=self.lang).title
            ],
        )

    @allure.step("Подготовка ожидаемого блока отправки заявки")
    def prepare_expected_pdf_block(
        self, blocks: AppFormBlock, form_type: FormTypesData, services: list[Service]
    ):
        expected_pdf = deepcopy(blocks.pdf)
        for service in services:
            unsupported_services = self.prepare_unsupported_services(form_type, service)
            if unsupported_services not in self.get_signup_type().unsupported_services:
                individual_disclaimer = (
                    form_type == FormTypesData.SELF_EMPLOYED_RU
                    and service == Service.TRAVEL
                )
                expected_pdf.services.append(
                    ServiceModel(
                        name=service.name.lower(),
                        title=ServiceTitle.get_service_title(
                            service=service, lang=self.lang
                        ).title,
                        is_selected=True,
                        individual_disclaimer=individual_disclaimer,
                    )
                )
        return expected_pdf

    @allure.step("Получение ожидаемых типов сотрудничества")
    def _get_form_types(self, main_service: Service, services: list[Service]):
        services_names = [
            ServiceTitle.get_service_title(service, self.lang).instrumental
            for service in services
            if FormType.SELF_EMPLOYED
            in ServiceCondition.get_service_condition(service).form_types
        ]
        service_str = (RU_SEPARATOR if self.lang == "ru" else EN_SEPARATOR).join(
            services_names
        )
        form_types = ServiceCondition.get_service_condition(
            service=main_service
        ).form_types
        return FormTypesData.get_data(
            lang=self.lang, services_str=service_str, form_types=form_types
        )

    @allure.step(
        "Получение ожидаемой структуры работы сервиса с определенным типами сотрудничества"
    )
    def get_expected_unsupported_services(self, services: list[Service]):
        unsupported_services = []
        structures = []
        for service in services:
            service_condition = ServiceCondition.get_service_condition(service=service)
            service_name = ServiceTitle.get_service_title(
                service=service, lang=self.lang
            ).title
            for form_type, is_resident in get_all_conditions(service=service):
                conditions = self._get_conditions(
                    service_condition, form_type, service, is_resident
                )
                structure = UnsupportedType(
                    form_type=form_type.name.lower(),
                    is_resident=is_resident,
                    is_individual=form_type != FormType.LEGAL_ENTITY,
                )
                self._add_structure(
                    unsupported_services=unsupported_services,
                    conditions=conditions,
                    service_name=service_name,
                    structure=structure,
                    structures=structures,
                )
            if Service.without_resident_individuals(service=service):
                self._add_without_resident_individuals_structure(
                    structures, unsupported_services, service_name
                )
        return unsupported_services

    @staticmethod
    def _add_structure(
        unsupported_services: list[UnsupportedService],
        service_name: str,
        structure: UnsupportedType,
        structures: list[UnsupportedType],
        *,
        conditions: bool,
    ):
        if structure in structures:
            unsupported_structure = unsupported_services[structures.index(structure)]
            services_names = unsupported_structure.supported_services
            if conditions and service_name not in services_names:
                services_names.append(service_name)
            services_names = unsupported_structure.unsupported_services
            if not conditions and service_name not in services_names:
                services_names.append(service_name)
        else:
            unsupported_services.append(
                UnsupportedService(
                    unsupported_services=[service_name] if not conditions else [],
                    supported_services=[service_name] if conditions else [],
                    **structure.dict(),
                )
            )
            structures.append(structure)

    @staticmethod
    def _add_without_resident_individuals_structure(
        structures: list[UnsupportedType],
        unsupported_services: list[UnsupportedService],
        service_name: str,
    ):
        structure = UnsupportedType(
            form_type=FormType.INDIVIDUAL.name.lower(),
            is_resident=True,
            is_individual=True,
        )
        if structure in structures:
            unsupported_services[
                structures.index(structure)
            ].unsupported_services.append(service_name)
        else:
            unsupported_services.append(
                UnsupportedService(
                    unsupported_services=[service_name],
                    supported_services=[],
                    **structure.dict(),
                )
            )
            structures.append(structure)

    @staticmethod
    def _get_conditions(service_condition, form_type, service, is_resident):
        return (
            form_type in service_condition.form_types
            or (
                service in (Service.TRAVEL, Service.REALTY)
                and form_type == FormType.SELF_EMPLOYED
            )
            or (
                service in (Service.GAMES,)
                and form_type == FormType.INDIVIDUAL
                and not is_resident
            )
        ) and (
            (is_resident and service_condition.work_with_resident)
            or (not is_resident and service_condition.work_with_non_resident)
        )

    @staticmethod
    def _data_comparison(expected_values, actual_values) -> None:
        assert len(expected_values) == len(actual_values), (
            f"Ожидалось {len(expected_values)} значений, получено "
            f"{len(actual_values)}"
        )
        assert all(
            value in expected_values for value in actual_values
        ), f"Ожидаемые значения не равны полученным {expected_values} != {actual_values}"

    @staticmethod
    def change_account_number(number: str, *, make_valid: bool) -> str:
        """
        Проверка корректности расчетного счета осуществляется при помощи вычисления контрольной суммы.
        Для этого используется специальный массив весовых коэффициентов: 7, 1, 3, 7, 1, 3, 7, ...
        При вычислении каждая цифра счета умножается на весовой коэффициент, стоящий на соответствующей позиции.
        Исходя из этого мы видим, что если поменять местами цифры, находящиеся на расстоянии трех друг от друга,
        контрольная сумма не изменится, и номер будет считаться валидным.
        """
        number = list(number)
        if make_valid:
            number[16], number[19] = number[19], number[16]
        else:
            number[18], number[19] = "0", "0"
        return "".join(number)

    @allure.step("Проверка ошибки при заполнении банковских реквизитов")
    def check_fill_bank_error(
        self,
        form_type: FormType,
        bank_data: Bank | None,
        status_code: HTTPStatus,
        field: str,
        error: Errors,
    ):
        _, response = self.fill_bank(
            form_type=form_type, bank_data=bank_data, status_code=status_code
        )
        assert response.data[0].field == field, "Неверно указано поле с ошибкой"
        assert (
            response.data[0].description == error.value
        ), "Неверное сообщение об ошибке"
