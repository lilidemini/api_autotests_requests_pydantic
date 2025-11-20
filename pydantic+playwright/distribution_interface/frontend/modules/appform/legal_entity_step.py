import random

import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.backend.appform.models import LegalEntity
from distribution_interface.backend.appform.test_data import DEFAULT_INN
from distribution_interface.frontend.locators.appform.legal_entity_step import LegalEntityElements
from distribution_interface.frontend.test_data.appform_test_data import (
    FORM_TYPES_LEN_WO_IP,
    WRONG_NUM,
    AppformTestData,
)


class AppfromLegalEntityStep(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.test_data = AppformTestData(lang).legal_entity
        self.elements = LegalEntityElements(self, lang)

    @allure.step("Заполнение формы")
    def fill_resident_form(self):
        form_type = self.elements.field_by_text.format_selector(
            text=self.test_data.form_type
        )
        expect(form_type).to_be_visible()
        form_type.click()
        organization_form = random.choice(
            self.elements.form_types.all_elements()[:FORM_TYPES_LEN_WO_IP]
        )
        organization_form.click()
        tax_option = random.choice(self.elements.tax_options.all_elements())
        tax_option.click()
        self.elements.field_by_text.fill_formatted(self.test_data.inn, DEFAULT_INN)

    @allure.step("Заполнение формы")
    def fill_non_resident_form(self, data: LegalEntity):
        self.elements.field_by_text.fill_formatted(
            self.test_data.non_res_fields[0], data.company_name
        )
        self.elements.field_by_text.fill_formatted(
            self.test_data.non_res_fields[1], data.registration_nr
        )

    @allure.step("Заполнение формы")
    def fill_form(self, data: LegalEntity, *, is_resident: bool):
        self.fill_resident_form() if is_resident else self.fill_non_resident_form(data)
        self.submit(is_resident=is_resident)

    @allure.step("Сохранение формы")
    def submit(self, *, is_resident: bool):
        self.elements.button_by_text.format_selector(
            text=self.test_data.continue_
        ).click()
        if is_resident:
            self.elements.company_check_module.check_elements()
            self.elements.company_check_module.confirm()

    @allure.step("Проверка основных элементов")
    def check_base_elements(self):
        expect(self.elements.title).to_have_text(self.test_data.title)
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.continue_)
        ).to_be_visible()
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.back)
        ).to_be_visible()

    @allure.step("Проверка элементов резидента")
    def check_resident_elements(self):
        expect(self.elements.subtitle).to_have_text(self.test_data.subtitle)
        form_type = self.elements.field_by_text.format_selector(
            text=self.test_data.form_type
        )
        expect(form_type).to_be_visible()
        form_type.click()
        expect(self.elements.form_types).to_have_text(self.test_data.form_options)
        expect(
            self.elements.field_by_text.format_selector(text=self.test_data.tax_form)
        ).to_be_visible()
        expect(self.elements.tax_options).to_have_text(self.test_data.tax_options)
        expect(
            self.elements.field_by_text.format_selector(text=self.test_data.inn)
        ).to_be_visible()

    @allure.step("Проверка элементов нерезидента")
    def check_non_resident_elements(self):
        expect(self.elements.subtitle).to_have_text(self.test_data.subtitle_non_res)
        for field in self.test_data.non_res_fields:
            expect(
                self.elements.field_by_text.format_selector(text=field)
            ).to_be_visible()
        document_scan = self.elements.field_by_text.format_selector(
            text=self.test_data.document_scan
        )
        expect(document_scan).to_be_visible()

    @allure.step("Проверка элементов")
    def check_elements(self, *, is_resident: bool):
        self.check_base_elements()
        self.check_resident_elements() if is_resident else self.check_non_resident_elements()

    @allure.step("Проверка валидации полей")
    def check_validation(self, *, is_resident: bool):
        if is_resident:
            inn = self.elements.field_by_text.format_selector(text=self.test_data.inn)
            inn.fill(WRONG_NUM)
            self.elements.button_by_text.format_selector(
                text=self.test_data.continue_
            ).click()
            expect(inn.elements.error_msg).to_be_visible()
            expect(inn.elements.error_msg).to_have_text(self.test_data.wrong_inn)
