import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.frontend.locators.sidebar import SidebarElements


class Sidebar(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = SidebarElements(self)

    @allure.step("Нажать на кнопку создания поста в сайдбаре")
    def click_create_post_btn(self):
        expect(self.elements.create_post_btn).to_be_enabled()
        self.elements.create_post_btn.click()
