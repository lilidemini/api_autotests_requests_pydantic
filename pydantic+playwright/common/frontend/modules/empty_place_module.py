import allure

from common.common.base_enums import Platform
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.frontend.locators.empty_place import EmptyPlaceElements
from common.places.models import EmptyPlaceStructure
from faker import Faker


class EmptyPlaceModule(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = EmptyPlaceElements(self)

    @allure.step("Нажатие кнопки удаления площадки")
    def click_remove_button(self):
        self.elements.delete_button.click()

    @allure.step("Редактирование названия площадки")
    def edit_place_name(self, new_input_value):
        self.elements.edit_button.click()
        self.elements.edit_input.fill(new_input_value)
        self.elements.edit_confirm_button.click()
        expect(self.elements.place_name).to_have_text(new_input_value)

    @allure.step("Отмена редактирования названия площадки")
    def cancel_edit_place_name(self, old_place_name: str):
        self.elements.edit_button.click()
        self.elements.edit_input.fill(Faker().company())
        self.elements.edit_cancel_button.click()
        expect(self.elements.place_name).to_have_text(old_place_name)

    @allure.step("Нажатие кнопки скрытия площадки")
    def click_hide_place_button(self, *, is_hidden: bool = True):
        hide_button = (
            self.elements.hide_button.first_element()
            if self.parent.platform == Platform.DESKTOP
            else self.elements.hide_button.last_element()
        )
        expect(hide_button).to_be_enabled()
        expect(hide_button).to_have_text(
            self.parent.test_data.button_show_place
            if is_hidden
            else self.parent.test_data.button_hide_place
        )
        hide_button.click()

    @allure.step("Проверка названия площадки")
    def check_place_name(self, name: str):
        expect(self.elements.place_name).to_have_text(name)

    @allure.step("Проверка кнопки статуса площадки")
    def check_place_status_button(self):
        status_button = self.elements.status_button
        expect(status_button).to_be_enabled()
        expect(status_button).to_have_text(
            self.parent.test_data.status_button_confirm_place
        )

    @allure.step("Проверка добавленной площадки")
    def check_added_place(self, place: EmptyPlaceStructure):
        self.check_place_name(place.name)
        expect(self.elements.edit_button).to_be_enabled()
        expect(self.elements.place_type).to_have_text(place.type_place)
        expect(self.elements.place_link).to_have_text(place.link)
        expect(self.elements.status_message).to_have_text(place.status.caption)
        self.check_place_status_button()
        expect(self.elements.delete_button).to_be_enabled()
