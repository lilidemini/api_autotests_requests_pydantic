import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from faker import Faker

from distribution_interface.frontend.locators.appform.signer_step import SignerStepElements
from distribution_interface.frontend.test_data.appform_test_data import AppformTestData


class AppformSignerStep(BaseElement):
    def __init__(self, selector, parent, lang, is_resident):
        super().__init__(selector, parent)
        self.lang = lang
        self.test_data = AppformTestData(lang).signer
        self.elements = SignerStepElements(self)
        self.faker = Faker(["ru_RU"] if is_resident else None)

    @allure.step("Заполнение формы")
    def fill_form(self):
        self.elements.field.fill_formatted(self.test_data.fio, self.faker.name())
        if self.elements.field.format_selector(
            text=self.test_data.position
        ).is_visible():
            self.elements.field.fill_formatted(
                self.test_data.position, self.faker.text(max_nb_chars=10)
            )
        self.submit()

    @allure.step("Сохранение формы")
    def submit(self):
        self.elements.button_by_text.format_selector(
            text=self.test_data.continue_
        ).click()

    @allure.step("Проверка элементов")
    def check_elements(self):
        expect(self.elements.title).to_have_text(self.test_data.title)
        expect(self.elements.subtitle).to_have_text(self.test_data.subtitle)
        if self.elements.field.format_selector(
            text=self.test_data.position
        ).is_visible():
            expect(
                self.elements.field.format_selector(text=self.test_data.fio)
            ).to_be_visible()
            roles = self.test_data.position_roles
        else:
            roles = self.test_data.roles

        expect(
            self.elements.field.format_selector(text=self.test_data.role)
        ).to_be_visible()
        expect(self.elements.options).to_have_text(roles)
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.continue_)
        ).to_be_visible()
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.back)
        ).to_be_visible()

    @allure.step("Проверка валидации полей")
    def check_validation(self):
        self.elements.field.format_selector(text=self.test_data.fio).fill("")
        self.submit()
        element = self.elements.field.format_selector(text=self.test_data.fio)
        expect(element.elements.error_msg).to_have_text(self.test_data.required_field)
