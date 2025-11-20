import time

from hashlib import md5

from config import conf
from playwright.sync_api import BrowserContext

FAKE_LOGIN_COOKIE = {
    "domain": ".yandex.ru",
    "name": "fakelogin",
    "path": "/",
    "value": "",
}


def get_yandexuid_from_cookies(cookies: list[dict[str, str]]) -> str | None:
    for cookie in cookies:
        if cookie["name"] == "yandexuid":
            return cookie["value"]
    return None


def generate_secret_token(yandex_uid: str) -> str:
    days = int(time.time() // 86400)
    hhy = f"0:{yandex_uid}:{days}".encode()
    return f"y{md5(hhy, usedforsecurity=False).hexdigest()}"


def set_browser_params(
    api_client, context: BrowserContext, lang: str, fake_login: str | None = None
):
    cookies_list = get_cookies_list(api_client, fake_login)
    yandex_uid = get_yandexuid_from_cookies(cookies_list)
    context.add_cookies(cookies=cookies_list)
    if conf.is_dev:
        context.set_default_timeout(timeout=90_000)
    api_client.base_url = conf.yandex.url
    api_client.get(
        path=f"/portal/set/lang/?intl={lang}&sk={generate_secret_token(yandex_uid)}"
    )


def get_cookies_list(api_client, fake_login: str | None = None) -> list:
    cookies_list = api_client.cookies_list
    if fake_login:
        FAKE_LOGIN_COOKIE["value"] = fake_login
        cookies_list.append(FAKE_LOGIN_COOKIE)
    return cookies_list
