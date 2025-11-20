from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.locators.field_with_label import FieldWithLabelElements


class FieldWithLabel(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = FieldWithLabelElements(self)

    def fill(self, value):
        self.elements.field.fill(value)
