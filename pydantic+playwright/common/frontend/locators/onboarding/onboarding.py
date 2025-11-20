from common.frontend.elements.base_element import BaseElement
from common.frontend.modules.onboarding.confirm_place_module import ConfirmPlaceModule
from common.frontend.pages.base_page import BasePage

from distribution_interface.frontend.elements.complex.content_card import ContentCard
from distribution_interface.frontend.modules.monetization_tools_module import MonetizationToolsModule
from distribution_interface.frontend.modules.registration_add_place_module import RegistrationAddPlaceModule
from distribution_interface.frontend.modules.select_program_module import SelectProgramModule
from distribution_interface.frontend.modules.target_actions_module import TargetActionsModule


class OnboardingElements:
    def __init__(self, page: BasePage, lang):
        self.timeline = BaseElement(
            selector='[data-testid="onboarding__timeline-item-heading"]', parent=page
        )
        self.title = BaseElement(
            selector='(//*[@data-testid="onboarding__cards"]//h2)[1]', parent=page
        )
        self.subtitle = BaseElement(
            selector='(//*[@data-testid="onboarding__cards"]//p)[1]', parent=page
        )
        self.status_message = BaseElement(
            selector='[data-testid="status-message"]', parent=page
        )
        self.header_button = BaseElement(
            selector='//*[@data-testid="onboarding__cards"]//*[text()="{text}"]',
            parent=page,
        )
        self.confirm_place_module = ConfirmPlaceModule(
            selector='[data-testid="onboarding__confirm-place"]', parent=page, lang=lang
        )
        self.select_product_module = SelectProgramModule(
            selector="div", parent=page, lang=lang
        )
        self.content_cards = ContentCard(
            selector='[data-testid="onboarding__card-context"]', parent=page
        )
        self.video_block = BaseElement(
            selector='[data-testid="onboarding__videos-card-service"]', parent=page
        )
        self.monetization_tools = MonetizationToolsModule(
            selector='[data-testid="onboarding__monitization-tools"]',
            parent=page,
            lang=lang,
        )
        self.target_actions = TargetActionsModule(
            selector='[data-testid="onboarding__target-actions"]',
            parent=page,
            lang=lang,
        )
        self.market_widget = BaseElement("div #ymarket-affiliate", parent=page)


class RegistrationOnboardingElements:
    def __init__(self, page: BasePage, lang, service):
        self.video_block = BaseElement(
            selector='[data-testid="onboarding__videos-card-service"]', parent=page
        )
        self.add_place_module = RegistrationAddPlaceModule(
            selector="div", parent=page, lang=lang, service=service
        )
