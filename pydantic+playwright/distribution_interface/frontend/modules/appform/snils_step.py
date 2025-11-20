import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.backend.appform.test_data import SNILS
from distribution_interface.frontend.locators.appform.snils_step import SnilsStepElements
from distribution_interface.frontend.test_data.appform_test_data import (
    PFRF_LINK,
    WRONG_NUM,
    AppformTestData,
)


class AppformSnilsStep(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.test_data = AppformTestData(lang).snils_step_data
        self.elements = SnilsStepElements(self)

    @allure.step("Заполнение формы")
    def fill_form(self):
        self.elements.snils.fill(SNILS)
        self.submit()

    @allure.step("Сохранение формы")
    def submit(self):
        self.elements.button_by_text.format_selector(
            text=self.test_data.continue_
        ).click()

    @allure.step("Проверка элементов шага с заполнением СНИЛС")
    def check_elements(self):
        expect(self.elements.title).to_have_text(self.test_data.title)
        expect(self.elements.subtitle).to_have_text(self.test_data.subtitle)
        expect(self.elements.snils.elements.label).to_have_text(
            self.test_data.snils_label
        )
        expect(self.elements.snils.elements.link).to_have_text(
            self.test_data.find_your_snils
        )
        expect(self.elements.snils.elements.field).to_be_visible()
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.continue_)
        ).to_be_visible()
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.back)
        ).to_be_visible()
        self.check_find_your_snils()

    @allure.step("Проверка валидации полей")
    def check_validation(self):
        self.submit()
        expect(self.elements.snils.elements.error_msg).to_have_text(
            self.test_data.required_field
        )
        self.elements.snils.fill(WRONG_NUM)
        self.submit()
        expect(self.elements.snils.elements.error_msg).to_have_text(
            self.test_data.incorrect_snils
        )

    @allure.step("Проверка ссылки на ПФР")
    def check_find_your_snils(self):
        expect(self.elements.snils.elements.link).to_have_attribute("href", PFRF_LINK)
