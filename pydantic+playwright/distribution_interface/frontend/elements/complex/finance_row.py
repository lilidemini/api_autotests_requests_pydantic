import allure

from common.contract.models import ContractModel
from common.contract.test_data import ContractsStatus
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.locators.finance.finance_row import FinanceRowElements
from distribution_interface.frontend.test_data.contracts.contracts_test_data import ContractRowTestData


class FinanceRow(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = FinanceRowElements(self)
        self.i18n = ContractRowTestData(lang=self.parent.lang).i18n

    @allure.step("Скачивание контракта")
    def download_contract(self):
        self.elements.download.click()

    @allure.step("Просмотр договора")
    def view_agreement(self):
        self.elements.actions.view_agreement()

    @allure.step("Выбор нужного контракта")
    def select_exact_contract(self, expected_contracts: list[ContractModel]):
        expect(self.elements.number).to_be_visible()
        contracts = [
            contract
            for contract in expected_contracts
            if contract.contract_id in self.elements.number.text_content()
        ]
        assert contracts, f"Контракт {self.elements.number.text_content()} не найден"
        return next(iter(contracts))

    @allure.step("Проверка отображения строк договоров")
    def check_contract_row_visibility(
        self,
        expected_contracts: list[ContractModel],
        *,
        is_universal_contract: bool = False,
    ):
        expected_contract = self.select_exact_contract(expected_contracts)
        expect(self.elements.service_name).to_contain_text(expected_contract.service)
        self_employed = expected_contract.self_employed_status
        if self_employed and self_employed.enabled:
            expect(self.elements.service_name).to_contain_text(
                self.i18n["self_employed_finance_status"]
            )
        else:
            expect(self.elements.self_employed_status).to_be_hidden()
        if expected_contract.status.slug == ContractsStatus.ACTIVE.value:
            expect(self.elements.status).to_have_text(expected_contract.status.caption)
        else:
            status_text = (
                f"{expected_contract.status.caption} "
                f"{self.i18n['terminated_separator']} {expected_contract.contract_end_dt_actual}"
            )
            expect(self.elements.status).to_have_text(status_text)
        number_text = (
            f"{expected_contract.contract_id} "
            f"{self.i18n['number_separator']} {expected_contract.contract_start_dt_actual}"
        )
        expect(self.elements.number).to_have_text(number_text)
        expect(self.elements.download).to_be_visible()
        if is_universal_contract:
            expect(self.elements.actions).not_to_be_visible()
        else:
            self.elements.actions.check_elements(
                expected_contract=expected_contract, is_finance=True
            )
