import random

import allure

from common.common.waiters import wait_for
from common.contract.models import (
    ContractInfoModel,
    ContractModel,
)
from common.frontend.elements.base_element import expect
from common.frontend.pages.root_page import RootPage
from playwright.sync_api import Page

from distribution_interface.frontend.locators.finance.finance import FinanceElements
from distribution_interface.frontend.test_data.contracts.contract_info import CONTRACT_INFO_IF_RESIDENT
from distribution_interface.frontend.test_data.contracts.contracts_test_data import (
    AGREEMENT_IF_RESIDENT,
    ContractsTestData,
)
from distribution_interface.frontend.utils import read_from_pdf


class FinancePage(RootPage):
    def __init__(
        self,
        page: Page,
        endpoint: str | None = None,
        lang: str | None = None,
        *,
        is_resident: bool | None = None,
    ) -> None:
        self.endpoint = endpoint or "/v2/finance/"
        self.page = page
        self.lang = lang
        self.elements = FinanceElements(self)
        self.i18n = ContractsTestData(lang=self.lang).i18n
        self.is_resident = is_resident
        super().__init__(
            page=self.page,
            endpoint=self.endpoint,
            lang=self.lang,
        )

    @allure.step("Выбор нужного контракта")
    def select_exact_contract(self, expected_contract: ContractModel):
        wait_for(lambda: self.elements.contracts.locator.all())
        contracts = wait_for(
            lambda: [
                contract
                for contract in self.elements.contracts.all_elements()
                if expected_contract.contract_id
                in contract.elements.number.text_content()
            ]
        )
        return next(iter(contracts))

    @allure.step("Скачивание контракт")
    def get_downloaded_contract(self, expected_contract: ContractModel) -> str:
        contract = self.select_exact_contract(expected_contract)
        with self.page.expect_download() as download_info:
            contract.download_contract()
        return read_from_pdf(path=download_info.value.path())

    @allure.step("Проверка отображения контрактов")
    def check_contracts_visibility(
        self,
        expected_contracts: list[ContractModel],
        *,
        is_universal_contract: bool = False,
    ):
        self.elements.contracts.wait_for_count(count=len(expected_contracts))
        actual_contracts = self.elements.contracts.all_elements()
        assert len(actual_contracts) == len(
            expected_contracts
        ), "Количество договоров не равно ожидаемому"
        for actual_contract in actual_contracts:
            actual_contract.check_contract_row_visibility(
                expected_contracts, is_universal_contract=is_universal_contract
            )

    @allure.step("Проверка возможности посмотреть договор")
    def check_possibility_to_view_agreement(self, *, is_resident: bool):
        wait_for(lambda: self.elements.contracts.elements.actions.locator.all())
        self.check_wallet_visibility()
        with self.page.context.expect_page() as new_page_info:
            random.choice(self.elements.contracts.all_elements()).view_agreement()
        link = new_page_info.value.url
        assert (
            AGREEMENT_IF_RESIDENT.get(is_resident) in link
        ), f"Неверная ссылка на договор - {link}"

    @allure.step("Проверка скачанного контракта")
    def check_downloaded_contract(self, contract: ContractModel):
        file_text = self.get_downloaded_contract(contract).replace(" ", "")
        for info in CONTRACT_INFO_IF_RESIDENT.get(contract.is_resident):
            assert (
                info.replace(" ", "") in file_text
            ), f"Информации нет в договоре - {info}"
        for payment_detail in [
            value
            for value in contract.payment_details.values()
            if value and value.isdigit()
        ]:
            assert (
                payment_detail in file_text
            ), f"Платежная информация не найден в договоре - {payment_detail}"

    @allure.step("Проверка опции {option} в контекстном меню")
    def check_context_menu_option(self, option: str, expected_contract: ContractModel):
        contract = self.select_exact_contract(expected_contract)
        contract.elements.actions.select_content_menu_option(option=self.i18n[option])
        terminate_message = self.i18n[f"{option}_text"].format(
            contract_id=expected_contract.contract_id, service=expected_contract.service
        )
        frame_text_content = self.wait_for_frame_text_content(
            frame_index=1, selector=self.elements.chat_message.selector
        )
        assert frame_text_content == terminate_message, "Чат с поддержкой не появился"

    @allure.step("Проверка платежных реквизитов")
    def check_payment_details(self, contract_info: ContractInfoModel):
        expect(
            self.elements.element_by_text.format_selector(text=self.i18n["top_header"])
        ).to_be_visible()
        expect(
            self.elements.element_by_text.format_selector(text=self.i18n["header"])
        ).to_be_visible()
        payment_account = self.i18n["payment_account"].format(
            numbers=contract_info.account_nr[-4:]
        )
        self.elements.payment_details.format_selector(
            account=payment_account, details=self.i18n["show_details"]
        ).click()
        self.elements.payment_methods.check_details_popup_elements(contract_info)

    @allure.step("Проверка создания новых методов оплаты")
    def check_new_payment_details(self):
        payment_details_button = self.elements.button_by_text.format_selector(
            text=self.i18n["add_payment_account"]
        )
        expect(payment_details_button).to_be_visible()
        payment_details_button.click()
        self.elements.payment_details_modal.check_elements(is_resident=self.is_resident)
