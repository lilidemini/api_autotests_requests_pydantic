from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.elements.complex.contract_actions import ContractActions


class ContractRowElements:
    def __init__(self, parent: BaseElement):
        self.service_name = BaseElement(selector='[data-testid="contract-service-name"]', parent=parent)
        self.self_employed_status = BaseElement(selector='[data-testid="self-employed-status"]', parent=parent)
        self.status = BaseElement(selector='[data-testid="status-message"]', parent=parent)
        self.number = BaseElement(selector='[data-testid="contract-number"]', parent=parent)
        self.actions = ContractActions(selector='[data-testid="contract-actions"]', parent=parent)
