from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.elements.simple.field_with_label import FieldWithLabel


class SubmitStepElements:
    def __init__(self, page: BaseElement):
        self.title = BaseElement(selector="h1", parent=page)
        self.subtitle = BaseElement(selector="p", parent=page)
        self.program_by_text = BaseElement(selector='//label[text()="{text}"]/ancestor::span//input', parent=page)
        self.link_by_text = BaseElement(selector='//a[text()="{text}"]', parent=page)
        self.description = FieldWithLabel(
            selector='//a[contains(text(),"договор") or contains(text(),"contract")]/ancestor::div[1]', parent=page
        )
        self.error = BaseElement(selector='//*[text()="{text}"]', parent=page)
        self.button_by_text = BaseElement(selector='//span[text()="{text}"]', parent=page)
