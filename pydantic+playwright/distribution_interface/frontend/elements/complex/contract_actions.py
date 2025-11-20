import allure

from common.contract.models import ContractModel
from common.contract.test_data import ContractsStatus
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.locators.contracts.contract_actions import ContractActionsElements


class ContractActions(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = ContractActionsElements(self)

    @allure.step("Выбор опции из контекстного меню")
    def select_content_menu_option(self, option: str):
        self.elements.show_actions_button.click()
        expect(self.elements.context_menu).to_be_visible()
        self.elements.context_menu_button.format_selector(text=option).click()

    @allure.step("Скачивание договора")
    def download_contract(self):
        self.elements.download_button.click()

    @allure.step("Просмотр договора")
    def view_agreement(self):
        self.elements.show_actions_button.click()
        expect(self.elements.context_menu).to_be_visible()
        self.elements.context_menu_buttons.all_elements()[0].click()

    @allure.step("Проверка отображения элементов")
    def check_elements(
        self, expected_contract: ContractModel, *, is_finance: bool = False
    ):
        if not is_finance:
            expect(self.elements.download_button).to_have_text(
                self.parent.i18n["download"]
            )
        expect(self.elements.show_actions_button).to_be_visible()
        self.elements.show_actions_button.click()
        expect(self.elements.context_menu).to_be_visible()
        if expected_contract.status.slug == ContractsStatus.ACTIVE.value:
            self_employed = bool(
                expected_contract.self_employed_status
                and expected_contract.self_employed_status.has_collaterals
            )
            menu_options = self.parent.i18n[
                "self_employed_options"
                if self_employed
                else "not_self_employed_options"
            ]
        else:
            menu_options = self.parent.i18n["terminated_options"]
        expect(self.elements.context_menu_buttons).to_have_text(menu_options)
        self.elements.show_actions_button.click()
