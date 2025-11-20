import allure

from common.contract.test_data import Residency
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.locators.contracts.new_payment_details_modul import NewPaymentDetailsModalElements
from distribution_interface.frontend.test_data.contracts.new_payment_test_data import (
    WRONG_ACCOUNT_VALUE,
    NewPaymentTestData,
)


class NewPaymentDetailsModal(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = NewPaymentDetailsModalElements(self)
        self.i18n = NewPaymentTestData(lang=self.parent.lang).i18n

    @allure.step("Проверка отображения элементов")
    def check_elements(self, is_resident: Residency):
        self.elements.header.wait_for(state="visible", timeout=30_000)
        expect(self.elements.header).to_have_text(self.i18n["header"])
        types_data = self.check_payment_types(is_resident=is_resident)
        self.check_set_as_main_checkbox()
        expect(self.elements.buttons).to_have_text(self.i18n["buttons"])
        self.check_payment_types_validation(types_data, is_resident=is_resident)
        self.elements.buttons.all_elements()[1].click()
        expect(self.elements.header).not_to_be_visible()

    @allure.step("Проверка выбора типа оплаты")
    def check_payment_type_selection(self, index: int, fields: str, i18n: dict):
        self.elements.payment_type.format_selector(label=i18n["options"][index]).click()
        assert "checked" in self.elements.payment_type.format_selector(
            label=i18n["options"][index]
        ).get_attribute("class")
        for label in i18n[fields]:
            expect(self.elements.detail.format_selector(label=label)).to_be_visible()

    @allure.step("Проверка отображения типов оплаты")
    def check_payment_types(self, is_resident: Residency) -> dict:
        if is_resident == Residency.NON_RESIDENT:
            i18n = self.i18n["bank_account"]
            expect(self.elements.type_title).to_be_visible()
            expect(self.elements.type_title).to_have_text(i18n["options_title"])
            expect(self.elements.payment_types).to_have_text(i18n["options"])
            self.check_payment_type_selection(index=0, fields="first_fields", i18n=i18n)
            self.check_payment_type_selection(
                index=1, fields="second_fields", i18n=i18n
            )
            expect(
                self.elements.detail.format_selector(label=i18n["first_fields"][0])
            ).not_to_be_visible()
        else:
            i18n = self.i18n["payment"]
            for label in i18n["fields"]:
                expect(
                    self.elements.detail.format_selector(label=label)
                ).to_be_visible()
        return i18n

    @allure.step("Проверка настроек")
    def check_set_as_main_checkbox(self):
        checkbox = self.elements.set_as_main_checkbox
        hint = self.elements.set_as_main_hint
        expect(checkbox).to_have_text(self.i18n["checkbox"])
        expect(hint).to_have_text(self.i18n["checkbox_hint"])
        checkbox.click()
        expect(hint).not_to_be_visible()

    @allure.step("Проверка валидации полей")
    def check_payment_types_validation(self, types_data: dict, is_resident: Residency):
        if is_resident == Residency.NON_RESIDENT:
            self.elements.payment_type.format_selector(
                label=types_data["options"][0]
            ).click()
        button = self.elements.buttons.all_elements()[0]
        button.click()
        for label in types_data["required_fields"]:
            field = self.elements.detail.format_selector(label=label)
            expect(field).to_contain_text(self.i18n["required_field_error"])
            field.elements.field.fill(WRONG_ACCOUNT_VALUE)
        button.click()
        for label in types_data["required_fields"]:
            expect(self.elements.detail.format_selector(label=label)).to_contain_text(
                types_data["errors"][label]
            )
