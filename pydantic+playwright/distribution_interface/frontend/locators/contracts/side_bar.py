from common.frontend.elements.base_element import BaseElement
from common.frontend.pages.base_page import BasePage

from distribution_interface.frontend.elements.simple.field_with_label import FieldWithLabel
from distribution_interface.frontend.modules.contracts.new_payment_details_module import NewPaymentDetailsModal
from distribution_interface.frontend.modules.contracts.payment_methods import PaymentMethod


class SideBarElements:
    def __init__(self, parent: BaseElement | BasePage):
        self.header = BaseElement(selector='[data-testid="side-bar-header"]', parent=parent)
        self.payment_methods = PaymentMethod(
            selector='(//*[@data-testid="field-with-label"])[1]', parent=parent, lang=parent.parent.lang
        )
        self.payment_settings = BaseElement(selector="span label", parent=parent)
        self.payment_details = FieldWithLabel(
            selector='[data-testid="field-with-label"]:not(:first-child)', parent=parent
        )
        self.new_payment_details_popup = NewPaymentDetailsModal(
            selector='[class="Modal-Content"]', parent=parent.parent
        )
        self.element_by_text = BaseElement(selector='//*[contains(text(), "{text}")]', parent=parent)
        self.vat_rate_dropdown = BaseElement(
            selector='(//*[@data-testid="field-with-label"])[2]//button', parent=parent
        )
        self.vat_rate_options = BaseElement(selector='[class="Menu-Text"]', parent=parent)
