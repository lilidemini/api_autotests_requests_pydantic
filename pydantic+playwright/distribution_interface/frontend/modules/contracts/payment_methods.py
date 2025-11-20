import allure

from common.common.waiters import wait_for
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.locators.contracts.payment_method import PaymentMethodElements
from distribution_interface.frontend.test_data.contracts.side_bar_test_data import PaymentDetailsTestData


class PaymentMethod(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.elements = PaymentMethodElements(self)
        self.i18n = PaymentDetailsTestData(lang).i18n

    @allure.step("Проверка отображения элементов")
    def check_elements(self):
        expect(self.elements.label).to_be_visible()
        expect(self.elements.label).to_have_text(self.i18n["title"])
        expect(self.elements.selected_payment_method).to_be_visible()
        expect(self.elements.show_payment_details_button).to_have_text(
            self.i18n["show_payment_details"]
        )

    @allure.step("Проверка отображения деталей выбранного способа оплаты")
    def check_details_popup_elements(self, contract_info):
        expect(self.elements.payment_details_popup).to_be_visible()
        wait_for(lambda: self.elements.payment_details_popup.elements.label.locator.count() > 0, timeout=30)
        for field in self.i18n["payment_details"][contract_info.bank_type_id]:
            assert (
                field
                in self.elements.payment_details_popup.elements.label.locator.all_text_contents()
            ), f"Поле {field} на отображено"
