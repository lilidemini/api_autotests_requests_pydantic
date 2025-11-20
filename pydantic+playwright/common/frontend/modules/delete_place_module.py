import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.frontend.locators.delete_place import DeletePlaceElements


class DeletePlaceModule(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = DeletePlaceElements(self)

    @allure.step("Отмена удаление")
    def cancel(self):
        self.elements.cancel_button.click()

    @allure.step("Подтверждение удаления")
    def remove(self):
        self.elements.confirm_button.click()

    @allure.step("Проверка отображения элементов")
    def check_elements(self, place_name: str):
        expect(self.elements.place_name).to_have_text(place_name)
        expect(self.elements.confirm_button).to_be_visible()
        expect(self.elements.cancel_button).to_be_visible()
