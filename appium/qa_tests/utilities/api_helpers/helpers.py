from data.services_config_data import NON_ENG_INT_SERVICES, XSOLLA_AUTH_SERVICES


def get_auth_cookies(driver, is_international_service=False) -> dict:
    """
    Метод достает из драйвера нужные куки файлы для авторизационных данных в API запросах.
    Аргумент is_international_service - True если сервис Playhop или подобные, False если Яндекс
    """
    if is_international_service and driver.games_service in NON_ENG_INT_SERVICES:
        # убрали yandexuid для портала
        cookies = {}
    else:
        yandex_uid = driver.get_cookie_value('yandexuid')
        cookies = {'yandexuid': yandex_uid}

    if is_international_service and driver.games_service in XSOLLA_AUTH_SERVICES:
        oauth_access_token = driver.get_cookie_value('oauth_access_token')
        oauth_refresh_token = driver.get_cookie_value('oauth_refresh_token')
        cookies.update(
            {
                'oauth_access_token': oauth_access_token,
                'oauth_refresh_token': oauth_refresh_token,
            }
        )
    else:
        session_id = driver.get_cookie_value('Session_id')
        session_id_2 = driver.get_cookie_value('sessionid2')
        cookies.update(
            {
                'Session_id': session_id,
                'sessionid2': session_id_2,
            }
        )
    return cookies
