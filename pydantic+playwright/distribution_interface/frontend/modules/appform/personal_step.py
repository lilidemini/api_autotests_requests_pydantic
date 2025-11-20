from datetime import datetime

import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.backend.appform.models import Personal
from distribution_interface.frontend.elements.simple.field_with_label import FieldWithLabel
from distribution_interface.frontend.locators.appform.personal_step import PersonalStepElements
from distribution_interface.frontend.test_data.appform_test_data import (
    WRONG_NUM,
    AppformTestData,
)


class AppformPersonalStep(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.test_data = AppformTestData(lang).personal_step_data
        self.elements = PersonalStepElements(self, lang)

    @allure.step("Заполнение необходимых полей")
    def fill_personal_data(self, data: Personal):
        self.elements.last_name.fill(data.last_name)
        self.elements.first_name.fill(data.first_name)
        self.elements.birth_date.fill(data.birth_date)
        self.elements.passport_series.fill(data.pass_number)
        self.elements.issued_by.fill(data.issued_by)
        self.elements.issue_date.fill(data.issue_date)
        self.elements.issuer_code.fill(data.issuer_code)
        self.elements.legal_address.fill(data.legal_address)

    @allure.step("Подтверждение заполненных данных")
    def submit(self):
        self.elements.button_by_text.format_selector(
            text=self.test_data.continue_
        ).click()

    @allure.step("Заполнение персональных данных")
    def fill_form(self, data: Personal):
        self.fill_personal_data(data)
        self.submit()
        self.elements.last_name.wait_for(state="hidden")

    @allure.step("Проверка элементов шага с заполнением персональных данных в анкете")
    def check_elements(self):
        expect(self.elements.title).to_have_text(self.test_data.title)
        expect(self.elements.subtitle).to_have_text(self.test_data.subtitle)
        expect(self.elements.labels).to_contain_text(self.test_data.labels)
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.continue_)
        ).to_be_visible()
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.back)
        ).to_be_visible()

    @allure.step("Проверка обязательности заполнения поля")
    def check_required_fields(self, fields: list[FieldWithLabel]):
        for field in fields:
            expect(field.elements.error_msg).to_have_text(self.test_data.required_field)

    @allure.step("Проверка валидации поля дата рождения")
    def check_bday_validation(self):
        self.elements.birth_date.fill(datetime.now().strftime("%d.%m.%Y"))
        self.submit()
        expect(self.elements.birth_date.elements.error_msg).to_have_text(
            self.test_data.wrong_bday
        )

    @allure.step("Проверка валидации поля номер паспорта")
    def check_passport_validation(self):
        self.elements.passport_series.fill(WRONG_NUM)
        self.submit()
        expect(self.elements.passport_series.elements.error_msg).to_have_text(
            self.test_data.wrong_passport
        )

    @allure.step("Проверка валидации полей")
    def check_validation(self, data: Personal):
        fields = [
            self.elements.last_name,
            self.elements.first_name,
            self.elements.passport_series,
            self.elements.issued_by,
            self.elements.issuer_code,
            self.elements.legal_address,
        ]
        [field.fill("") for field in fields]
        date_fields = [
            self.elements.birth_date,
            self.elements.issue_date,
        ]
        [field.fill("wrong format") for field in date_fields]
        self.submit()
        self.check_required_fields(fields=fields)
        expect(self.elements.birth_date.elements.error_msg).to_have_text(
            self.test_data.wrong_date
        )
        expect(self.elements.issue_date.elements.error_msg).to_have_text(
            self.test_data.wrong_date
        )
        self.check_bday_validation()
        self.check_passport_validation()
        self.check_no_inn_validation(data)

    @allure.step("Проверка валидации на наличие ИНН")
    def check_no_inn_validation(self, data: Personal):
        self.fill_personal_data(data)
        self.elements.last_name.fill(WRONG_NUM)
        self.elements.first_name.fill(WRONG_NUM)
        self.submit()
        self.elements.no_inn_module.check_elements()
        self.elements.no_inn_module.close()

    @allure.step("Проверка отображения данных из ОРД")
    def check_pre_filled(self):
        expect(self.elements.last_name.elements.field).to_be_disabled()
        expect(self.elements.first_name.elements.field).to_be_disabled()
        expect(self.elements.patronym.elements.field).to_be_disabled()
        expect(self.elements.subtitle).to_have_text(self.test_data.prefilled)
