from common.frontend.elements.base_element import BaseElement


class SelectPostScenarioElements:
    def __init__(
        self,
        parent: BaseElement,
    ):
        self.title = BaseElement(selector="h1", parent=parent)
        self.scenario_type = BaseElement(
            selector='[data-testid="onboarding__select-scenario-type"]', parent=parent
        )
        self.scenario_description = BaseElement(
            selector='[data-testid="onboarding__select-scenario-description"]',
            parent=parent,
        )
        self.select_scenario_button = BaseElement(
            selector='[data-testid="onboarding__select-scenario-button"] span',
            parent=parent,
        )
        self.how_button = BaseElement(
            selector='[data-testid="onboarding__select-scenario-how_button"] span',
            parent=parent,
        )
        self.footer = BaseElement(
            selector='[data-testid="onboarding__select-scenario-footer"]', parent=parent
        )
        self.select_goods_scenario_button = BaseElement(
            selector='(//*[@data-testid="onboarding__select-scenario-button"])[1]',
            parent=parent,
        )
        self.select_shops_scenario_button = BaseElement(
            selector='(//*[@data-testid="onboarding__select-scenario-button"])[2]',
            parent=parent,
        )
        self.select_links_scenario_button = BaseElement(
            selector='(//*[@data-testid="onboarding__select-scenario-button"])[3]',
            parent=parent,
        )
