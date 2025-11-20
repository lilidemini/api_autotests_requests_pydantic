from common.frontend.elements.base_element import BaseElement
from common.frontend.pages.base_page import BasePage

from distribution_interface.frontend.elements.complex.contract_row import ContractRow
from distribution_interface.frontend.modules.contracts.side_bar import SideBar


class ContractsElements:
    def __init__(self, page: BasePage):
        self.header = BaseElement(selector="h1", parent=page)
        self.button_by_text = BaseElement(selector='//span[text()="{text}"]', parent=page)
        self.contracts = ContractRow(selector='[data-testid="contract-row"]', parent=page)
        self.chat_message = BaseElement(selector='[data-testid="listRef"]', parent=page)
        self.side_bar = SideBar(selector='[data-testid="side-bar"]', parent=page)
