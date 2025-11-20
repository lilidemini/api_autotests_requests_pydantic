import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.locators.appform.self_employed_step import SelfEmployedStepElements
from distribution_interface.frontend.test_data.appform_test_data import AppformTestData


class AppformSelfEmployedStep(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.test_data = AppformTestData(lang).self_employed
        self.elements = SelfEmployedStepElements(self)

    @allure.step("Заполнение формы")
    def fill_form(self):
        self.elements.button_by_text.format_selector(
            text=self.test_data.continue_
        ).click()

    @allure.step("Проверка отображения элементов")
    def check_elements(self):
        self.elements.title.wait_for(state="visible")
        expect(self.elements.title).to_have_text(self.test_data.title)
        expect(
            self.elements.field.format_selector(text=self.test_data.description)
        ).to_be_visible()
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.continue_)
        ).to_be_visible()
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.back)
        ).to_be_visible()
