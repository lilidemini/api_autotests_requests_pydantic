from typing import Self

import allure

from common.common.base_enums import Platform
from common.frontend.elements.base_element import expect
from common.frontend.pages.places_page import PlacesPage
from common.registration.models import TypePlace
from common.registration.utils import get_random_place_link
from faker import Faker
from partner_bloggers.frontend.locators.places import PartnerBloggersPlaceElements
from playwright.sync_api import Page


class PartnerBloggersPlacesPage(PlacesPage):
    def __init__(
        self, page: Page, type_place: TypePlace, place, platform: Platform
    ) -> None:
        self.page = page
        self.place = place
        self.type_place = type_place
        self.platform = platform
        self.lang = "ru"
        self.pb_elements = PartnerBloggersPlaceElements(self)
        self.last_created_place_link = None
        super().__init__(page=self.page, place=self.page, lang=self.lang)

    @allure.step("Добавление новой площадки")
    def add_new_place(self, *, default_name: bool | None = False) -> Self:
        self.open_add_place_modal()
        self.last_created_place_link = get_random_place_link(type_place=self.type_place)
        self.last_created_place_name = (
            self.last_created_place_link if default_name else Faker().company()
        )
        self.pb_elements.pb_add_place_module.add_new_place(
            link=self.last_created_place_link,
            name=None if default_name else self.last_created_place_name,
        )
        expect(
            self.elements.add_place_module.elements.confirm_button
        ).not_to_be_visible()
        self.check_last_added_place()
        return self
