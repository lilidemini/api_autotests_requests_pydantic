import allure

from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.locators.content_card import ContentCardElements


class ContentCard(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = ContentCardElements(self)

    @allure.step("Нажать на кнопку инструмента")
    def click_button(self):
        self.elements.button.click()
