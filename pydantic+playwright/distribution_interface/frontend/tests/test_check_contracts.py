import allure
import pytest

from common.contract.helpers import Contract
from common.contract.test_data import (
    ContractsStatus,
    Residency,
)
from common.services.test_data import Service
from flaky import flaky

from distribution_interface.frontend.pages.contracts_page import ContractsPage
from distribution_interface.frontend.pages.finance_page import FinancePage


@allure.id(754801)
@allure.title("[UI] [Договоры] Проверка отображения всех договоров на {lang} языке")
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("is_resident", Residency.get_options())
@pytest.mark.parametrize("additional_params", [{}])
def test_check_user_contracts(get_user_with_contracts, lang, additional_params, page, is_resident):
    user, api_client = get_user_with_contracts
    expected_contracts = Contract(
        api_client=api_client, fake_login=user, lang=lang
    ).get_contracts()
    FinancePage(page=page, lang=lang) \
        .open_page() \
        .check_contracts_visibility(expected_contracts=expected_contracts)


@allure.id(754804)
@allure.title("[UI] [Договоры] Проверка возможности посмотреть договор на {lang} языке")
@pytest.mark.parametrize(
    ("service", "status", "lang"),
    [
        (Service.MARKET, ContractsStatus.ACTIVE, "ru"),
        (Service.GAMES, ContractsStatus.ACTIVE, "en"),
        (Service.TAXI, ContractsStatus.TERMINATED, "ru"),
        (Service.TRAVEL, ContractsStatus.TERMINATED, "en"),
    ],
)
@pytest.mark.parametrize("additional_params", [{}])
def test_check_view_agreement(
    get_user_with_contract, lang, additional_params, page, service, status
):
    user, api_client = get_user_with_contract
    expected_contracts = Contract(
        api_client=api_client, fake_login=user, lang=lang
    ).get_contracts()
    FinancePage(page=page, lang=lang) \
        .open_page() \
        .check_possibility_to_view_agreement(is_resident=expected_contracts[0].is_resident)


@allure.id(754807)
@allure.title("[UI] [Договоры] Проверка возможности скачать договор на {lang} языке")
@pytest.mark.parametrize(
    ("service", "status", "lang"),
    [
        (Service.MARKET, ContractsStatus.ACTIVE, "ru"),
        (Service.GAMES, ContractsStatus.ACTIVE, "en"),
        (Service.TAXI, ContractsStatus.TERMINATED, "ru"),
        (Service.TRAVEL, ContractsStatus.TERMINATED, "en"),
    ],
)
@pytest.mark.parametrize("additional_params", [{}])
@flaky(max_runs=2)
def test_check_download_contract(
    get_user_with_contract, lang, additional_params, page, service, status
):
    user, api_client = get_user_with_contract
    expected_contract = Contract(
        api_client=api_client, fake_login=user, lang=lang
    ).get_contract(service=service, status=status)
    FinancePage(page=page, lang=lang) \
        .open_page() \
        .check_downloaded_contract(contract=expected_contract)


@allure.id(754805)
@allure.title(
    "[UI] [Договоры] Проверка возможности расторгнуть/заключить договор повторно на {lang} языке"
)
@pytest.mark.parametrize(
    ("service", "status", "lang", "option"),
    [
        (Service.MARKET, ContractsStatus.ACTIVE, "ru", "terminate"),
        (Service.GAMES, ContractsStatus.ACTIVE, "en", "terminate"),
        (Service.TAXI, ContractsStatus.TERMINATED, "ru", "reopen"),
        (Service.TRAVEL, ContractsStatus.TERMINATED, "en", "reopen"),
    ],
)
@pytest.mark.parametrize("additional_params", [{}])
@flaky(max_runs=2)
def test_check_ability_to_terminate_reopen_contract(
    get_user_with_contract, lang, additional_params, page, service, status, option
):
    user, api_client = get_user_with_contract
    expected_contract = Contract(
        api_client=api_client, fake_login=user, lang=lang
    ).get_contract(service=service, status=status)
    FinancePage(page=page, lang=lang) \
        .open_page() \
        .check_context_menu_option(option, expected_contract)


@allure.id(754803)
@allure.title("[UI] [Договоры] Проверка платежных реквизитов на {lang} языке")
@pytest.mark.parametrize(
    ("service", "status", "lang"),
    [
        (Service.MARKET, ContractsStatus.ACTIVE, "ru"),
        (Service.GAMES, ContractsStatus.ACTIVE, "en"),
        (Service.TAXI, ContractsStatus.TERMINATED, "ru"),
        (Service.TRAVEL, ContractsStatus.TERMINATED, "en"),
    ],
)
@pytest.mark.parametrize("additional_params", [{}])
def test_check_payment_details(
    get_user_with_contract, lang, additional_params, page, service, status
):
    user, api_client = get_user_with_contract
    contract = Contract(api_client=api_client, fake_login=user, lang=lang)
    expected_contract = contract.get_contract(service=service, status=status)
    _, contract_info = contract.get_contract_info(
        contract_id=expected_contract.contract_id_nr
    )
    FinancePage(page=page, lang=lang) \
        .open_page() \
        .check_payment_details(contract_info=contract_info)


@allure.id(754802)
@allure.title(
    "[UI] [Договоры] Проверка добавления нового способа оплаты на {lang} языке"
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("is_resident", Residency.get_options())
@pytest.mark.parametrize("additional_params", [{}])
def test_check_new_payment_details(
    get_user_with_contracts, lang, additional_params, page, is_resident
):
    FinancePage(page=page, lang=lang, is_resident=is_resident) \
        .open_page() \
        .check_new_payment_details()


@allure.id(754806)
@allure.title(
    "[UI] [Договоры] Проверка отображения договоров для приглашенных партнеров на {lang} языке"
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("residency", Residency.get_options())
@pytest.mark.parametrize("additional_params", [{}])
def test_check_invited_user_contracts(
    get_invited_user_with_contracts, lang, residency, additional_params, page
):
    user, api_client = get_invited_user_with_contracts
    expected_contracts = Contract(
        api_client=api_client, fake_login=user, lang=lang
    ).get_contracts()
    ContractsPage(page=page, lang=lang) \
        .open_page() \
        .check_contracts_visibility(expected_contracts=expected_contracts, is_universal_contract=True)
