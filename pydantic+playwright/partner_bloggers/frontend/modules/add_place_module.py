import allure

from common.frontend.elements.base_element import expect
from common.frontend.modules.add_place_module import AddPlaceModule


class PartnerBloggersAddPlaceModule(AddPlaceModule):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)

    @allure.step("Добавление площадки")
    def add_new_place(self, link: str, name: str | None = None):
        self.elements.place_link.fill(link)
        if name:
            self.elements.place_name.fill(name)
        expect(self.elements.confirm_button).to_be_enabled()
        self.elements.confirm_button.click()
