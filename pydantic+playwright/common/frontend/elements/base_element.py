import typing

from typing import Union

from common.common.waiters import wait_for
from common.frontend.pages.base_page import BasePage
from playwright import sync_api


class BaseElement:
    def __init__(self, selector: str, parent: Union[BasePage, "BaseElement"]) -> None:
        self.parent = parent
        self.selector = selector
        if isinstance(parent, BasePage):
            self.locator = self.parent.page.locator(selector=self.selector)
        else:
            self.locator = parent.locator.locator(self.selector)

    def format_selector(self, **kwargs):
        _type = type(self)
        return _type(self.selector.format(**kwargs), self.parent)

    def click(self):
        self.locator.click()

    def fill(self, value):
        self.locator.fill(value)

    def fill_formatted(self, field, value):
        self.format_selector(text=field).fill(value)

    def all(self):
        return self.locator.all()

    def is_visible(self, timeout: float | None = None):
        return self.locator.is_visible(timeout=timeout)

    def is_hidden(self, timeout: float | None = None):
        return self.locator.is_hidden(timeout=timeout)

    def get_attribute(self, name: str):
        return self.locator.get_attribute(name)

    def text_content(self):
        return self.locator.text_content()

    def wait_for(
        self,
        state: typing.Literal["attached", "detached", "hidden", "visible"] | None,
        timeout: float | None = None,
    ):
        self.locator.wait_for(state=state, timeout=timeout)

    def wait_for_count(self, count: int, timeout: int = 30):
        wait_for(lambda: self.locator.count() == count, timeout=timeout)

    def wait_and_click(self):
        self.wait_for(state="visible")
        self.click()

    def wait_for_element_to_have_text(self, text, timeout: int = 30):
        wait_for(lambda: text == self.text_content().replace(" ", " "), timeout)

    def wait_for_element_to_contains_text(self, text, timeout: int = 30):
        wait_for(lambda: text in self.text_content(), timeout)

    def wait_for_element_not_to_contains_text(self, text, timeout: int = 30):
        wait_for(lambda: text not in self.text_content(), timeout)

    def wait_for_elements_count(self, count, timeout: int = 30):
        wait_for(lambda: self.locator.count() == count, timeout)

    def expect_to_have_texts_in_any_order(self, expected_list: list):
        actual_list = self.locator.all_text_contents()
        assert sorted(expected_list) == sorted(
            self.locator.all_text_contents()
        ), f"Списки не равны: {actual_list} - {expected_list}"

    def all_elements(self) -> list["BaseElement"]:
        _type = type(self)
        elements = []
        for index, _ in enumerate(self.locator.all()):
            elements.append(_type(f"{self.selector} >> nth={index}", self.parent))
        return elements

    def last_element(self):
        _type = type(self)
        return _type(f"{self.selector} >> nth=-1", self.parent)

    def first_element(self):
        _type = type(self)
        return _type(f"{self.selector} >> nth=0", self.parent)


def expect(element: BaseElement):
    return sync_api.expect(element.locator)
