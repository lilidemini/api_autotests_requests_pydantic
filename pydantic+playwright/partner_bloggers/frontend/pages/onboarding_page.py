from typing import Self

import allure

from common.common.base_enums import Platform
from common.frontend.elements.base_element import expect
from common.frontend.pages.onboarding_page import OnboardingPage
from common.places.models import (
    EmptyPlaceStructure,
    PlacesStructure,
)
from partner_bloggers.frontend.locators.onboarding import PartnerBloggersOnboardingElements
from partner_bloggers.frontend.test_data.onboarding_test_data import PartnerBloggersOnboardingTestData
from playwright.sync_api import Page


class PartnerBloggersOnboardingPage(OnboardingPage):
    def __init__(
        self,
        page: Page,
        endpoint: str | None = None,
        platform: Platform | None = None,
    ):
        self.endpoint = endpoint or "/v2/onboarding/"
        self.page = page
        self.lang = "ru"
        self.platform = platform or Platform.DESKTOP
        super().__init__(page=self.page, lang=self.lang)
        self.pb_elements = PartnerBloggersOnboardingElements(self, self.platform)
        self.test_data = PartnerBloggersOnboardingTestData(self.platform).test_data

    @allure.step("Проверка заголовка страницы Онбординга")
    def check_title(self, place: EmptyPlaceStructure | PlacesStructure) -> Self:
        expect(self.pb_elements.title.first_element()).to_have_text(
            self.test_data["title"]
        )
        expect(self.pb_elements.place_name_on_title).to_have_text(place.name)
        return self

    @allure.step("Проверка отображения подтверждения площадки")
    def check_confirm_place_module(self, place: EmptyPlaceStructure) -> Self:
        self.check_title(place)
        self.elements.confirm_place_module.check_elements_visibility(place)
        return self

    @allure.step("Проверка заглушки о площадке на модерации")
    def check_place_on_moderation_form(self, place: PlacesStructure) -> Self:
        self.check_title(place)
        expect(self.pb_elements.place_on_moderation_title).to_have_text(
            self.test_data["place_on_moderation_title"]
        )
        expect(self.pb_elements.place_on_moderation_subtitle).to_have_text(
            self.test_data["place_on_moderation_subtitle"]
        )
        return self

    @allure.step("Проверка заглушки об отсутствии площадки")
    def check_no_place_form(self) -> Self:
        expect(self.pb_elements.title).to_have_text(self.test_data["no_place_title"])
        expect(self.pb_elements.add_new_place_button).to_be_enabled()
        expect(self.pb_elements.add_new_place_button).to_have_text(
            self.test_data["add_new_place_button"]
        )
        return self

    @allure.step("Проверка отображения выбора сценария поста")
    def check_select_post_scenario_module(self, place: PlacesStructure) -> Self:
        self.check_title(place)
        self.pb_elements.select_post_scenario_module.check_elements_visibility()
        return self
