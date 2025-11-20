from common.frontend.elements.base_element import BaseElement
from common.services.test_data import Service

from distribution_interface.frontend.modules.confirm_program_selection_module import ConfirmProgramSelectionModule


class SelectProgramElements:
    def __init__(self, parent: BaseElement, lang: str, service: Service):
        self.programs = BaseElement(selector='//*[contains(@data-testid, "programs-card")]//img', parent=parent)
        self.program_button = BaseElement(
            selector='[data-testid="programs-card__{service_title}"] [data-testid="card-action__button"]',
            parent=parent,
        )
        self.status_message = BaseElement(
            selector='[data-testid="programs-card__{service_title}"] [data-testid="status-message"]', parent=parent
        )
        self.confirm_selection_module = ConfirmProgramSelectionModule(
            selector="div", parent=parent, lang=lang, service=service
        )
