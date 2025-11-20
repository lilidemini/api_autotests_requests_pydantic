from typing import Self

import allure

from common.appform.models import (
    Bank,
    CountriesStructure,
    LegalEntity,
    Personal,
    SignupType,
)
from common.appform.test_data.form_types_data import FormTypesData
from common.common.base_enums import FormType
from common.frontend.elements.base_element import expect
from common.frontend.pages.root_page import RootPage
from common.services.test_data import (
    Service,
    ServiceTitle,
)
from common.users.db_actions import User
from common.users.test_data import get_fake_login_user
from playwright.sync_api import Page

from distribution_interface.frontend.locators.appform.common import AppformElements


class AppformPage(RootPage):
    def __init__(
        self,
        page: Page,
        endpoint: str | None = None,
        lang: str | None = None,
        fake_login: str | None = None,
        *,
        is_resident: bool = True,
    ) -> None:
        self.endpoint = endpoint or "/v2/appform/"
        self.page = page
        self.lang = lang or "ru"
        self.is_resident = is_resident
        self.fake_login = fake_login
        self.elements = AppformElements(self, self.lang, is_resident=is_resident)
        super().__init__(
            page=self.page,
            endpoint=self.endpoint,
            lang=self.lang,
        )

    @allure.step("Заполнение первого шага анкеты")
    def fill_first_step(
        self, form_type: FormTypesData, country: CountriesStructure | None = None
    ) -> Self:
        self.elements.first_step.fill_form(
            form_type_label=form_type.value["label"], country=country
        )
        self.elements.first_step.submit()
        expect(self.elements.first_step.elements.country_selector).not_to_be_visible(
            timeout=30_000
        )
        return self

    @allure.step("Заполнение шага с персональными данными")
    def fill_personal_step(self, data: Personal) -> Self:
        self.elements.personal_step.fill_form(data)
        return self

    @allure.step("Заполнение шага с данными СНИЛС")
    def fill_snils_step(self, data) -> Self:
        self.page.reload()
        return self

    @allure.step("Заполнение шага с банковскими реквизитами")
    def fill_payment_details_step(self, data: Bank, form_type: FormType) -> Self:
        self.elements.payment_details.fill_form(data, form_type)
        return self

    @allure.step("Заполнение шага с реквизитами организации")
    def fill_legal_entity_step(self, data: LegalEntity, action) -> Self:
        self.elements.legal_entity.fill_form(data, is_resident=self.is_resident)
        self.page.reload()
        return self

    @allure.step("Заполнение шага с подписантом")
    def fill_signer_step(self) -> Self:
        self.elements.signer.fill_form()
        return self

    @allure.step("Заполнение шага - Стать самозанятым")
    def fill_self_employed_step(self) -> Self:
        self.elements.self_employed.fill_form()
        return self

    @allure.step("Отправка заявления")
    def fill_submit_step(self, services: list[Service]) -> Self:
        self.elements.submit.fill_form(services)
        return self

    @allure.step("Нажатие кнопки Назад")
    def step_back(self) -> Self:
        self.elements.back_button.click()
        return self

    @allure.step("Проверка элементов первого шага анкеты")
    def check_first_step(
        self, signup_type_info: SignupType, country: CountriesStructure
    ) -> Self:
        self.elements.first_step.check_elements(signup_type_info.possible_form_types)
        self.elements.first_step.check_unsupported_services(
            signup_type_info, country, is_resident=self.is_resident
        )
        return self

    @allure.step("Проверка сообщения о выборе неподходящего типа сотрудничества")
    def check_unsupported_services(self, unsupported_services: list[Service]):
        unsupported_services = [
            ServiceTitle.get_service_title(service=service, lang=self.lang).title
            for service in unsupported_services
        ]
        wrong_form_type_module = (
            self.elements.first_step.elements.wrong_form_type_module
        )
        text = wrong_form_type_module.test_data.unsupported_services.format(
            services=", ".join(unsupported_services)
        )
        expect(wrong_form_type_module.elements.unsupported_subtitle).to_have_text(text)

    @allure.step("Проверка элементов шага с персональными данными")
    def check_personal_step(self, data: Personal) -> Self:
        self.elements.personal_step.check_elements()
        self.elements.personal_step.check_validation(data)
        return self

    @allure.step("Проверка персональными данными, полученных из ОРД")
    def check_pre_filled_data(self):
        self.elements.personal_step.check_pre_filled()

    @allure.step("Проверка элементов шага с заполнением СНИЛСА")
    def check_snils_step(self) -> Self:
        self.elements.snils_step.check_elements()
        self.elements.snils_step.check_validation()
        return self

    @allure.step("Проверка элементов шага с заполнением банковских реквизитов")
    def check_payment_details_step(self, form_type: FormType) -> Self:
        self.elements.payment_details.check_elements(form_type)
        self.elements.payment_details.check_validation(form_type)
        return self

    @allure.step("Проверка элементов шага с отправкой анкеты")
    def check_submit_step(self) -> Self:
        services = User(
            structure=get_fake_login_user(self.fake_login)
        ).get_user_connected_programs()
        self.elements.submit.check_elements(services)
        self.elements.submit.check_validation(services)
        self.elements.submit.check_downloaded_files(is_resident=self.is_resident)
        return self

    @allure.step("Проверка элементов шага с реквизитами организации")
    def check_legal_entity(self) -> Self:
        self.elements.legal_entity.check_elements(is_resident=self.is_resident)
        self.elements.legal_entity.check_validation(is_resident=self.is_resident)
        return self

    @allure.step("Проверка элементов шага с подписантом")
    def check_signer(self) -> Self:
        self.elements.signer.check_elements()
        self.elements.signer.check_validation()
        return self

    @allure.step("Проверка элементов шага - Стать самозанятым")
    def check_self_employed(self) -> Self:
        self.elements.self_employed.check_elements()
        return self
