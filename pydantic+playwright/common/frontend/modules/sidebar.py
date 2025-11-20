import allure

from common.common.base_enums import Platform
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.frontend.locators.sidebar import SidebarElements


class Sidebar(BaseElement):
    def __init__(self, selector, parent, platform: Platform):
        super().__init__(selector, parent)
        self.platform = platform
        self.elements = SidebarElements(self)

    @allure.step("Открыть сайдбар")
    def open_sidebar(self):
        self.elements.open_sidebar_btn.click()
        expect(self.elements.sidebar).to_be_visible()

    @allure.step("Нажать на кнопку создания поста в сайдбаре")
    def click_create_post_btn(self):
        if self.platform == Platform.MOBILE:
            self.open_sidebar()
        expect(self.elements.create_post_btn).to_be_enabled()
        self.elements.create_post_btn.click()
