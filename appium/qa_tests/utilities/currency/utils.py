import random
import re

import allure

from data.services_config_data import XSOLLA_AUTH_SERVICES, ServiceNames
from locators.disabling_ads_tariffs_locators import AdvDisablingTariffsLocators
from utilities.api_helpers.admin_autotests_handlers import AdminAutotestsAPIHelper
from pages.currency.disabling_ads_tariffs_dialog_pages import DisablingAdsTariffsDialog
from data.page_elements import TOP_UP_BALANCE_NON_EMPTY_TEXT, PRICE_FOR_TEXT, PAY_BUTTON_TEXT, PAY_BUTTON_INAPP_TEXT


@allure.step('Подготовка текста шапки для значения {price_value} и языка {lang}')
def prepare_refill_header_text(driver, lang, price_value, portal_currency_value=None, currency='RUB'):
    """
    Вспомогательный метод, подготавливающий текст шапки окна пополнения.
    :param driver
    :param lang:
    :param price_value: цена (реальные деньги: рубли, евро)
    :param portal_currency_value: приобретаемое количество портальной валюты (Яны, Хопы, Коины)
    :param currency: по умолчанию рубль (RUB), но можно использовать и международные (например, евро)
    """
    total_price = get_total_price_from_header_using_script(driver, lang, price_value, currency)
    portal_currency_header_text = prepare_portal_currency_for_refill_header_text(price_value, portal_currency_value)

    return TOP_UP_BALANCE_NON_EMPTY_TEXT[lang].format(portal_currency_header_text, total_price)


def get_total_price_from_header_using_script(driver, lang, price_value, currency='RUB'):
    """
    Небольшая утилита, подготавливающая значения количества валюты и стоимости (разделители в количестве портальной
    валюты и стоимости покупки). Ниже приведены примеры по диапазонам цен на разных локалях:
    Сумма до 1000 рублей: ru: 999 ₽ | en: ₽999 | de: 999 ₽ | es: 999 ₽
    Сумма от 1000 до 10000 рублей: ru: 2 000 ₽ | en: ₽2,000 | de: 2.000 ₽ | es: 2000 ₽
    Сумма от 10000 рублей: ru: 12 500 ₽ | en: ₽12,500 | de: 12.500 ₽ | es: 12.500 ₽
    """
    currency_settings = {
        'currency': currency,
        'maximumFractionDigits': 2,
        'minimumFractionDigits': 0,
        'style': 'currency',
        'currencyDisplay': 'narrowSymbol',
    }
    currency_script = 'return (new Intl.NumberFormat("{}", {})).format({});'

    script_to_execute = currency_script.format(lang, currency_settings, price_value)
    return driver.execute_script(script_to_execute).replace(u'\xa0', ' ')


def prepare_portal_currency_for_refill_header_text(price_value, portal_currency_value):
    """
    Метод, подготавливающий количество портальной валюты в шапке окна пополнения как строка.
    Для облегчения метода prepare_refill_header_text переменная portal_currency_value по умолчанию None (в таком случае
    мы принимаем ее равной price_value - случай ввода в кастомном блоке).
    В случае пакетов И/ИЛИ международной валюты этот параметр обязателен, поскольку сумма в пакетах всегда отличается, а
    в международном окне пополнения реальная валюта (Евро, доллары) не будут совпадать с количеством портальной валюты.
    """
    if not portal_currency_value:
        portal_currency_value = price_value
    str_portal_currency_value = str(portal_currency_value)
    # Если количество портальной валюты пятизначное, то ставим пробел между сотнями и тысячами
    if len(str_portal_currency_value) > 4:
        str_portal_currency_value = str_portal_currency_value[:-3] + ' ' + str_portal_currency_value[-3:]
    return str_portal_currency_value


@allure.step('Получение цены в формате (стоимость, валюта)')
def get_price_value_and_currency(price, lang):
    """
    Универсальный обработчик цены. Входным параметром может быть цена из пакета, заголовка шапки или
    платежного окна (trust/xsolla). Алгоритм преобразования цены:
    1. Убираем for (актуально для пакетов)
    2. Убираем символ валюты (но запоминаем как переменную и возвращаем как результат функции)
    3. Убираем разделитель между сотнями и тысячами (пробел, точка, запятая).
    4. Преобразовываем строку в число.
    5. Возвращаем кортеж в формате (значение, валюта). Например, для строки 'for 1,23 €' результатом будет (1.23, '€').
    """
    price_without_for = (
        price.replace(PRICE_FOR_TEXT[lang], '')
        .replace(PAY_BUTTON_TEXT[lang], '')
        .replace(PAY_BUTTON_INAPP_TEXT[lang], '')
    )
    price_currency = get_currency_from_string(price_without_for)
    price_without_currency = remove_currency_from_price(price_without_for, price_currency)
    price_without_int_separator = remove_separator_between_hundreds_and_thousands(price_without_currency)
    final_price = prepare_price_based_on_presence_of_decimal(price_without_int_separator)
    return final_price, price_currency


def get_currency_from_string(price: str):
    """
    Первый этап подготовки цены. Цена состоит из цифр, разделителя и валюты. Ищем все, что не цифра, точка или запятая.
    Далее методом strip убираем пробелы, оставляя только валюту.
    """
    return ''.join(char for char in price if not (char.isdigit() or char in ',.')).strip()


def remove_currency_from_price(price: str, price_currency: str):
    """
    Второй этап: убираем валюту из цены, а также пробелы (слева и справа).
    """
    return price.replace(price_currency, '').strip()


def remove_separator_between_hundreds_and_thousands(price: str):
    """
    Третий этап: метод для удаления разделителя между сотнями и тысячами.
    Пример price: ru: 12 500 | en: 12,500 | de: 12.500
    Пример return: 12500
    Как работает регулярка: разделитель может быть пробелом, точкой или запятой. Особенность: после разделителя должны
    быть 3 цифры. Регулярка ищет такое вхождение и убирает разделитель.
    """
    return re.sub(r'[., ](?=.{3})', '', price)


def prepare_price_based_on_presence_of_decimal(price: str):
    """
    Заключительный этап: если цена не содержит десятичную составляющую, то отдаем цену как целочисленную.
    """
    price_with_correct_decimal_separator = price.replace(',', '.')
    price_as_num = float(price_with_correct_decimal_separator)
    return int(price_as_num) if int(price_as_num) == price_as_num else price_as_num


@allure.step('Проверка, что цены совпадают в шапке, платежном окне и пакете')
def check_prices_are_equal(header_price, payment_price, purchase_price=None):
    """
    Метод для сравнения цен в шапке, в Trust/Xsolla и кастомном поле/пакете.
    Последний (purchase_price) по умолчанию None из-за международных валют (10 Янов != 10 евро)
    На вход необходимо подавать число (int / float).
    """
    assert (
        header_price == payment_price
    ), f'Стоимость покупки в шапке и фрейме платежа не совпадают: цена в шапке: {header_price}, цена во фрейме платежа {payment_price}'
    if purchase_price:
        assert (
            purchase_price == payment_price
        ), f'Стоимости покупки в пакете и фрейме платежа не совпадают: цена в пакете/поле для ввода: {purchase_price}, цена во фрейме платежа {payment_price}'


@allure.step('Проверка, что валюты совпадают в шапке, платежном окне и пакете')
def check_currencies_are_equal(header_currency, payment_currency, purchase_currency=None, currency='€'):
    """
    Метод для сравнения валюты в шапке, в Trust/Xsolla и кастомном поле/пакете. На вход нужно передать символ валюты
    ("€" / "₽").
    - header_currency: символ валюты из шапки окна пополнения
    - payment_currency: символ валюты из Xsolla/Trust
    - purchase_currency: символ валюты из пакета
    """
    currencies = [header_currency, payment_currency]
    error_text = f'Ошибка: ожидали везде увидеть "{currency}". Получили в шапке "{header_currency}", в окне платежа "{payment_currency}"'
    if purchase_currency:
        currencies.append(purchase_currency)
        error_text += f', в пакете "{purchase_currency}"'

    assert currencies == [currency] * len(currencies), error_text


@allure.step('Пропускаем выбор тарифов отключения рекламы')
def skip_disable_adv_tariffs_choice(driver):
    disabling_adv_tariffs = DisablingAdsTariffsDialog(driver)
    disabling_adv_tariffs.click_continue_button()
    disabling_adv_tariffs.element_invisible(AdvDisablingTariffsLocators.POPUP_ALREADY_OPEN, 6)


def change_user_balance(
    driver,
    config,
    is_login: bool = True,
    yandex_login: str = None,
    xsolla_email: str = None,
    yango_login: str = None,
    currency_amount: int = None,
    pure_bonus_balance: int = 0,
    currency_code: str = 'RUB',
):
    """
    Изменение количества портальной валюты. Работает как для авторизованного пользователя (необходимо использовать
    login или xsolla_id), так и для неавторизованного (через куку igames).
    Дока: https://a.yandex-team.ru/arcadia/games/admin/docs/autotests.md#/autotests/apps (ручка /autotests/yans)
    :param driver:
    :param config:
    :param is_login: по умолчанию True
    :param yandex_login: для сервиса Яндекс Игры (необходимо передать логин, например, games.autotests)
    :param xsolla_email: для Xsolla-сервисов (необходимо передать электронную почту пользователя, например, playhop.autotests@ya.ru)
    :param currency_amount: количество Янов / Хопов / Коинов (можно не передавать, тогда будет выставленное рандомное значение в диапазоне от 50 до 100)
    :param pure_bonus_balance: количество бонусных Янов / Коинов / Хопов
    :param currency_code: код валюты, по умолчанию RUB
    :return:
    """
    assert (
        yandex_login is not None or xsolla_email is not None or is_login is False
    ), 'Для использования метода нужно передать логин сервиса Яндекс, электронную почту для авторизации в xsolla или установить параметр is_login в False для неавторизованного пользователя'
    currency_amount = random.randint(50, 100) if currency_amount is None else currency_amount
    if is_login:
        # Для авторизованных пользователей используем login (Яндекс) или xsolla_id (Xsolla)
        if driver.games_service in XSOLLA_AUTH_SERVICES:
            # Для xsolla-доменов необходимо обязательно передавать xsolla_id.
            xsolla_id, login, igames = xsolla_email, None, None
        elif driver.games_service == ServiceNames.YANGO:
            xsolla_id, login, igames = None, yango_login, None
        else:
            # Для паспортных аккаунтов необходимо обязательно передавать логин пользователя.
            xsolla_id, login, igames = None, yandex_login, None
    else:
        # Для неавторизованных пользователей используем куку igames
        igames_cookie = driver.get_cookie_value('igames')
        xsolla_id, login, igames = None, None, igames_cookie
    AdminAutotestsAPIHelper(config=config).patch_yans_amount(
        real_balance=currency_amount,
        login=login,
        igames=igames,
        pure_bonus_balance=pure_bonus_balance,
        xsolla_id=xsolla_id,
        currency=currency_code,
    )
    driver.refresh()  # refresh необходим, чтобы подтянулись изменения


def get_expected_currency_sign(country_code: str) -> dict:
    """Возвращает символ или код валюты для заданного кода страны."""
    currency_data = {'225': {'symbol': '₽', 'code': 'RUB'}, '84': {'symbol': '$', 'code': 'USD'}}
    return currency_data[country_code]
