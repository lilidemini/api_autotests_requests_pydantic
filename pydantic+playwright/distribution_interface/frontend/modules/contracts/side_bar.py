import allure

from common.common.base_enums import FormType
from common.common.base_models import UserSignupFormModel
from common.contract.models import (
    ContractInfoModel,
    ContractModel,
)
from common.contract.test_data import ContractsStatus
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.locators.contracts.side_bar import SideBarElements
from distribution_interface.frontend.test_data.contracts.side_bar_test_data import SideBarTestData


class SideBar(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = SideBarElements(self)
        self.i18n = SideBarTestData(self.parent.lang).i18n

    @allure.step("Открытие формы добавления нового метода оплаты")
    def open_new_details_module(self):
        payment_methods = self.elements.payment_methods
        expect(payment_methods.elements.methods_dropdown).to_be_visible()
        payment_methods.elements.methods_dropdown.click()
        method = payment_methods.elements.method_by_text.format_selector(
            name=self.i18n["add_payment_method"]
        )
        expect(method).to_be_visible()
        method.click()

    @allure.step("Проверка отображения элементов")
    def check_elements(
        self,
        signup_form_info: UserSignupFormModel,
        contract_info: ContractInfoModel,
        all_contracts: list[ContractModel],
    ):
        expect(self.elements.header).to_have_text(self.i18n["settings_header"])
        self.elements.payment_methods.check_elements()
        expect(self.elements.payment_settings).to_have_text(self.i18n["settings"])
        fields = (
            self.i18n["self_employed_fields"]
            if signup_form_info.is_individual
            else self.i18n["not_self_employed_fields"][contract_info.bank_type_id]
        )
        all_fields = (
            self.elements.payment_details.elements.label.locator.all_text_contents()
        )
        for field in fields:
            assert field in all_fields, f"Поле {field} не отображено"
        if signup_form_info.id == FormType.INDIVIDUAL.value:
            self.check_no_vat_rate_and_np_npd()
        elif signup_form_info.id == FormType.SELF_EMPLOYED.value and list(
            filter(
                lambda c: c.status.slug == ContractsStatus.ACTIVE.value, all_contracts
            )
        ):
            self.check_np_npd()
        elif signup_form_info.id == FormType.LEGAL_ENTITY.value:
            self.check_vat_rate()
        self.elements.payment_methods.check_details_popup_elements(contract_info)

    @allure.step("Проверка формы добавления нового метода оплаты")
    def check_new_payment_module(self):
        self.open_new_details_module()
        self.elements.new_payment_details_popup.check_elements(
            is_resident=self.parent.is_resident
        )

    @allure.step("Проверка формы налогооблажения")
    def check_vat_rate(self):
        for label in self.i18n["vat_rate"]["labels"]:
            expect(
                self.elements.element_by_text.format_selector(text=label)
            ).to_be_visible()
        expect(self.elements.vat_rate_dropdown).to_be_visible()
        self.elements.vat_rate_dropdown.click()
        expect(self.elements.vat_rate_options).to_have_text(
            self.i18n["vat_rate"]["options"]
        )

    @allure.step("Проверка формы налога на профессиональный доход")
    def check_np_npd(self):
        for label in self.i18n["np_npd_labels"]:
            expect(
                self.elements.element_by_text.format_selector(text=label)
            ).to_be_visible()
        expect(self.elements.vat_rate_dropdown).not_to_be_visible()

    @allure.step("Проверка отсутствия форм налогооблажения")
    def check_no_vat_rate_and_np_npd(self):
        for label in [*self.i18n["vat_rate"]["labels"], *self.i18n["np_npd_labels"]]:
            expect(
                self.elements.element_by_text.format_selector(text=label)
            ).not_to_be_visible()
        expect(self.elements.vat_rate_dropdown).not_to_be_visible()
