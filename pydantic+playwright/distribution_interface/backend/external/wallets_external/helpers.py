from datetime import datetime
from enum import Enum
from typing import Any

import allure

from common.common.api_client import ApiClient
from common.common.pg_actions import get_user_id
from common.services.test_data import Service
from common.statistics.models import WalletData
from config import conf

from distribution_interface.backend.external.wallets_external.models import (
    Period,
    Wallet,
    WalletResponse,
)

ADD_PAYMENT_PARAM = '{"add_fin_payment": true}'


class WalletExternalEndpoints(Enum):
    WALLET = "/api/v2/wallets_external/"
    WALLET_BY_UID = "/api/v2/wallets_external/{uid}/"


class WalletExternal:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str,
        lang: str | None = None,
    ):
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.lang = lang or "ru"
        self.fake_login = fake_login
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, Any]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение кошелька по текущему партнеру сессии")
    def get_wallet(self, **kwargs: Any) -> list[Wallet]:
        response = self.api.get(
            path=WalletExternalEndpoints.WALLET.value,
            headers=self.get_headers,
            additional_params=self.additional_params,
            **kwargs,
        ).json()
        return response if kwargs else WalletResponse(**response).data

    @allure.step("Получение кошелька по идентификатору пользователя")
    def get_wallet_by_uid(
        self, *, with_payment: bool, uid: int | None = None, **kwargs: Any
    ) -> list[Wallet]:
        response = self.api.get(
            path=WalletExternalEndpoints.WALLET_BY_UID.value.format(
                uid=uid or get_user_id(login=self.fake_login)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params
            | (dict(data=ADD_PAYMENT_PARAM) if with_payment else {}),
            **kwargs,
        )
        return response if kwargs else WalletResponse(**response.json()).data

    @allure.step("Проверка кошелька")
    def check_wallet(self, expected_wallet_data: WalletData):
        wallet_data = self.get_wallet()[0]
        self._base_wallet_checks(
            wallet_data=wallet_data, expected_wallet_data=expected_wallet_data
        )

    @allure.step("Проверка кошелька по UID")
    def check_wallet_by_uid(
        self,
        expected_wallet_data: WalletData,
        service: Service,
        *,
        is_trial: bool,
        with_payment: bool,
    ):
        wallet_data = self.get_wallet_by_uid(with_payment=with_payment)[0]
        self._base_wallet_checks(
            wallet_data=wallet_data, expected_wallet_data=expected_wallet_data
        )
        assert wallet_data.service_id == service.value, "Неверный сервис"
        assert wallet_data.is_trial == is_trial, "Неверный статус триала"
        if with_payment:
            assert wallet_data.will_pay_value, "Отсутствует выплата"

    def _base_wallet_checks(
        self, wallet_data: Wallet, expected_wallet_data: WalletData
    ):
        assert wallet_data.type == "current"
        assert (
            wallet_data.value == expected_wallet_data.value
        ), "Неверное вознаграждение"
        assert wallet_data.currency == expected_wallet_data.currency, "Неверная валюта"
        assert wallet_data.user_id == get_user_id(
            login=self.fake_login
        ), "Неверный идентификатор пользователя"
        date = datetime.now()
        assert wallet_data.period == Period(
            start_day=1, end_day=date.day, month=date.month
        ), "Неверный период"
