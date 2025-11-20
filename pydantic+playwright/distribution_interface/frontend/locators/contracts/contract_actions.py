from common.frontend.elements.base_element import BaseElement


class ContractActionsElements:
    def __init__(self, parent: BaseElement):
        self.download_button = BaseElement(selector='[data-testid="download-button"]', parent=parent)
        self.become_self_employed_button = BaseElement(
            selector='[data-testid="become-self-employed-button"]', parent=parent
        )
        self.show_actions_button = BaseElement(selector='span button[role="menu"]', parent=parent)
        self.context_menu = BaseElement(selector='[data-testid="context-menu"]', parent=parent)
        self.context_menu_buttons = BaseElement(selector='[data-testid="context-menu"] button', parent=parent)
        self.context_menu_button = BaseElement(
            selector='//*[@data-testid="context-menu"]//span[contains(text(), "{text}")]', parent=parent
        )
