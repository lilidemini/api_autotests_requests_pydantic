import urllib

from enum import Enum
from typing import Any

import allure

from common.common.api_client import (
    ApiClient,
    Headers,
)
from config import conf


class RedirectsEndpoints(Enum):
    PASSPORT_URL = (
        "{passport}/auth/?retpath={retpath}&backpath={backpath}&origin={origin}"
    )
    PROMO_URL = "{base_url}/v2/information/"
    REGISTER_ONBOARDING_URL = "{base_url}/v2/registration/"
    SUPPORT_URL = "{yandex_main_page}/support/distr/ru/for-future-partners?utm=pdd"
    ONBOARDING_URL = "/v2/onboarding/"
    FINANCE_URL = "/v2/finance/"
    REFERRAL_URL = "{base_url}/v2/open/31KLL6gldZLGptPYrTuE7bq7pvBfl6Wl/"


class Redirects:
    def __init__(self, api_client: ApiClient) -> None:
        self.api = api_client

    def open_page(self, endpoint: str, **kwargs: Any) -> None:
        with allure.step(f"Переход на страницу {endpoint}"):
            kwargs["headers"] = Headers.HTML_TYPE.value
            self.api.get(path=endpoint, **kwargs)

    def check_redirect_to_promo(self) -> None:
        with allure.step("Проверка редиректа на промо страницу"):
            assert (
                RedirectsEndpoints.PROMO_URL.value.format(base_url=conf.base_url)
                == self.api.latest_request.url
            ) or (
                self.api.latest_request.text
                == '<p>Found. Redirecting to <a href="/v2/information/">/v2/information/</a></p>'
            ), (
                "Не произошел редирект на страницу промо"
                f" сформированная ссылка = {self.api.latest_request.url}"
            )

    def check_redirect_to_ya_id(self, endpoint: str) -> None:
        with allure.step("Проверка редиректа на сайт Я.ID"):
            actual_url = urllib.parse.unquote_plus(self.api.latest_request.url)
            retpath = f"{conf.base_url}{endpoint}"
            backpath = f"{conf.base_url}:443"
            assert actual_url in (
                RedirectsEndpoints.PASSPORT_URL.value.format(
                    passport=conf.passport.url,
                    retpath=retpath,
                    backpath=backpath,
                    origin="distrib",
                ),
                RedirectsEndpoints.PASSPORT_URL.value.format(
                    passport=conf.passport.url,
                    retpath=retpath,
                    backpath=backpath,
                    origin="distrib2",
                ),
            ), (
                "Не произошел редирект на страницу Я.ID,"
                f"сформированная ссылка = {self.api.latest_request.url}"
            )

    def check_redirect_to_register_page(self) -> None:
        with allure.step("Проверка редиректа на страницу регистрации"):
            parser_result = urllib.parse.urlparse(self.api.latest_request.url)
            assert (
                RedirectsEndpoints.REGISTER_ONBOARDING_URL.value.format(
                    base_url=conf.base_url
                )
                == f"{parser_result.scheme}://{parser_result.netloc}{parser_result.path}"
            ), (
                "Не произошел редирект на страницу регистрации,"
                f"сформированная ссылка = {self.api.latest_request.url}"
            )

    def check_redirect_to_support_page(self) -> None:
        with allure.step("Проверка редиректа на страницу поддержки с меткой PDD"):
            assert (
                RedirectsEndpoints.SUPPORT_URL.value.format(
                    yandex_main_page=conf.yandex.url
                )
                in self.api.latest_request.url
            ), (
                "Не произошел редирект на страницу поддержки с меткой PDD,"
                f"сформированная ссылка = {self.api.latest_request.url}"
            )

    def check_redirect_to_onboarding_page(self) -> None:
        with allure.step("Проверка редиректа на страницу онбординга"):
            assert (
                RedirectsEndpoints.ONBOARDING_URL.value in self.api.latest_request.text
            ), (
                "Не произошел редирект на страницу онбординга,"
                f"сформированная ссылка = {self.api.latest_request.text}"
            )

    def check_redirect_to_finance_page(self) -> None:
        with allure.step("Проверка редиректа на страницу финансов"):
            assert (
                RedirectsEndpoints.FINANCE_URL.value in self.api.latest_request.text
            ), (
                "Не произошел редирект на страницу финансов,"
                f"сформированная ссылка = {self.api.latest_request.text}"
            )

    def check_redirect_to_referral_page(self) -> None:
        with allure.step("Проверка редиректа на страницу приглашалочного партнера"):
            assert (
                RedirectsEndpoints.REFERRAL_URL.value.format(base_url=conf.base_url)
                == self.api.latest_request.url
            ), (
                "Не произошел редирект на страницу приглашалочного партнера,"
                f"сформированная ссылка = {self.api.latest_request.url}"
            )
