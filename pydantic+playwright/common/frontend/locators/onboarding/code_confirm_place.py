from common.frontend.elements.base_element import BaseElement
from common.frontend.elements.complex.accordion import Accordion


class CodeConfirmPlaceElements:
    def __init__(self, parent: BaseElement):
        self.accordion_button = Accordion(selector="button >> nth=0", parent=parent)
        self.accordion_section = Accordion(selector="section >> nth=0", parent=parent)
        self.steps = BaseElement(selector="h3", parent=parent)
        self.generated_code_field = BaseElement(
            selector='[data-testid="action-field"] input', parent=parent
        )
        self.copy_code_button = BaseElement(
            selector='[data-testid="copy-action"]', parent=parent
        )
        self.screen_example = Accordion(
            selector='[data-testid="onboarding__screen-example"]', parent=parent
        )
        self.confirm_button = BaseElement(
            selector='[data-testid="onboarding__confirm-block"] button', parent=parent
        )
