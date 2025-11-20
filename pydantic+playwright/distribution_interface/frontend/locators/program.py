from common.frontend.elements.base_element import BaseElement
from common.frontend.pages.base_page import BasePage
from common.services.test_data import Service

from distribution_interface.frontend.elements.complex.program_card import ProgramCard
from distribution_interface.frontend.modules.confirm_program_selection_module import ConfirmProgramSelectionModule


class ProgramsElements:
    def __init__(self, parent: BasePage, lang: str, service: Service):
        self.program_page_heading = BaseElement(selector='[data-testid="programs__page-heading"]', parent=parent)
        self.timeline_item_block = BaseElement(
            selector='[data-testid="onboarding__timeline-item-block"]', parent=parent
        )
        self.place_by_name = BaseElement(selector='//*[@class="Menu-Text"][text()="{place_name}"]', parent=parent)
        self.program_card_by_name = ProgramCard(selector='[data-testid="programs-card__{title}"]', parent=parent)
        self.button_by_text = BaseElement(selector='//button[text()="{text}"]', parent=parent)
        self.empty_title = BaseElement(selector='[data-testid="empty-programs-title"]', parent=parent)
        self.empty_description = BaseElement(selector='[data-testid="empty-programs-description"]', parent=parent)
        self.empty_button= BaseElement(selector='[data-testid="empty-programs-button"]', parent=parent)
        self.empty_disclaimer = BaseElement(selector='[data-testid="programs_disclaimer"]', parent=parent)
        self.confirm_selection_module = ConfirmProgramSelectionModule(
            selector="div", parent=parent, lang=lang, service=service
        )
