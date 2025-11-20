from __future__ import annotations

from collections.abc import Callable
from enum import Enum
from http.cookiejar import Cookie
from typing import Any
from urllib.parse import (
    parse_qsl,
    urlencode,
    urlparse,
)

import allure
import curlify
import requests

from common.common.base_enums import UrlPath
from config import conf
from requests import Response
from requests.cookies import RequestsCookieJar


def timeout_logging(func: Callable[..., Any]) -> Callable[..., Any]:
    """Декоратор для добавления requests при падении запроса по таймауту"""

    def logging(*args: object, **kwargs: dict[str, Any]) -> Response:
        try:
            return func(*args, **kwargs)
        except requests.exceptions.Timeout as e:
            if kwargs.get("secure_data"):
                raise requests.exceptions.Timeout(e) from e
            with allure.step(f"[{e.request.method}] {e.request.url}"):
                if e.request.headers.get("Cookie"):
                    del e.request.headers["Cookie"]
                curl = curlify.to_curl(e.request, compressed=True, verify=True)
                allure.attach(curl, "curl", allure.attachment_type.TEXT)
                raise requests.exceptions.Timeout(e) from e

    return logging


def allure_listener(response: Response, *args: Any, **kwargs: Any) -> None:
    """Функция для логирования запросов и ответов для ApiClient"""

    def formatter(resp: Response) -> str:
        """Форматирование информации для логирования"""
        resp_message = f"status_code: {resp.status_code} \n Content: \n {resp.text}"
        if resp.request.headers.get("Cookie"):
            del resp.request.headers["Cookie"]
        return resp_message

    with allure.step(f"[{response.request.method}] {response.url}"):
        resp_text = formatter(response)
        curl = curlify.to_curl(response.request, compressed=True, verify=True)
        allure.attach(curl, "curl", allure.attachment_type.TEXT)
        allure.attach(resp_text, "response", allure.attachment_type.TEXT)


class ApiClient:
    """Клиент для работы с API"""

    def __init__(
        self,
        cookie_jar: RequestsCookieJar | None = None,
        base_url: str | None = None,
    ) -> None:
        self.base_url = base_url
        self.cookie_jar = cookie_jar
        self.latest_request = None

    @property
    def get_headers(self) -> dict[str, Any]:
        return Headers.NONE_TYPE.value

    @property
    def cookies_list(self) -> list[dict]:
        def cookie_to_dict(cookie: Cookie):
            cookie_fields = ["name", "value", "domain", "path", "secure", "expires"]
            cookie_dict = {}

            for field in cookie_fields:
                cookie_field_value = getattr(cookie, field)
                if cookie_field_value is not None:
                    cookie_dict[field] = cookie_field_value

            return cookie_dict

        return list(map(cookie_to_dict, self.cookie_jar))

    def set_cookie(self, key: str, value: str) -> None:
        self.cookie_jar.update({key: value})

    def _create_headers(self, headers: dict | None) -> dict | None:
        headers = headers or {}
        if conf.is_ts and self.base_url == conf.backend_url:
            headers |= conf.admin_headers
        if UrlPath.PARTNER_BLOGGERS in self.base_url:
            headers |= {"DI-Is-Extra": "true"}
        if not headers:
            return self.get_headers
        return headers

    def _create_url(
        self, path: str, additional_params: dict[str, str] | None = None
    ) -> str:
        url = f"{self.base_url}{path}"
        if not additional_params:
            return url
        query = urlparse(url)
        current_params = dict(parse_qsl(query.query), **additional_params)
        return query._replace(query=urlencode(current_params)).geturl()

    @timeout_logging
    def get(
        self,
        path: str,
        headers: dict[str, Any] | None = None,
        params: dict | None = None,
        time_out: int = 180,
        status_code: int | None = None,
        additional_params: dict[str, str] | None = None,
        *,
        allow_redirects: bool = True,
        secure_data: bool = False,
        without_error_message: bool = False,
    ) -> Response:
        """Метод для выполнения GET запроса"""
        url = self._create_url(path=path, additional_params=additional_params)
        headers = self._create_headers(headers=headers)
        self.latest_request = requests.get(
            url=url,
            cookies=self.cookie_jar,
            params=params,
            headers=headers,
            timeout=time_out,
            verify=False,
            allow_redirects=allow_redirects,
            hooks={"response": allure_listener} if not secure_data else None,
        )
        self.check_status_code(
            status_code=status_code, without_error_message=without_error_message
        )
        return self.latest_request

    @timeout_logging
    def post(
        self,
        path: str,
        headers: dict[str, Any],
        params: dict | None = None,
        files: dict | list | None = None,
        data: Any = None,
        json: dict | None = None,
        status_code: int | None = None,
        time_out: int = 600,
        additional_params: dict[str, str] | None = None,
        *,
        allow_redirects: bool = True,
        secure_data: bool = False,
        without_error_message: bool = False,
    ) -> Response:
        """Метод для выполнения POST запроса"""
        url = self._create_url(path=path, additional_params=additional_params)
        headers = self._create_headers(headers=headers)
        self.latest_request = requests.post(
            url=url,
            cookies=self.cookie_jar,
            params=params,
            headers=headers,
            timeout=time_out,
            files=files,
            data=data,
            json=json,
            verify=False,
            allow_redirects=allow_redirects,
            hooks={"response": allure_listener} if not secure_data else None,
        )
        self.check_status_code(
            status_code=status_code, without_error_message=without_error_message
        )
        return self.latest_request

    @timeout_logging
    def put(
        self,
        path: str,
        headers: dict[str, Any],
        params: dict | None = None,
        files: dict | list | None = None,
        data: Any = None,
        json: dict | None = None,
        status_code: int | None = None,
        time_out: int = 600,
        additional_params: dict[str, str] | None = None,
        *,
        allow_redirects: bool = True,
        secure_data: bool = False,
        without_error_message: bool = False,
    ) -> Response:
        """Метод для выполнения PUT запроса"""
        url = self._create_url(path=path, additional_params=additional_params)
        headers = self._create_headers(headers=headers)
        self.latest_request = requests.put(
            url=url,
            cookies=self.cookie_jar,
            params=params,
            headers=headers,
            timeout=time_out,
            files=files,
            data=data,
            json=json,
            verify=False,
            allow_redirects=allow_redirects,
            hooks={"response": allure_listener} if not secure_data else None,
        )
        self.check_status_code(
            status_code=status_code, without_error_message=without_error_message
        )
        return self.latest_request

    @timeout_logging
    def delete(
        self,
        path: str,
        headers: dict[str, Any],
        status_code: int | None = None,
        time_out: int = 180,
        params: dict | None = None,
        additional_params: dict[str, str] | None = None,
        *,
        secure_data: bool = False,
        without_error_message: bool = False,
    ) -> Response:
        """Метод для выполнения DELETE запроса"""
        url = self._create_url(path=path, additional_params=additional_params)
        headers = self._create_headers(headers=headers)
        self.latest_request = requests.delete(
            url=url,
            cookies=self.cookie_jar,
            headers=headers,
            timeout=time_out,
            verify=False,
            hooks={"response": allure_listener} if not secure_data else None,
            params=params,
        )
        self.check_status_code(
            status_code=status_code, without_error_message=without_error_message
        )
        return self.latest_request

    def check_status_code(
        self, status_code: int | None, *, without_error_message: bool
    ) -> None:
        """Метод для проверки статус кода"""
        with allure.step("Проверка статуса кода запроса"):
            message = (
                "check error in response text"
                if without_error_message
                else self.latest_request.text
            )
            if not status_code:
                assert self.latest_request, (
                    "Произошла ошибка при выполнении запроса."
                    f" Status code: {self.latest_request.status_code}"
                    f" message: {message},"
                )
            else:
                assert self.latest_request.status_code == status_code, (
                    "Неправильный статус код,"
                    f"ожидался: {status_code} , "
                    f"получен: {self.latest_request.status_code} ,"
                    f"message: {message}"
                )


class Headers(Enum):
    NONE_TYPE = None
    JSON_TYPE = {"Content-Type": "application/json"}
    XML_TYPE = {"X-Requested-With": "XMLHttpRequest"}
    HTML_TYPE = {"Accept": "text/html"}
