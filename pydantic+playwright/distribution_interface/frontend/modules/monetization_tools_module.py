import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.services.test_data import ServiceTitle

from distribution_interface.frontend.locators.monetization_tools import MonetizationToolsElements


class MonetizationToolsModule(BaseElement):
    def __init__(self, selector, parent, lang) -> None:
        super().__init__(selector, parent)
        self.lang = lang
        self.elements = MonetizationToolsElements(self)
        self.service_title = ServiceTitle.get_service_title(
            service=self.parent.service, lang=lang
        ).title

    @allure.step("Проверка отображения элементов")
    def check_elements_visibility(self):
        test_data = self.parent.test_data.monetization_tools.value
        expect(self.elements.title).to_have_text(test_data.caption)
        expect(self.elements.service_name).to_have_text(self.service_title)
        expect(self.elements.how_to_button).to_have_text(test_data.how_to.title)
        self.elements.how_to_button.click()
        expect(self.elements.how_to_tooltip).to_have_text(
            self.parent.test_data.how_to_description
        )
        self.elements.tools_buttons.expect_to_have_texts_in_any_order(
            expected_list=[
                action.action.short_caption
                for action in test_data.user_specific_param["tools"][0].actions
            ]
        )
