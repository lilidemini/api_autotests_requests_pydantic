from common.frontend.elements.base_element import BaseElement
from common.frontend.pages.base_page import BasePage


class FieldWithLabelElements:
    def __init__(self, parent: BasePage | BaseElement):
        self.label = BaseElement(selector="label", parent=parent)
        self.field = BaseElement(selector="input", parent=parent)
        self.link = BaseElement(selector="a", parent=parent)
        self.description = BaseElement(selector="p", parent=parent)
        self.error_msg = BaseElement(selector="//span//div", parent=parent)
