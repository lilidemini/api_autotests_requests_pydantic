from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.elements.simple.field_with_label import FieldWithLabel


class PaymentDetailsStepElements:
    def __init__(self, page: BaseElement):
        self.title = BaseElement(selector="h1", parent=page)
        self.subtitle = BaseElement(selector="p", parent=page)
        self.field_by_text = FieldWithLabel(selector='//div[text()="{text}"]/following::div[1]', parent=page)
        self.currency_options = BaseElement(selector='[class="Menu-Text"]', parent=page)
        self.button_by_text = BaseElement(selector='//span[text()="{text}"]', parent=page)
        self.same_address_checkbox = BaseElement(selector='[class="Checkbox-Label"]', parent=page)
