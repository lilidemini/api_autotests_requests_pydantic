from common.frontend.elements.base_element import BaseElement
from common.frontend.pages.base_page import BasePage

from distribution_interface.frontend.elements.complex.finance_row import FinanceRow
from distribution_interface.frontend.modules.contracts.new_payment_details_module import NewPaymentDetailsModal
from distribution_interface.frontend.modules.contracts.payment_methods import PaymentMethod


class FinanceElements:
    def __init__(self, page: BasePage):
        self.header = BaseElement(selector="h1", parent=page)
        self.element_by_text = BaseElement(selector='//div[text()="{text}"]', parent=page)
        self.button_by_text = BaseElement(selector='//div[text()="{text}"]/ancestor::button', parent=page)
        self.payment_details = BaseElement(
            selector='//div[contains(text(),"{account}")]/following-sibling::div[text()="{details}"]', parent=page
        )
        self.contracts = FinanceRow(selector="tbody tr", parent=page)
        self.chat_message = BaseElement(selector='[data-testid="listRef"]', parent=page)
        self.payment_details_modal = NewPaymentDetailsModal(selector='[class="Modal-Content"]', parent=page)
        self.payment_methods = PaymentMethod(selector='[class="Modal-Content"]', parent=page, lang=page.lang)
