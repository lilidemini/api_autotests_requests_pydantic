from common.frontend.elements.base_element import BaseElement


class FilterTabsElements:
    def __init__(self, page: BaseElement):
        self.tab = BaseElement(selector="label.RadioButton-Radio", parent=page)
        self.selected_tab = BaseElement(
            selector="label.RadioButton-Radio_checked", parent=page
        )
        self.tab_by_text = BaseElement(
            selector="div.RadioButton-Content:has-text('{text}')", parent=page
        )
