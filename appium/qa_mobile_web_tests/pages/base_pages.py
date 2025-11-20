import allure
import pytest
from selenium.common.exceptions import (
    TimeoutException,
)
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class BasePage:
    def __init__(self, driver, locator=None):
        self.driver = driver
        self.locator = locator

    """
    Базовый объект, от которого наследуются все классы страниц и объектов.
    """

    def is_element_present(self, locator, timeout=5.0, parent_element=None):
        """
        Проверка, что элемент с локатором присутствует в DOM.
        Поиск элемента также возможен внутри веб-элемента parent_element.
        Возвращает True или False (можно использовать для проверок с soft-assert'ами).
        """
        driver = parent_element if parent_element else self.driver
        try:
            WebDriverWait(driver, timeout).until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def are_elements_present(self, locator, timeout=5.0, parent_element=None):
        """
        Проверка, что элементы с локатором присутствует в DOM.
        Поиск элемента также возможен внутри веб-элемента parent_element.
        Возвращает True или False (можно использовать для проверок с soft-assert'ами).
        """
        driver = parent_element if parent_element else self.driver
        try:
            WebDriverWait(driver, timeout).until(EC.presence_of_all_elements_located(locator))
            return True
        except TimeoutException:
            return False

    def is_element_visible(self, locator, timeout=5.0, parent_element=None):
        """
        Проверка, что элемент с локатором видим на странице.
        Поиск элемента также возможен внутри веб-элемента parent_element.
        Возвращает True или False (можно использовать для проверок с soft-assert'ами).
        """
        driver = parent_element if parent_element else self.driver
        try:
            WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def are_elements_visible(self, locator, timeout=5.0, parent_element=None):
        """
        Проверка, что элементы с локатором видимы на странице.
        Поиск элемента также возможен внутри веб-элемента parent_element.
        Возвращает True или False (можно использовать для проверок с soft-assert'ами).
        """
        driver = parent_element if parent_element else self.driver

        try:
            WebDriverWait(driver, timeout).until(EC.visibility_of_all_elements_located(locator))
            return True
        except TimeoutException:
            return False

    def get_present_element(
        self, locator: tuple, timeout: float = 5.0, parent_element: WebElement = None
    ) -> WebElement:
        driver = parent_element if parent_element else self.driver
        try:
            return WebDriverWait(driver, timeout).until(EC.presence_of_element_located(locator))
        except TimeoutException as te:
            te.msg = (
                f'Элемент с локатором "{locator[0]}: {locator[1]}" отсутствует в DOM после {timeout} секунд ожидания'
            )
            te.stacktrace = None  # избавляемся от большого стектрейса
            raise te

    def get_visible_elements(self, locator, timeout=5.0, parent_element=None):
        """
        Проверка, что элементы с локатором видимы на странице.
        Поиск элемента также возможен внутри веб-элемента parent_element.
        """
        driver = parent_element if parent_element else self.driver

        try:
            return WebDriverWait(driver, timeout).until(EC.visibility_of_all_elements_located(locator))
        except TimeoutException as te:
            te.msg = f'Элементы с локатором {locator[0]}: {locator[1]} не стали видимы после {timeout} с'
            te.stacktrace = None  # избавляемся от большого стектрейса
            raise te

    """Базовые методы по работе со страницей или объектом страницы"""

    def wait_element_not_to_appear(self, locator, check_time=2):
        if self.is_element_present(locator, check_time):
            pytest.fail(f'Ожидали отсутствие элемента {locator}, но он отображается в DOM')

    def get_visible_element(
        self, locator: tuple, timeout: float = 5.0, parent_element: WebElement = None
    ) -> WebElement:
        """
        Checks that element by locator is present on the DOM of a page and visible.
        Returns web element when visible.
        """
        driver = parent_element if parent_element else self.driver
        element = self.get_present_element(locator, timeout, parent_element=parent_element)
        try:
            WebDriverWait(driver, timeout).until(EC.visibility_of(element))
        except TimeoutException:
            assert (
                element.is_displayed()
            ), f'Элемент с локатором "{locator[0]}: {locator[1]}" не стал видимым даже после {timeout} секунд ожидания'
        return element

    def get_present_elements(self, locator, timeout=5.0, parent_element=None):
        driver = parent_element if parent_element else self.driver

        try:
            return WebDriverWait(driver, timeout).until(EC.presence_of_all_elements_located(locator))
        except TimeoutException as te:
            te.msg = f'Элементы с локатором {locator[0]}: {locator[1]} не отображаются на странице'
            te.stacktrace = None  # избавляемся от большого стектрейса
            raise te

    def element_contains_text(self, locator, text, timeout=2.0):
        try:
            return WebDriverWait(self.driver, timeout).until(EC.text_to_be_present_in_element(locator, text))
        except TimeoutException as te:
            te.msg = f'Элемент с локатором {locator[0]}: {locator[1]} не содержит текст: {text}'
            te.stacktrace = None  # избавляемся от большого стектрейса
            pytest.fail(te.msg)

    def element_clickable(self, locator, timeout=4.0, parent_element: WebElement = None) -> WebElement:
        driver = parent_element if parent_element else self.driver
        try:
            return WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))
        except TimeoutException as te:
            te.msg = f'Элемент с локатором {locator[0]}: {locator[1]} не кликабельный'
            te.stacktrace = None  # избавляемся от большого стектрейса
            raise te

    def element_invisible(self, locator, timeout=4.0, parent_element=None):
        driver = parent_element if parent_element else self.driver
        try:
            return WebDriverWait(driver, timeout).until(EC.invisibility_of_element_located(locator))
        except TimeoutException as te:
            te.msg = f'Элементы с локатором {locator[0]}: {locator[1]} продолжают отображаться на странице'
            te.stacktrace = None  # избавляемся от большого стектрейса
            raise te
        except AttributeError as e:
            if str(e) == "'NoneType' object has no attribute 'is_displayed'":
                print('GAMESAUTOMATION-752: Баг драйвера. Вернул None вместо NoSuchElementException.')
            else:
                raise e


    def scroll_down(self):
        self.driver.execute_script('window.scrollTo(0, document.body.scrollHeight);')

    def switch_to_window(self, index):
        return self.driver.switch_to.window(self.driver.window_handles[index])
