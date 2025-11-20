import base64

from enum import Enum
from pathlib import Path
from typing import Any

import allure

from common.blob.models import (
    FileUpload,
    FileUploadResponse,
)
from common.common.api_client import ApiClient
from common.common.base_enums import FormType
from common.common.pg_actions import get_user_id
from config import conf
from faker import Faker

from distribution_interface.backend.appform.models import (
    Bank,
    BankResponse,
    Bic,
    BicResponse,
    SelfEmployed,
    SelfEmployedResponse,
    Signer,
    SignerResponse,
)
from distribution_interface.backend.appform.test_data import (
    AppFormState,
    FormTypesData,
)
from distribution_interface.backend.appform.utils import get_payment_details
from distribution_interface.backend.external.constants import TEST_IMAGE
from distribution_interface.backend.external.signup_external.models import (
    EsiaData,
    EsiaDataResponse,
    SignupState,
    SignupStateExternalResponse,
    SignupType,
    SignupTypeResponse,
    build_bank_body,
    build_signup_type_body,
)
from distribution_interface.backend.external.signup_external.utils import prepare_expected_state


class SignupExternalEndpoints(Enum):
    BIC = "/api/v2/signup_external/bic/{bic}/"
    STATE = "/api/v2/signup_external/{uid}/state/"
    TYPE = "/api/v2/signup_external/{uid}/type/"
    SELF_EMPLOYED = "/api/v2/signup_external/{uid}/self_employed/"
    BANK = "/api/v2/signup_external/{uid}/bank/"
    SIGNER = "/api/v2/signup_external/{uid}/signer/"
    UPLOAD_FILE = "/api/v2/signup_external/{uid}/upload_file/"
    SUBMIT = "/api/v2/signup_external/{uid}/submit/"
    PDF = "/api/v2/signup_external/{uid}/pdf/"
    FILL_ESIA_DATA = "/api/v2/signup_external/{uid}/try_fill_esia_data_by_user/"


class SignupExternal:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str,
        lang: str | None = None,
    ):
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.lang = lang or "ru"
        self.fake_login = fake_login
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение информации о банке по внешней ручке")
    def get_bic(self, bic: str, **kwargs: Any) -> Bic:
        response = self.api.get(
            path=SignupExternalEndpoints.BIC.value.format(bic=bic),
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        )
        return response if kwargs else BicResponse(**response.json()).data

    @allure.step("Получение текущего состояния анкеты по внешней ручке")
    def get_state(self, uid: int | None = None, **kwargs: Any) -> SignupState:
        response = self.api.get(
            path=SignupExternalEndpoints.STATE.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        )
        return (
            response if kwargs else SignupStateExternalResponse(**response.json()).data
        )

    @allure.step("Получение информации о первом шаге анкеты по внешней ручке")
    def get_type(self, uid: int | None = None, **kwargs: Any) -> SignupType:
        response = self.api.get(
            path=SignupExternalEndpoints.TYPE.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        )
        return response if kwargs else SignupTypeResponse(**response.json()).data

    @allure.step("Заполнение первого шага анкеты по внешней ручке")
    def set_type(
        self,
        form_type: FormTypesData | None = None,
        uid: int | None = None,
        body: SignupType | None = None,
        **kwargs: Any,
    ) -> SignupType:
        body = body or build_signup_type_body(form_type=form_type)
        response = self.api.post(
            path=SignupExternalEndpoints.TYPE.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=body.dict(),
            **kwargs,
        )
        return body if response.ok else response

    @allure.step("Получение информации о доступе к ЛК СМЗ")
    def get_self_employed(self, uid: int | None = None, **kwargs: Any) -> SelfEmployed:
        response = self.api.get(
            path=SignupExternalEndpoints.SELF_EMPLOYED.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        )
        return response if kwargs else SelfEmployedResponse(**response.json()).data

    @allure.step("Заполнение доступа к ЛК СМЗ")
    def set_self_employed(self, uid: int | None = None, **kwargs: Any):
        return self.api.post(
            path=SignupExternalEndpoints.SELF_EMPLOYED.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        ).json()

    @allure.step("Получение банковских реквизитов")
    def get_bank(self, uid: int | None = None, **kwargs: Any) -> Bank:
        response = self.api.get(
            path=SignupExternalEndpoints.BANK.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        )
        return response if kwargs else BankResponse(**response.json()).data

    @allure.step("Заполнение банковских реквизитов")
    def set_bank(
        self,
        form_type: FormTypesData | FormType | None = None,
        uid: int | None = None,
        body: Bank | None = None,
        **kwargs: Any,
    ) -> Bank:
        if not body:
            payment_details = get_payment_details(form_type=form_type)
            body = build_bank_body(
                payment_details=payment_details,
                bic_info=self.get_bic(bic=payment_details["bank_id"]),
            )
        response = self.api.post(
            path=SignupExternalEndpoints.BANK.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=body.dict(),
            **kwargs,
        )
        return body if response.ok else response

    @allure.step("Получение информации о подписанте")
    def get_signer(self, uid: int | None = None, **kwargs: Any) -> Signer:
        response = self.api.get(
            path=SignupExternalEndpoints.SIGNER.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        )
        return response if kwargs else SignerResponse(**response.json()).data

    @allure.step("Заполнение информации о подписанте")
    def set_signer(self, body: Signer, uid: int | None = None, **kwargs: Any) -> Signer:
        response = self.api.post(
            path=SignupExternalEndpoints.SIGNER.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=body.dict(),
            **kwargs,
        )
        return body if response.ok else response

    @staticmethod
    def get_content(path_to_file: Path) -> str:
        with Path(path_to_file).open("rb") as img:
            return base64.b64encode(img.read()).decode("utf-8")

    @allure.step("Загрузить файл в хранилище")
    def upload_file(
        self, body: FileUpload | None = None, uid: int | None = None, **kwargs: Any
    ) -> FileUpload:
        if not body:
            body = FileUpload(
                blob=self.get_content(path_to_file=Path(__file__).parent / TEST_IMAGE),
                filename=Faker().file_name(extension="png"),
                content_type="image/png",
            )
        response = self.api.post(
            path=SignupExternalEndpoints.UPLOAD_FILE.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            json=body.dict(),
            **kwargs,
        )
        return response if kwargs else FileUploadResponse(**response.json()).data

    @allure.step("Отправка заявки")
    def submit(self, uid: int | None = None, **kwargs: Any):
        return self.api.post(
            path=SignupExternalEndpoints.SUBMIT.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        ).json()

    @allure.step("Скачать оферту")
    def download_pdf(self, uid: int | None = None, **kwargs: Any):
        return self.api.get(
            path=SignupExternalEndpoints.PDF.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers={"Content-Type": "application/pdf"},
            additional_params=self.additional_params,
            **kwargs,
        )

    @allure.step("Получение профиля из esia и попытка его отразить в анкете")
    def try_fill_esia_data(self, uid: int | None = None, **kwargs: Any) -> EsiaData:
        response = self.api.put(
            path=SignupExternalEndpoints.FILL_ESIA_DATA.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        ).json()
        return response if kwargs else EsiaDataResponse(**response).data

    @allure.step("Проверка заполнения первого шага анкеты")
    def check_type_fill(self, form_type: FormTypesData):
        expected_type = self.set_type(form_type=form_type)
        actual_type = self.get_type()
        assert expected_type.country == actual_type.country, "Неверная страна"
        assert expected_type.form_type == form_type.value.get(
            "id"
        ), "Неверным тип сотрудничества"
        if form_type == FormTypesData.LEGAL_ENTITY_RU:
            assert (
                expected_type.legal_data == actual_type.legal_data
            ), "Неверная информация об организации"
        else:
            assert (
                expected_type.personal_data == actual_type.personal_data
            ), "Неверные персональные данные"

    @allure.step("Проверка информации о банке, полученной по внешней ручке")
    def check_bank_info(self, bic: str, expected_bic_info: Bic):
        actual_bic_info = self.get_bic(bic=bic)
        assert (
            actual_bic_info == expected_bic_info
        ), "Банковская информация не равна ожидаемой"

    @allure.step("Проверка состояния анкеты")
    def check_appform_state(self, expected_state: SignupState, state: AppFormState):
        app_form_state = SignupState(**expected_state.dict())
        prepare_expected_state(expected_state=app_form_state, state=state)
        assert (
            self.get_state() == app_form_state
        ), "Текущие состояния анкеты не совпадают"

    @allure.step("Проверка заполнения платежных реквизитов")
    def check_payment_details(self, form_type: FormType):
        expected_payment_details = self.set_bank(form_type=form_type)
        actual_payment_details = self.get_bank()
        assert (
            actual_payment_details == expected_payment_details
        ), "Платежные реквизиты не совпадают"

    @allure.step("Проверка заполнения информации о подписанте")
    def check_signer(self, body: Signer):
        expected_signer = self.set_signer(body=body)
        actual_signer = self.get_signer()
        assert (
            actual_signer == expected_signer
        ), "Информация о подписанте не равна ожидаемой"
