from typing import Self

import allure

from common.common.base_enums import Platform
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from partner_bloggers.backend.posts.constants import ScenarioType
from partner_bloggers.frontend.locators.posts.select_post_scenario import SelectPostScenarioElements
from partner_bloggers.frontend.test_data.onboarding_test_data import PartnerBloggersOnboardingTestData


class SelectPostScenarioModule(BaseElement):
    def __init__(
        self,
        selector,
        parent,
        platform: Platform,
        scenario_type: ScenarioType | None = None,
    ):
        super().__init__(selector, parent)
        self.scenario_type = scenario_type
        self.platform = platform
        self.test_data = PartnerBloggersOnboardingTestData(self.platform).test_data
        self.elements = SelectPostScenarioElements(self)

    @allure.step("Выбрать сценарий поста")
    def select_scenario(self) -> Self:
        match self.scenario_type:
            case ScenarioType.ST_GOOD:
                self.elements.select_goods_scenario_button.click()
            case ScenarioType.ST_SHOP:
                self.elements.select_shops_scenario_button.click()
            case ScenarioType.ST_HOMEPAGE:
                self.elements.select_links_scenario_button.click()
        return self

    @allure.step("Проверка отображения элементов")
    def check_elements_visibility(self) -> Self:
        expect(self.elements.title).to_have_text(
            self.test_data["select_scenario_title"]
        )
        expect(self.elements.scenario_type).to_have_count(3)
        expect(self.elements.scenario_type).to_have_text(
            self.test_data["scenario_types"]
        )
        expect(self.elements.scenario_description).to_have_text(
            self.test_data["scenario_descriptions"]
        )
        expect(self.elements.select_scenario_button).to_have_count(3)
        for select_button in self.elements.select_scenario_button.all_elements():
            expect(select_button).to_be_enabled()
            expect(select_button).to_have_text(self.test_data["select_scenario_button"])
        expect(self.elements.how_button).to_have_count(3)
        for how_button in self.elements.how_button.all_elements():
            expect(how_button).to_be_enabled()
            expect(how_button).to_have_text(
                self.test_data["select_scenario_how_button"]
            )
        expect(self.elements.footer).to_have_text(
            self.test_data["select_scenario_footer"]
        )
        return self
