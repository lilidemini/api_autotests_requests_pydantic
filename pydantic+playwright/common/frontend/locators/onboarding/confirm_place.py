from common.frontend.elements.base_element import BaseElement
from common.frontend.elements.complex.accordion import Accordion
from common.frontend.modules.onboarding.bot_confirm_place_module import BotConfirmPlaceModule
from common.frontend.modules.onboarding.code_confirm_place_module import CodeConfirmPlaceModule


class ConfirmPlaceElements:
    def __init__(self, parent: BaseElement, lang: str):
        self.title = BaseElement(selector="h2", parent=parent)
        self.steps = BaseElement(selector="h3", parent=parent)
        self.generated_code_field = BaseElement(
            selector='[data-testid="action-field"] input', parent=parent
        )
        self.copy_code_button = BaseElement(
            selector='[data-testid="copy-action"]', parent=parent
        )
        self.place_link = BaseElement(
            selector='[data-testid="onboarding__link"]', parent=parent
        )
        self.confirm_url_field = BaseElement(
            selector='[data-testid="onboarding__text-field"]', parent=parent
        )
        self.confirm_button = BaseElement(
            selector='[data-testid="onboarding__confirm-block"] button', parent=parent
        )
        self.description = BaseElement(selector="p", parent=parent)
        self.accordion = Accordion(
            selector='[data-testid="onboarding__confirm-accordion"]', parent=parent
        )
        self.bot_confirm_module = BotConfirmPlaceModule(
            selector='[data-testid="onboarding__confirm-accordion"]:first-of-type',
            parent=parent,
            lang=lang,
        )
        self.code_confirm_module = CodeConfirmPlaceModule(
            selector='[data-testid="onboarding__confirm-accordion"]:nth-of-type(2)',
            parent=parent,
            lang=lang,
        )
