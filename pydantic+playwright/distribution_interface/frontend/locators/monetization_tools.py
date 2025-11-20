from common.frontend.elements.base_element import BaseElement


class MonetizationToolsElements:
    def __init__(self, parent: BaseElement):
        self.title = BaseElement(selector="h2", parent=parent)
        self.how_to_button = BaseElement(selector='[data-testid="how-to"]', parent=parent)
        self.how_to_tooltip = BaseElement(selector='[data-testid="how-to-tooltip"]', parent=parent.parent)
        self.service_name = BaseElement(selector='[data-testid="onboarding__tools-service-name"]', parent=parent)
        self.tools_buttons = BaseElement(selector='[data-testid="onboarding__tools-buttons"] span', parent=parent)
