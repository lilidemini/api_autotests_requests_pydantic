from common.frontend.elements.base_element import BaseElement
from common.frontend.pages.base_page import BasePage

from distribution_interface.frontend.elements.simple.field_with_label import FieldWithLabel


class NewPaymentDetailsModalElements:
    def __init__(self, parent: BaseElement | BasePage):
        self.header = BaseElement(selector="h1", parent=parent)
        self.type_title = BaseElement(selector='[for="payment_type"], [for="bank_account_type"]', parent=parent)
        self.payment_type_title = BaseElement(selector='[for="payment_type"]', parent=parent)
        self.payment_types = BaseElement(selector='[class="Radiobox-Text"]', parent=parent)
        self.payment_type = BaseElement(selector='//*[contains(text(), "{label}")]/parent::label', parent=parent)
        self.detail = FieldWithLabel(selector='//label[text()="{label}"]/ancestor::div[2]', parent=parent)
        self.set_as_main_checkbox = BaseElement(selector='[id="label-set_as_main"]', parent=parent)
        self.set_as_main_hint = BaseElement(selector='[for="change_main_payment_hint"]', parent=parent)
        self.buttons = BaseElement(selector="div button", parent=parent)
