from http import HTTPStatus

import allure
import pytest

from common.common.base_enums import StatusMessages
from common.services.test_data import Service
from common.statistics.helpers.basic_stats import BasicStats

from distribution_interface.backend.external.wallets_external.helpers import WalletExternal


@allure.id(855159)
@allure.title("[External] Получение кошелька по текущему партнеру сессии")
@pytest.mark.smoke
@pytest.mark.parametrize("service", [Service.MARKET])
def test_wallet(get_user_with_active_contract_for_external, service):
    api_client, user = get_user_with_active_contract_for_external
    expected_wallet_data = BasicStats(
        api_client=api_client, fake_login=user
    ).get_wallet_result()
    WalletExternal(api_client=api_client, fake_login=user).check_wallet(
        expected_wallet_data=expected_wallet_data
    )


@allure.id(855149)
@allure.title(
    "[External] Получение кошелька для триального периода по текущему партнеру сессии"
)
@pytest.mark.smoke
@pytest.mark.parametrize("service", [Service.MARKET])
def test_trial_wallet(get_user_with_trial_for_external, service):
    api_client, user = get_user_with_trial_for_external
    expected_wallet_data = BasicStats(
        api_client=api_client, fake_login=user
    ).get_wallet_result()
    WalletExternal(api_client=api_client, fake_login=user).check_wallet(
        expected_wallet_data=expected_wallet_data
    )


@allure.id(855148)
@allure.title("[External] Получение кошелька для пустого пользователя")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [{}])
def test_wallet_empty_user(get_registered_user, additional_params):
    api_client, user = get_registered_user
    wallet = WalletExternal(api_client=api_client, fake_login=user.login).get_wallet()
    assert not wallet, "Найдена информация о кошельке"


@allure.id(855144)
@allure.title("[External] Получение кошелька без выплат по UID")
@pytest.mark.smoke
@pytest.mark.parametrize("service", [Service.MARKET])
def test_wallet_by_uid(get_user_with_active_contract_for_external, service):
    api_client, user = get_user_with_active_contract_for_external
    expected_wallet_data = BasicStats(
        api_client=api_client, fake_login=user
    ).get_wallet_result()
    WalletExternal(api_client=api_client, fake_login=user).check_wallet_by_uid(
        expected_wallet_data=expected_wallet_data,
        service=Service.MARKET,
        is_trial=False,
        with_payment=False,
    )


@allure.id(855542)
@allure.title("[External] Получение кошелька с расчетом будущей выплаты по UID")
@pytest.mark.smoke
@pytest.mark.parametrize("service", [Service.MARKET])
def test_wallet_with_payment_count_by_uid(get_user_to_check_payment, service):
    api_client, user, expected_wallet_data = get_user_to_check_payment
    WalletExternal(api_client=api_client, fake_login=user).check_wallet_by_uid(
        expected_wallet_data=expected_wallet_data,
        service=Service.MARKET,
        is_trial=False,
        with_payment=True,
    )


@allure.id(855158)
@allure.title("[External] Получение кошелька для триального периода по UID")
@pytest.mark.smoke
@pytest.mark.parametrize("service", [Service.MARKET])
def test_trial_wallet_by_uid(get_user_with_trial_for_external, service):
    api_client, user = get_user_with_trial_for_external
    expected_wallet_data = BasicStats(
        api_client=api_client, fake_login=user
    ).get_wallet_result()
    WalletExternal(api_client=api_client, fake_login=user).check_wallet_by_uid(
        expected_wallet_data=expected_wallet_data,
        service=Service.MARKET,
        is_trial=True,
        with_payment=False,
    )


@allure.id(855143)
@pytest.mark.xfail(reason="Таска [DI-10474]", strict=True)
@allure.title("[External] Проверка получения кошелька по неверному uid")
@pytest.mark.smoke
@pytest.mark.parametrize("uid", ["test", " "])
@pytest.mark.parametrize("service", [Service.MARKET])
def test_get_wallet_uid_negative(
    get_user_with_active_contract_for_external, uid, service
):
    api_client, login = get_user_with_active_contract_for_external
    response = WalletExternal(
        api_client=api_client, fake_login=login
    ).get_wallet_by_uid(uid=uid, with_payment=False, status_code=HTTPStatus.NOT_FOUND)
    assert response.reason == StatusMessages.NOT_FOUND.value, "Неверная причина ошибки"
