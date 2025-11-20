from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.elements.simple.field_with_label import FieldWithLabel


class SnilsStepElements:
    def __init__(self, page: BaseElement):
        self.title = BaseElement(selector="h1", parent=page)
        self.subtitle = BaseElement(selector="p", parent=page)
        self.snils = FieldWithLabel(selector='//*[@for="snils"]/ancestor::div[2]', parent=page)
        self.button_by_text = BaseElement(selector='//span[text()="{text}"]', parent=page)
