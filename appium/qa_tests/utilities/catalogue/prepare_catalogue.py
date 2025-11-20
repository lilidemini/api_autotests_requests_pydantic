import json
import random
from datetime import datetime

import allure

from data.accounts.games_account_data import YNDX_ACCOUNTS_FOR_CURRENCY
from data.accounts.igames_cookies import RU_IGAMES_COOKIES
from data.accounts.playhop_account_data import XSOLLA_ACCOUNTS_FOR_CURRENCY
from utilities.login.login_user import login_user
from utilities.common.local_storage import LocalStorage


@allure.step('Пропуск рекламы')
def skip_no_ads(driver):
    ls = LocalStorage(driver)
    now = str(datetime.now().isoformat()[:-3] + 'Z')
    ls.set('yandexGames_noAds_lastShowTime', now)


@allure.step('Перезапись cookie')
def override_igames_new_cookie(driver, lang, cookie, is_int_service=False):
    if is_int_service:
        domain = f'.{driver.games_service}.{driver.service_config.main_international_tld}'
        path = '/'
    else:
        path = '/games'
        if 'ya.ru' in driver.current_url:
            domain = '.ya.ru' if 'ru' in lang else '.ya.com'
        else:
            domain = '.yandex.ru' if 'ru' in lang else '.yandex.com'
    driver.add_cookie(
        {
            'domain': domain,
            'expiry': 32503680002,
            'httpOnly': True,
            'name': 'igames',
            'path': path,
            'sameSite': 'None',
            'secure': True,
            'value': cookie,
        }
    )


@allure.step('Скрытие попапа выноса ярлыка')
def hide_shortcut_popup(driver):
    now = datetime.now().strftime('%Y-%m-%dT%H:%M:%S.000Z')
    ls = LocalStorage(driver)
    disable_shortcut_data = {
        'popupShowCount': 1,
        'popupShowDate': now,
        'installationDate': now,
        'installationCount': 1,
        'userGestureInstallationCount': 1,
        'userGestureInstallationDate': now,
    }
    ls.set('yandexGames_catalog_shortcut_prompt_popup_data', json.dumps(disable_shortcut_data))
    driver.refresh()


def prepare_user_for_currency(driver, config, lang: str, is_login: bool, use_igames_cookie: bool = False) -> None:
    """
    Метод для открытия сервиса подготовленым пользователем для проверки currency/окна пополнения баланса.
    Открывает рандомный аккаунт залогина или же пользователя с рандомным предподготовленным значением igames_cookie.

    ! Метод обязательно нужно использовать в тестах на открытие currency/окна пополнения баланса
    (чтобы избегать rate limiter ошибки от использования одного юзера),

    igames кука определяет параметры пользователя, нужные для валют (страна, валюта, почта). По умолчанию это RU/RUB.
    NB: для незалогина без igames куки будет требоваться ввод электронной почты
    """
    with allure.step('Открытие страницы каталога'):
        driver.get(config.start_url(lang))
    if is_login:
        login_list = XSOLLA_ACCOUNTS_FOR_CURRENCY if driver.is_int_service else YNDX_ACCOUNTS_FOR_CURRENCY
        random_account = random.choice(login_list)
        login_user(driver, lang=lang, yandex_account=random_account, xsolla_account=random_account)
    elif use_igames_cookie:
        random_igames = random.choice(RU_IGAMES_COOKIES)
        override_igames_new_cookie(driver, lang, is_int_service=driver.is_int_service, cookie=random_igames)
