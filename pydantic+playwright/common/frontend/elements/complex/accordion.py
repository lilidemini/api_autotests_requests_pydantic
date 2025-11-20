import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.frontend.locators.accordion import AccordionElements


class Accordion(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = AccordionElements(self)

    @allure.step("Раскрыть аккордеон")
    def open_accordion(self):
        self.elements.toggle_button.click()
        expect(self.elements.section).to_be_visible()

    @allure.step("Свернуть аккордеон")
    def close_accordion(self):
        self.elements.toggle_button.click()
        expect(self.elements.section).not_to_be_visible()

    @allure.step("Проверка заголовка аккордеона")
    def check_title(self, expected_text: str):
        expect(self.elements.title).to_have_text(expected_text)

    @allure.step("Проверка подзаголовка аккордеона")
    def check_subtitle(self, expected_text: str):
        expect(self.elements.subtitle).to_have_text(expected_text)

    @allure.step("Проверка картинки")
    def check_image_visibility(self):
        expect(self.elements.image).to_be_visible()
