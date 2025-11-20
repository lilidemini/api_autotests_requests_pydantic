"""В этом модуле будут описаны все методы, используемые в автотестах admitad cookies"""

import allure
from datetime import datetime
from data.admitad import (
    PARTNER_COOKIE,
    TEST_PARTNER_UID,
    AFFILIATE_SOURCE_COOKIE,
    AFFILIATE_SOURCE_COOKIE_VALUE,
    AFFILIATE_PUBLISHER_COOKIE,
    AFFILIATE_PUBLISHER_COOKIE_VALUE,
)


@allure.step('Проверка установки адмитад-куки')
def is_partner_cookie_set(driver):
    try:
        return driver.get_cookie_value(PARTNER_COOKIE) == TEST_PARTNER_UID
    except ValueError:
        return False


@allure.step('Проверка установки affiliate cookie source')
def is_affiliate_source_cookie_set(driver):
    try:
        return driver.get_cookie_value(AFFILIATE_SOURCE_COOKIE) == AFFILIATE_SOURCE_COOKIE_VALUE
    except ValueError:
        return False


@allure.step('Проверка установки affiliate publisher куки')
def is_affiliate_publisher_cookie_set(driver):
    try:
        return driver.get_cookie_value(AFFILIATE_PUBLISHER_COOKIE) == AFFILIATE_PUBLISHER_COOKIE_VALUE
    except ValueError:
        return False


@allure.step('Получение значения адмитад-куки')
def get_admitad_cookie_value(driver):
    try:
        return driver.get_cookie_value(PARTNER_COOKIE)
    except ValueError:
        return None


@allure.step('Получение даты истечения куки')
def get_cookie_expiry(driver, cookie_name):
    """Метод получает дату истечения куки из cookies браузера"""
    try:
        return driver.get_cookie_value(cookie_name=cookie_name, field_name='expiry')
    except ValueError:
        return None


@allure.step('Проверка идентичности ожидаемого и полученного значений кук')
def check_admitad_cookie_value_is_equal(driver, cookie_value):
    assert (
        get_admitad_cookie_value(driver) == cookie_value
    ), 'Значение адмитад-куки поменялось, нужно проверить кейс вручную'


@allure.step('Подсчет количества оставшихся дней времени жизни куки')
def calculate_expiry_days(driver, cookie_name):
    """Метод считает время жизни куки в днях"""
    cookie_expiry_ts = get_cookie_expiry(driver, cookie_name)
    current_date = datetime.now()  # Получаем текущее время вида 2024-08-27 19:44:55.030370
    expire_date = datetime.fromtimestamp(cookie_expiry_ts)  # Конвертируем timestamp в вид 2024-08-27 19:44:55.030370
    cookie_expiry_days_left = round(
        (expire_date - current_date).total_seconds() / (24 * 3600)
    )  # Округляем полученное число в большую сторону. Это нужно для того, чтобы нивелировать эффект проходящих
    # миллисекунд между шагами автотеста
    return cookie_expiry_days_left
