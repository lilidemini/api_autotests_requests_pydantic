from common.frontend.elements.base_element import BaseElement
from common.frontend.pages.base_page import BasePage

from distribution_interface.frontend.elements.simple.field_with_label import FieldWithLabel


class PaymentMethodElements:
    def __init__(self, parent: BaseElement | BasePage):
        self.label = BaseElement(selector="label", parent=parent)
        self.methods_dropdown = BaseElement(selector="span button", parent=parent)
        self.add_payment_method = BaseElement(selector='///div[text()="{text}"]/ancestor::button', parent=parent)
        self.method_by_text = BaseElement(selector='//span[contains(text(), "{name}")]', parent=parent)
        self.selected_payment_method = BaseElement(selector='[data-testid="payment-method-card"]', parent=parent)
        self.show_payment_details_button = BaseElement(
            selector='[data-testid="show-payment-details"] button', parent=parent
        )
        self.payment_details_popup = FieldWithLabel(selector='[data-testid="payment-details-modal"]', parent=parent)
