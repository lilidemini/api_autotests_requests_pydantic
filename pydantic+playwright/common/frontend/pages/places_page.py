from typing import Self

import allure

from common.common.base_enums import Platform
from common.frontend.elements.base_element import expect
from common.frontend.locators.places import PlaceElements
from common.frontend.pages.root_page import RootPage
from common.frontend.test_data.places_test_data import PlacesTestData
from faker import Faker
from playwright.sync_api import Page

from distribution_interface.frontend.test_data.common_test_data import CommonTestData


class PlacesPage(RootPage):
    def __init__(
        self,
        page: Page,
        place,
        lang: str | None = None,
        platform: Platform | None = None,
    ) -> None:
        self.endpoint = "/v2/places/"
        self.page = page
        self.lang = lang or "ru"
        self.platform = platform or Platform.DESKTOP
        self.elements = PlaceElements(self)
        self.test_data = PlacesTestData(
            lang=self.lang, platform=self.platform
        ).places_data
        self.common_test_data = CommonTestData(lang=self.lang).common_test_data
        self.place = place
        self.last_created_place_name = Faker().company()
        super().__init__(page=self.page, endpoint=self.endpoint, lang=self.lang)

    @allure.step("Открытие формы добавления новой площадки")
    def open_add_place_modal(self):
        self.elements.place_add_button.first_element().click()
        expect(self.elements.add_place_module.elements.confirm_button).to_be_visible()

    @allure.step("Добавление новой площадки")
    def add_new_place(self) -> Self:
        self.open_add_place_modal()
        self.elements.add_place_module.add_new_place(
            new_place_name=self.last_created_place_name
        )
        expect(
            self.elements.add_place_module.elements.confirm_button
        ).not_to_be_visible()
        return self

    @allure.step("Удаление площадки")
    def remove_place(self):
        self.elements.empty_place_item.click_remove_button()
        expect(self.elements.delete_place_module).to_be_visible()
        self.elements.delete_place_module.remove()
        expect(self.elements.delete_place_module).not_to_be_visible()
        self.check_no_places_form()

    @allure.step("Удаление предсозданной площадки")
    def remove_init_place(self) -> Self:
        expect(self.elements.place_heading).to_be_visible()
        self.check_remove_cancel(place_name=self.place.name)
        self.remove_place()
        return self

    @allure.step("Проверка заголовка страницы площадок")
    def check_page_heading(self):
        expect(self.elements.place_add_button).to_be_enabled()
        expect(self.elements.place_heading).to_have_text(
            self.test_data.place_page_heading
        )

    @allure.step("Проверка элементов на странице площадок c добавленной площадкой")
    def check_elements_with_added_place(self):
        self.check_page_heading()
        expect(self.elements.empty_place_item).to_be_visible()
        self.elements.empty_place_item.check_added_place(place=self.place)

    @allure.step("Проверка элементов на странице площадок с подтвержденной площадкой")
    def check_elements_with_confirmed_place(self):
        self.check_page_heading()
        expect(self.elements.empty_place_item).to_be_visible()
        expect(self.elements.empty_place_item.elements.status_button).to_have_text(
            self.test_data.status_button_select_program
        )

    @allure.step("Проверка отображения добавленной площадки")
    def check_last_added_place(self) -> Self:
        last_added_place = self.elements.empty_place_item.last_element()
        expect(last_added_place).to_be_visible()
        last_added_place.check_place_name(name=self.last_created_place_name)
        last_added_place.check_place_status_button()
        return self

    @allure.step("Проверка редактирования названия площадки")
    def check_edit_place_name(self) -> Self:
        new_input_value = Faker().company()
        self.elements.empty_place_item.edit_place_name(new_input_value)
        self.last_created_place_name = new_input_value
        return self

    @allure.step("Проверка отмены редактирования названия площадки")
    def check_edit_place_name_cancel(self):
        self.elements.empty_place_item.cancel_edit_place_name(
            old_place_name=self.last_created_place_name
        )

    @allure.step("Проверка отсутствия площадок")
    def check_no_places_form(self):
        title = self.elements.title_by_text.format_selector(
            text=self.test_data.no_places_title
        )
        expect(title).to_be_visible()
        subtitle = self.elements.subtitle_by_text.format_selector(
            text=self.test_data.no_places_subtitle
        )
        expect(subtitle).not_to_be_visible()
        expect(self.elements.place_add_button).to_have_text(
            self.test_data.button_add_place
        )
        expect(self.elements.place_add_button).to_have_count(2)

    @allure.step("Проверка отмены удаления площадки")
    def check_remove_cancel(self, place_name: str):
        self.elements.empty_place_item.check_place_name(name=place_name)
        self.elements.empty_place_item.click_remove_button()
        expect(self.elements.delete_place_module).to_be_visible()
        self.elements.delete_place_module.check_elements(place_name=place_name)
        self.elements.delete_place_module.cancel()
        expect(self.elements.delete_place_module).not_to_be_visible()
        expect(self.elements.empty_place_item).to_have_count(1)

    @allure.step("Показать скрытые площадки")
    def show_hidden_places(self):
        expect(self.elements.hide_places_button).to_be_enabled()
        expect(self.elements.hide_places_button).to_have_text(
            self.test_data.button_show_hidden_places
        )
        self.elements.hide_places_button.click()
        expect(self.elements.empty_place_item).to_be_visible()

    @allure.step("Спрятать скрытые площадки")
    def hide_hidden_places(self):
        expect(self.elements.hide_places_button).to_be_enabled()
        expect(self.elements.hide_places_button).to_have_text(
            self.test_data.button_hide_hidden_places
        )
        self.elements.hide_places_button.click()
        expect(self.elements.empty_place_item).not_to_be_visible()

    @allure.step("Проверка скрытия площадки")
    def check_place_hiding(self) -> Self:
        expect(self.elements.hide_places_button).to_be_disabled()
        self.elements.empty_place_item.click_hide_place_button(is_hidden=False)
        expect(self.elements.empty_place_item).not_to_be_visible()
        self.show_hidden_places()
        self.elements.empty_place_item.click_hide_place_button()
        expect(self.elements.hide_places_button).to_be_disabled()
        self.elements.empty_place_item.click_hide_place_button(is_hidden=False)
        self.hide_hidden_places()
        return self
