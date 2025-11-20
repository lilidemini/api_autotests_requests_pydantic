import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.frontend.locators.add_place import AddPlaceElements
from faker import Faker


class AddPlaceModule(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = AddPlaceElements(self)

    @allure.step("Добавление площадки")
    def add_new_place(self, new_place_name: str):
        self.elements.place_link.fill(Faker().domain_name())
        self.elements.place_name.fill(new_place_name)
        self.elements.type_select.click()
        place_type = self.elements.place_type.format_selector(
            text=self.parent.common_test_data.place_types_values[2]
        )
        expect(place_type).to_be_visible()
        place_type.click()
        expect(self.elements.confirm_button).to_be_enabled()
        self.elements.confirm_button.click()
