from common.common.base_enums import Platform
from common.frontend.elements.base_element import BaseElement
from common.frontend.pages.base_page import BasePage
from partner_bloggers.frontend.modules.posts.select_post_scenario_module import SelectPostScenarioModule


class PartnerBloggersOnboardingElements:
    def __init__(self, page: BasePage, platform: Platform):
        self.title = BaseElement(selector="h1", parent=page)
        self.place_name_on_title = BaseElement(
            selector='[data-testid="onboarding__timeline-item-block"]', parent=page
        )
        self.place_on_moderation_title = BaseElement(
            selector='[data-testid="onboarding__cards"] h1', parent=page
        )
        self.place_on_moderation_subtitle = BaseElement(
            selector='[data-testid="onboarding__cards"] p', parent=page
        )
        self.select_post_scenario_module = SelectPostScenarioModule(
            selector='[data-testid="cpa-gen__select-scenario-block"]',
            parent=page,
            platform=platform,
        )
        self.add_new_place_button = BaseElement(
            selector='[data-testid="onboarding__cards"] a span', parent=page
        )
