from common.frontend.elements.base_element import BaseElement


class ProgramCardElements:
    def __init__(self, parent: BaseElement):
        self.card_action_button = BaseElement(selector='[data-testid="card-action__button"]', parent=parent)
        self.dropdown_options = BaseElement(selector='[class="Dropdown"] span', parent=parent)
        self.open_dropdown_button = BaseElement(selector='[class="Dropdown"] button', parent=parent)
        self.program_card_status = BaseElement(selector='[data-testid="status-message"]', parent=parent)
        self.status_comment = BaseElement(
            selector='//*[@data-testid="status-message"]//following-sibling::div', parent=parent
        )
        self.tooltip = BaseElement(selector='(//*[@role="tooltip"])[1]', parent=parent.parent)

