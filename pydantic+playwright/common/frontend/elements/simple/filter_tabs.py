import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.frontend.locators.filter_tabs import FilterTabsElements


class FilterTabs(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = FilterTabsElements(self)

    @allure.step("Отфильтровать по {tab}")
    def select_tab(self, tab: str):
        self.elements.tab_by_text.format_selector(text=tab).click()
        self.check_selected_tab(tab)

    @allure.step("Проверка табов фильтра")
    def check_tabs(self, tabs: str):
        expect(self.elements.tab).to_have_text(tabs)

    @allure.step("Проверка выбранного фильтра")
    def check_selected_tab(self, selected_tab: str):
        expect(self.elements.selected_tab).to_have_text(selected_tab)
