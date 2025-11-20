from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.elements.complex.contract_actions import ContractActions


class FinanceRowElements:
    def __init__(self, parent: BaseElement):
        self.service_name = BaseElement(selector='[data-column-key="service"]', parent=parent)
        self.self_employed_status = BaseElement(selector='[data-testid="self-employed-status"]', parent=parent)
        self.status = BaseElement(selector='[data-column-key="status"]', parent=parent)
        self.number = BaseElement(selector='[data-column-key="contract"]', parent=parent)
        self.actions = ContractActions(selector='[data-column-key="actions"]', parent=parent)
        self.download = BaseElement(selector='[data-column-key="download"]', parent=parent)
