import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.locators.appform.company_check_module import CompanyCheckElements
from distribution_interface.frontend.test_data.appform_test_data import AppformTestData


class CompanyCheckModule(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.test_data = AppformTestData(lang).legal_entity
        self.elements = CompanyCheckElements(self)

    @allure.step("Подтверждение компании")
    def confirm(self):
        self.elements.button_by_text.format_selector(
            text=self.test_data.check_company_buttons[0]
        ).click()
        expect(self).not_to_be_visible()

    @allure.step("Проверка элементов окна")
    def check_elements(self):
        title = self.elements.title.format_selector(
            text=self.test_data.check_company_title
        )
        expect(title).to_be_visible(timeout=40_000)
        subtitle = self.elements.field_by_text.format_selector(
            text=self.test_data.check_company_subtitle
        )
        expect(subtitle).to_be_visible()
        for button in self.test_data.check_company_buttons:
            element = self.elements.button_by_text.format_selector(text=button)
            expect(element).to_be_visible()
