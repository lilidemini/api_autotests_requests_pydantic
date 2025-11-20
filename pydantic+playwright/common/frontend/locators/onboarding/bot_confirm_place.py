from common.frontend.elements.base_element import BaseElement
from common.frontend.elements.complex.accordion import Accordion


class BotConfirmPlaceElements:
    def __init__(self, parent: BaseElement):
        self.accordion_button = Accordion(selector="button >> nth=0", parent=parent)
        self.accordion_section = Accordion(selector="section >> nth=0", parent=parent)
        self.steps = BaseElement(selector="h3", parent=parent)
        self.bot_name_field = BaseElement(
            selector='[data-testid="action-field"] input', parent=parent
        )
        self.copy_code_button = BaseElement(
            selector='[data-testid="copy-action"]', parent=parent
        )
        self.screen_example = Accordion(
            selector='[data-testid="onboarding__screen-example"]', parent=parent
        )
        self.bot_confirm_rights = BaseElement(
            selector='[data-testid="onboarding__bot-confirm-rights"]', parent=parent
        )
        self.bot_confirm_can_do = BaseElement(
            selector='[data-testid="onboarding__bot-confirm-can-do"]', parent=parent
        )
        self.confirm_button = BaseElement(
            selector='[data-testid="onboarding__confirm-block"] button', parent=parent
        )
