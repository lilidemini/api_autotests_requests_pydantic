import json
import time

import allure
import pytest
from retry import retry
from selenium.common.exceptions import (
    TimeoutException,
    JavascriptException,
    ElementClickInterceptedException,
    ElementNotInteractableException,
    StaleElementReferenceException,
)
from selenium.webdriver import ActionChains
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from typing import Callable

from locators.game_page_locators import GamePageElements
from locators.main_page_locators import MainPageLocators
from locators.twin_app_page_locators import TwinAppPageLocators
from locators.external_elements_locators import ExternalElementsLocators
from locators.left_menu_page_locators import LeftMenuPageLocators
from data.services_config_data import MAIN_SERVICES
from utilities.common.url_builder import normalize_url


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

    @retry(StaleElementReferenceException, tries=2, logger=None)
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
        except StaleElementReferenceException as e:
            e.msg = f'Элемент с локатором {locator[0]}: {locator[1]} не стал видимым после {timeout} с'
            e.stacktrace = None  # избавляемся от большого стектрейса
            raise e
        return element

    def get_present_elements(self, locator, timeout=5.0, parent_element=None):
        driver = parent_element if parent_element else self.driver

        try:
            return WebDriverWait(driver, timeout).until(EC.presence_of_all_elements_located(locator))
        except TimeoutException as te:
            te.msg = f'Элементы с локатором {locator[0]}: {locator[1]} не отображаются на странице'
            te.stacktrace = None  # избавляемся от большого стектрейса
            raise te

    def element_contains_text(self, locator, text, timeout=2.0, poll_frequency=0.5):
        try:
            return WebDriverWait(self.driver, timeout, poll_frequency).until(
                EC.text_to_be_present_in_element(locator, text)
            )
        except TimeoutException as te:
            te.msg = f'Элемент с локатором {locator[0]}: {locator[1]} не содержит текст: {text}'
            te.stacktrace = None  # избавляемся от большого стектрейса
            raise te

    def element_clickable(self, locator, timeout=4.0, parent_element: WebElement = None) -> WebElement:
        driver = parent_element if parent_element else self.driver
        try:
            return WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))
        except (TimeoutException, StaleElementReferenceException) as e:
            e.msg = f'Элемент с локатором {locator[0]}: {locator[1]} не кликабельный'
            e.stacktrace = None  # избавляемся от большого стектрейса
            raise e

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

    @allure.step('Найти элемент по локатору и кликнуть на него')
    def find_element_and_click(self, locator: tuple, timeout: int = 4, parent_element: WebElement = None):
        found_element = self.element_clickable(locator=locator, timeout=timeout, parent_element=parent_element)
        found_element.click()

    def has_vertical_scroll(self):
        """
        Сравнивает полную высоту страницы (scrollHeight) с высотой видимой области (clientHeight).
        Если scrollHeight больше clientHeight, значит контент выходит за пределы видимой области
        и присутствует вертикальный скролл.
        Возвращает:
        bool: True - если вертикальный скролл присутствует, False - если отсутствует.
        """
        return self.driver.execute_script("return document.body.scrollHeight>document.body.clientHeight;")

    def scroll_down(self):
        self.driver.execute_script('window.scrollTo(0, document.body.scrollHeight);')

    def scroll_screens(self, screens, timeout=2):
        i = 0
        for screen in range(screens):
            while i < timeout * 10:
                height = self.driver.execute_script('return document.body.scrollHeight')
                self.scroll_down()
                new_height = self.driver.execute_script('return document.body.scrollHeight')
                if height == new_height:
                    i += 1
                    time.sleep(0.1)
                else:
                    i = 0
                    break

    def slow_scroll_screens(self, screens=5, timeout=0.1):
        height = self.driver.get_window_size()['height']
        pixel_step = 100
        range_interval = int(screens * height / pixel_step)
        for _ in range(range_interval):
            self.driver.execute_script(f"window.scrollBy(0,{pixel_step})", "")
            time.sleep(timeout)

    @allure.step('Скролл вниз страницы')
    def scroll_to_bottom(self, timeout=2):
        return self.scroll_screens(10, timeout=timeout)

    @allure.step('Скролл вверх попапа')
    def scroll_up_in_scrollable_popup(self, popup_locator: tuple):
        scrollable_popup = self.get_visible_element(popup_locator)
        self.driver.execute_script(
            'arguments[0].scrollTop = 0',
            scrollable_popup,
        )

    def scroll_to_element(self, selector: str):
        try:
            self.driver.execute_script(f"document.querySelector('{selector}').scrollIntoView(true);")
        except JavascriptException:
            pytest.fail(f'Элемент с локатором {selector} не был найден на странице')

    def scroll_to_web_element(self, element: WebElement, align_to_top: bool = False):
        """Скролл к веб-элементу страницы"""
        if align_to_top:
            self.driver.execute_script('arguments[0].scrollIntoView();', element)
        else:
            self.driver.execute_script('arguments[0].scrollIntoView(false);', element)

    @allure.step('Скролл к веб-элементу по его локатору с предварительной проверкой видимости')
    def scroll_to_visible_web_element(self, locator: tuple, timeout: float = 5.0, align_to_top: bool = True):
        """
        Скролл к веб-элементу страницы с предварительной проверкой его видимости
        """
        needed_element = self.get_visible_element(locator=locator, timeout=timeout)
        self.scroll_to_web_element(element=needed_element, align_to_top=align_to_top)

    @retry((ElementClickInterceptedException, ElementNotInteractableException), tries=30)
    def scroll_to_click(self, element):
        try:
            height = self.driver.execute_script('return document.body.scrollHeight')
            self.driver.execute_script(f'window.scrollTo(0, {height + 30})')
            element.click()
        except (ElementClickInterceptedException, ElementNotInteractableException) as e:
            e.msg = 'Не получилось доскроллить и успешно кликнуть в элемент, проверить кликабельность или перекрытие'
            e.stacktrace = None  # избавляемся от большого стектрейса
            raise e

    def scroll_to_see(self, locator, retries=10):
        i = 0
        condition = self.driver.find_elements(*locator)

        while not condition and i < retries:
            i += 1
            self.scroll_down()
            condition = self.driver.find_elements(*locator)

        if i > retries:
            pytest.fail(f'Page not scrolled to {locator} in {retries} retries')

    def wait_element_disappear(self, locator, retries=5):
        for x in range(retries):
            try:
                self.element_invisible(locator, timeout=0.1)
            except TimeoutException:
                self.driver.refresh()
            else:
                return True
        raise TimeoutException(f'Element {locator} has not disappeared in {retries} retries', stacktrace=None)

    def hover_element(self, element):
        return ActionChains(self.driver).move_to_element(element).perform()

    @allure.step('Открываем sidebar наведением курсора')
    def open_sidebar(self):
        """Находит sidebar и наводит на него курсор"""
        sidebar = self.get_visible_element(LeftMenuPageLocators.LEFT_MENU)
        self.hover_element(sidebar)
        return sidebar

    def open_sidebar_if_needed(self):
        """Открывает сайдбар если это необходимо (используется для FEATURETOGGLES-25321)"""
        if self.driver.games_service in MAIN_SERVICES and not self.driver.is_mobile:
            self.open_sidebar()

    def click_element_offset(self, element, x_offset=0, y_offset=0):
        ActionChains(self.driver).reset_actions()
        total_x_offset = element.location['x'] + x_offset
        total_y_offset = element.location['y'] + y_offset
        return ActionChains(self.driver).move_by_offset(total_x_offset, total_y_offset).click().perform()

    def click_through_action_with_offset_by_locator(self, locator: tuple, x_offset=50, y_offset=11):
        element = self.element_clickable(locator, timeout=15)
        return (
            ActionChains(self.driver)
            .move_to_element_with_offset(element, xoffset=x_offset, yoffset=y_offset)
            .click()
            .perform()
        )

    def click_through(self, element):
        return self.driver.execute_script('arguments[0].click();', element)

    def click_center(self, element):
        x = int(element.location['x'])
        y = int(element.location['y'])
        width = int(element.size['width'])
        height = int(element.size['height'])

        action = ActionChains(self.driver)
        action.move_by_offset(0, 0)
        action.perform()
        action.move_by_offset(x + width / 2, y + height / 2)
        action.click()

        return action.perform()

    @retry(
        (ElementClickInterceptedException, StaleElementReferenceException, ElementNotInteractableException),
        tries=5,
        delay=2,
    )
    def click_retry(self, locator: tuple[str, str], parent_element: WebElement = None, timeout: float = 4.0) -> None:
        element = self.element_clickable(locator, parent_element=parent_element, timeout=timeout)
        element.click()

    def click_through_action(self, element):
        """Clicks through any interlaying objects"""
        return ActionChains(self.driver).move_to_element(element).click().perform()

    def check_app_context(self, check_locator, timeout=1):
        frame_locator = None
        for i in range(3):
            try:
                self.get_present_element(check_locator, timeout)
                break
            except TimeoutException:
                if i == 0:
                    # frame_flex = driver.find_elements(*TwinAppPageLocators.FLEX_FRAME)
                    if self.driver.find_elements(*TwinAppPageLocators.FLEX_FRAME):
                        self.switch_to_frame(TwinAppPageLocators.FLEX_FRAME)
                        frame_locator = TwinAppPageLocators.FLEX_FRAME
                    continue
                elif i == 1:
                    if self.driver.find_elements(*GamePageElements.GAME_FRAME):
                        self.switch_to_frame(GamePageElements.GAME_FRAME)
                        frame_locator = GamePageElements.GAME_FRAME
                    continue
                else:
                    self.driver.switch_to.default_content()
                    frame_locator = None
                    continue
        return frame_locator

    def get_current_windows(self):
        return self.driver.window_handles

    def new_window_opened(self, previous_window_handles, timeout=1.0):
        if WebDriverWait(self.driver, timeout).until(EC.new_window_is_opened(previous_window_handles)):
            return True
        else:
            raise TimeoutException(msg='New window was not opened!', stacktrace=None)

    def number_of_windows_to_be(self, num=1, timeout=10):
        try:
            WebDriverWait(self.driver, timeout=timeout).until(EC.number_of_windows_to_be(num))
        except TimeoutException as te:
            te.msg = (f'Количество вкладок должно быть {num}, а сейчас {len(self.driver.window_handles)}!',)
            te.stacktrace = None
            raise te

    def go_to_new_window(self, previous_window_handles, timeout=1.0):
        if self.new_window_opened(previous_window_handles, timeout):
            window = [x for x in self.driver.window_handles if x not in previous_window_handles]
            self.switch_to_specific_window(*window)

    def get_window_name(self):
        return self.driver.execute_script('return window.document.title')

    def switch_to_window(self, index):
        return self.driver.switch_to.window(self.driver.window_handles[index])

    def switch_to_specific_window(self, window):
        return self.driver.switch_to.window(window)

    def switch_to_frame(self, selector, from_default=False):
        try:
            if from_default:
                self.driver.switch_to.default_content()
            WebDriverWait(self.driver, 30).until(EC.frame_to_be_available_and_switch_to_it(selector))
        except TimeoutException as te:
            te.msg = f'Фрейм с локатором {selector[0]}: {selector[1]} не доступен'
            te.stacktrace = None  # избавляемся от большого стектрейса
            raise te

    @allure.step('Открываем новую пустую вкладку и переключаемся на нее')
    def open_and_switch_to_empty_window(self):
        """Метод, который открывает новую вкладку в браузере и переключается на нее"""
        self.driver.execute_script("window.open('','_blank');")
        time.sleep(0.5)

    def get_all_element_attributes(self, element):
        attrs = self.driver.execute_script(
            '''var items = {}; for (index = 0; index < arguments[0].attributes.length; ++index)
            { items[arguments[0].attributes[index].name] = arguments[0].attributes[index].value }; return items;''',
            element,
        )
        return attrs

    @allure.step('Проверка наличия {url} в урле')
    def wait_string_in_url(self, url, timeout=1.0):
        try:
            return WebDriverWait(self.driver, timeout).until(EC.url_contains(url))
        except TimeoutException as te:
            te.msg += f'URL не содержит ожидаемой строки "{url}", получили: "{self.driver.current_url}"'
            raise te

    def wait_url_does_not_include(self, part, timeout=2.0):
        class url_does_not_include(object):
            """An expectation for checking the current url.
            returns True if part is not present in url"""

            def __init__(self, part):
                self.part = part

            def __call__(self, driver):
                return self.part not in driver.current_url

        try:
            return WebDriverWait(self.driver, timeout).until(url_does_not_include(part))
        except TimeoutException as te:
            te.msg += f"URL still contains: {part}"
            raise te

    @staticmethod
    def _normalized_url_to_be(expected_url: str) -> Callable:
        """Метод для сравнения нормализованных URL (ожидаемого и driver.current_url) для одинакового энкодинга символов"""

        def _predicate(driver):
            normalized_expected = normalize_url(expected_url)
            normalized_current = normalize_url(driver.current_url)
            return normalized_expected == normalized_current

        return _predicate

    def wait_url_equal_expected(self, url, timeout=1.0):
        try:
            return WebDriverWait(self.driver, timeout).until(self._normalized_url_to_be(url))
        except TimeoutException as te:
            te.msg += f'Ожидали увидеть URL: {url}, но получили {self.driver.current_url}'
            raise te

    def wait_for_staleness(self, element: WebElement, timeout: float = 10.0):
        """
        Ожидание, что элемент более не является частью DOM (stale). Это происходит, когда сохраненный объект
        веб-элемента имеет неактуальное состояние, т.е. страница, часть страницы или сам элемент обновились. Ожидание
        помогает стабильнее производить подобные манипуляции (сохранить элемент, произвести действие,
        ожидать staleness).
        """
        try:
            return WebDriverWait(self.driver, timeout=timeout).until(EC.staleness_of(element))
        except TimeoutException as te:
            te.msg += 'Не дождались изменения состояния элемента/страницы'
            raise te

    def soft_check_element(self, soft_assert, locator, message):
        """Универсальный метод для проверки наличия элемента на странице с помощью soft assert."""
        soft_assert.assert_true(self.is_element_present(locator), message)

    def soft_check_element_visible(self, soft_assert, locator, message):
        """Универсальный метод для проверки видимости элемента на странице с помощью soft assert."""
        soft_assert.assert_true(self.is_element_visible(locator), message)

    def hide_element_from_page(self, locator: tuple):
        """Скрываем элемент со страницы (например, для визуальных тестов)"""
        element = self.get_present_element(locator)
        self.driver.execute_script("arguments[0].style.display='none';", element)

    @allure.step('Получение значения мета-тега og:image')
    def get_seo_meta_og_image(self) -> str:
        image = self.get_present_element(MainPageLocators.SEO_META_OG_IMAGE_ELEMENT).get_attribute('content')
        assert image, 'Значение meta image не должно быть пустым'
        return image

    def get_alternate_url_lang_pairs(self) -> dict[str, str]:
        from utilities.common.utils import error_with_attach  # Избегание циклического импорта

        alternate = self.get_present_elements(MainPageLocators.ALTERNATE)
        alternate_url_lang_pairs = {}
        errors = []
        for x in alternate:
            if x.get_attribute('hreflang') in alternate_url_lang_pairs:
                errors.append((x.get_attribute('hreflang'), x.get_attribute('href')))
            else:
                alternate_url_lang_pairs[x.get_attribute('hreflang')] = x.get_attribute('href')
        assert not errors, error_with_attach('Найдено дублирование пар альтернативных ссылок-значений!', errors)
        return alternate_url_lang_pairs

    @allure.step('Парсинг структуры микроразметки')
    def parse_json_ld_schema(self):
        """Метод находит в верстке страницы микроразметку и возвращает её в формате списка (состоящий из элементов
        микроразметки, куда могут входить и другие списки и словами)"""

        locator = ExternalElementsLocators.LD_JSON
        elements = self.driver.find_elements(*locator)

        schema_objects_list = []
        for element in elements:
            json_content = element.get_attribute('innerHTML').strip()
            try:
                data = json.loads(json_content)
                schema_objects_list.extend(data)
            except json.JSONDecodeError as json_err:
                raise json_err

        return schema_objects_list

    def wait_for_complete_page_load(self, timeout=15.0):
        """
        Метод ожидания полной загрузки страницы через проверку document.readyState == 'complete'.
        По умолчанию, pageLoadStrategy в проекте ожидает значение 'interactive', которое не означает полную загрузку страницы.
        Это значит, например, что некоторые js скрипты могут еще не быть загружены и страница не полностью готова к взаимодействию.
        Не гарантируется срабатывание для всех сценариев.
        """
        try:
            return WebDriverWait(self.driver, timeout=timeout).until(
                lambda d: d.execute_script('return document.readyState') == 'complete'
            )  # ожидание загрузки js скриптов
        except TimeoutException as te:
            te.msg = f'Не дождались полной загрузки js скриптов в браузере за {timeout} сек'
            te.stacktrace = None  # избавляемся от большого стектрейса
            raise te

    @allure.step('Проверка lang атрибута в html страницы')
    def check_current_html_language(self, expected_lang_code: str):
        root_element = self.get_visible_element(MainPageLocators.HTML_ELEMENT)
        lang_attr = root_element.get_attribute('lang')
        assert (
            expected_lang_code == lang_attr
        ), f'Атрибут lang страницы должен быть "{expected_lang_code}", фактически "{lang_attr}"'

    @allure.step('Проверяем видимость стрелки {arrow} и скроллим карусель, пока стрелка не исчезнет')
    def click_arrow_carousel(self, locator, arrow):
        from utilities.common.utils import insert_data_into_locator

        arrow_locator = insert_data_into_locator(locator, arrow)
        arrow_web_element = self.get_visible_element(arrow_locator)
        while self.is_element_visible(arrow_locator):
            self.click_through(arrow_web_element)  # для стабилизации клика
            time.sleep(1)  # Ожидание загрузки элемента, нужно для стабилизации

    @allure.step('Ожидание загрузки баланса')
    @retry(TimeoutException, tries=60, delay=1, logger=None)
    def wait_balance_loaded(self):
        self.get_visible_element(ExternalElementsLocators.PORTAL_CURRENCY, timeout=1)
        self.element_invisible(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_SPINNER, timeout=15)

    @allure.step('Получение значения баланса')
    def get_balance_value(self) -> int:
        balance = self.get_visible_element(ExternalElementsLocators.BALANCE_REFILL_HEADER_CURRENCY_AMOUNT)
        balance = balance.text.strip()
        if not balance.isdigit():
            raise TimeoutException('Баланс не отобразился!')
        return int(balance)
