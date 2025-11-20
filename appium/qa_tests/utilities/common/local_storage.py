import json
import time

import allure
from retry import retry
from selenium.common import WebDriverException

from locators.game_page_locators import GamePageElements, GamePageLocators
from pages.base_pages import BasePage


class LocalStorage:
    def __init__(self, driver):
        self.driver = driver

    def __len__(self):
        return self.driver.execute_script("return window.localStorage.length;")

    def items(self):
        return self.driver.execute_script(
            "var ls = window.localStorage, items = {}; "
            "for (var i = 0, k; i < ls.length; ++i) "
            "  items[k = ls.key(i)] = ls.getItem(k); "
            "return items; "
        )

    def keys(self):
        return self.driver.execute_script(
            "var ls = window.localStorage, keys = []; "
            "for (var i = 0; i < ls.length; ++i) "
            "  keys[i] = ls.key(i); "
            "return keys; "
        )

    def get(self, key):
        return self.driver.execute_script("return window.localStorage.getItem(arguments[0]);", key)

    def set(self, key, value):
        self.driver.execute_script("window.localStorage.setItem(arguments[0], arguments[1]);", key, value)

    def has(self, key):
        return key in self.keys()

    def remove(self, key):
        self.driver.execute_script("window.localStorage.removeItem(arguments[0]);", key)

    def clear(self):
        self.driver.execute_script("window.localStorage.clear();")

    @retry(ValueError, tries=15, delay=1, logger=None)
    def wait_for_key_to_appear(self, key_to_wait):
        value = self.get(key_to_wait)
        if value:
            return value
        else:
            raise ValueError(f'Значение для ключа "{key_to_wait}" не найдено в Local Storage за 15 секунд')

    def __getitem__(self, key):
        value = self.get(key)
        if value is None:
            raise KeyError(key)
        return value

    def __setitem__(self, key, value):
        self.set(key, value)

    def __contains__(self, key):
        return key in self.keys()

    def __iter__(self):
        return self.items().__iter__()

    def __repr__(self):
        return self.items().__str__()


@allure.step('Получение объекта yandexGames_notifications_data из local storage')
def get_yandex_games_notification_object(driver, retries=3):
    page = BasePage(driver)
    with allure.step('Переключение на фрейм игры и выполнение команды консоли ysdk.notifications.allow()'):
        page.switch_to_frame(GamePageElements.GAME_FRAME)
        driver.execute_script('ysdk.notifications.allow();')
    with allure.step('Переключение на основной фрейм и рефреш страницы'):
        driver.switch_to.default_content()
        driver.refresh()
        game_page = BasePage(driver)
        game_page.get_visible_element(GamePageLocators.HEADER, timeout=7)
        time.sleep(2)  # stabilizing wait to make sure game and its sdk are loaded
    with allure.step('Получение данных yandexGames_notifications_data из local storage'):
        ls = LocalStorage(driver)
        for attempt in range(1, retries + 1):
            try:
                ygn_str = ls.get('yandexGames_notifications_data')
                if ygn_str:
                    return json.loads(ygn_str)
                elif attempt == retries:
                    return None  # return None only on last try
            except WebDriverException as wde:
                if attempt == retries:
                    raise
                else:
                    retry_data = f'Ретрай {attempt} после ошибки: {wde}.'
                    allure.attach(retry_data, f'SW_retry_{attempt}', allure.attachment_type.TEXT)
                    time.sleep(attempt)
                    continue


@allure.step('Добавление куки force_lang')
def set_force_lang_cookie(driver, lang: str) -> dict | None:
    """
    Установка куки force_lang со значением lang. Влияет на используемый в интерфейсе язык локализации.
    Куки имеет приоритет ниже, чем query параметр "lang" - соответственно, будет использоваться язык из параметра,
    если присутствует.
    Метод нужен в том числе для простановки языка локализации перед открытием игры - параметр lang не пробрасывается
    в игру при открытии из каталога, из-за чего может открыться неверный перевод.
    :param driver: драйвер
    :param lang: строка с двухбуквенным обозначением требуемого языка (пример: 'en', 'ru', 'ar')
    :return: возвращает исходное значение куки force_lang, если оно было
    """
    # Параметр lang не пробрасывается в игру при открытии из каталога, из-за чего может открыться неверный перевод
    force_lang_cookie = driver.get_cookie('force_lang')
    driver.add_cookie({'name': 'force_lang', 'value': lang})
    return force_lang_cookie


@allure.step('Удаление/возвращение исходной куки force_lang')
def remove_force_lang_cookie(driver, default_cookie: dict = None):
    """
    Метод для удаления/возвращения исходного значения куки force_lang.
    Нужен на случай, чтобы ничего лишнего не ломать кастомным значением куки (такое дебажить потом сложнее)
    Есть возможность установить исходное значение куки force_lang, полученное из set_force_lang_cookie, если оно было.
    :param driver: драйвер
    :param default_cookie: словарь куки вида ``{'name':name,'value':value}``, по умолчанию None.
    Если присутствует, заменяет значение куки force_lang
    """
    if default_cookie:
        driver.add_cookie(default_cookie)
    else:
        driver.delete_cookie('force_lang')
