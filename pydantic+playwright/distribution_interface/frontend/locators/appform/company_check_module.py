from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.elements.simple.field_with_label import FieldWithLabel


class CompanyCheckElements:
    def __init__(self, page: BaseElement):
        self.title = FieldWithLabel(selector='//*[contains(text(), "{text}")]', parent=page)
        self.field_by_text = FieldWithLabel(selector='//div[text()="{text}"]', parent=page)
        self.button_by_text = BaseElement(selector='//span[text()="{text}"]', parent=page)
