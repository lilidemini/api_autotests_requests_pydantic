from typing import Self

import allure

from common.frontend.elements.base_element import expect
from common.frontend.pages.root_page import RootPage
from common.places.models import (
    EmptyPlaceStructure,
    SubmitPlaceModel,
)
from common.services.test_data import (
    Service,
    ServiceTitle,
)
from playwright.sync_api import Page

from distribution_interface.backend.onboarding.common.test_data.tile_states import MarketTileStates
from distribution_interface.frontend.locators.program import ProgramsElements
from distribution_interface.frontend.test_data.program_test_data import (
    ProgramsStatus,
    ProgramsTestData,
    ProgramsTooltip,
)


class ProgramsPage(RootPage):
    def __init__(
        self,
        page: Page,
        places: list[EmptyPlaceStructure] | None = None,
        lang: str | None = None,
        service: Service | None = Service.MARKET,
    ) -> None:
        self.endpoint = "/v2/cpa/offers/"
        self.page = page
        self.lang = lang
        self.service = service
        self.elements = ProgramsElements(self, lang=lang, service=service)
        self.test_data = ProgramsTestData(lang=lang).programs_data
        self.places = places
        super().__init__(
            page=self.page,
            endpoint=self.endpoint,
            lang=self.lang,
        )

    @allure.step("Подключение к программе")
    def connect_to_program(self) -> Self:
        service_title = self.get_service_title(service=self.service)
        program_card = self.elements.program_card_by_name.format_selector(
            title=service_title
        )
        program_card.elements.card_action_button.click()
        if Service.is_trial(service=self.service):
            self.elements.confirm_selection_module.check_elements_visibility()
            self.elements.confirm_selection_module.confirm_selection()
        return self

    @allure.step("Выбрать площадку")
    def select_place(self, place: EmptyPlaceStructure | SubmitPlaceModel) -> Self:
        if self.elements.timeline_item_block.text_content() == place.name:
            return self
        self.elements.timeline_item_block.click()
        self.elements.place_by_name.format_selector(place_name=place.name).click()
        return self

    @allure.step("Проверка карточек на странице программ")
    def check_cards(self):
        actual_services = Service.get_actual_services()
        for service in actual_services:
            card = self.elements.program_card_by_name.format_selector(
                title=self.get_service_title(service)
            )
            expect(card).to_be_visible()
            expect(card.elements.card_action_button).to_be_enabled()
            expect(card.elements.card_action_button).to_have_text(
                self.test_data.connect_to_program_button
            )

    @allure.step("Проверка заглавления страницы программ")
    def check_page_heading(self):
        expect(self.elements.program_page_heading).to_have_text(
            expected=self.test_data.page_heading
        )
        expect(self.elements.timeline_item_block).to_have_text(self.places[0].link)
        if len(self.places) > 1:
            self.elements.timeline_item_block.click()
            for place in self.places:
                expect(
                    self.elements.place_by_name.format_selector(place_name=place.link)
                ).to_be_visible()
            self.elements.timeline_item_block.click()
        expect(
            self.elements.button_by_text.format_selector(
                text=self.test_data.all_programs
            )
        ).to_be_visible()
        expect(
            self.elements.button_by_text.format_selector(
                text=self.test_data.my_programs
            )
        ).to_be_visible()

    @allure.step("Проверка пустой вкладки Мои программы")
    def check_my_programs_empty_form(self):
        self.elements.button_by_text.format_selector(
            text=self.test_data.my_programs
        ).click()
        expect(self.elements.empty_title).to_have_text(
            self.test_data.no_connected_programs_title
        )
        expect(self.elements.empty_description).to_have_text(
            self.test_data.no_connected_programs_description
        )
        expect(self.elements.empty_button).to_have_text(self.test_data.select_program)
        expect(self.elements.empty_disclaimer).to_have_text(self.test_data.disclaimer)
        self.elements.empty_button.click()
        card = self.elements.program_card_by_name.format_selector(
            title=self.get_service_title(Service.get_actual_services()[0])
        )
        expect(card).to_be_visible()

    @allure.step("Получение заголовка сервиса")
    def get_service_title(self, service):
        return ServiceTitle.get_service_title(service=service, lang=self.lang).title

    @allure.step("Проверка элементов страницы")
    def check_all_elements(self) -> Self:
        self.check_page_heading()
        self.check_cards()
        self.check_my_programs_empty_form()
        return self

    @allure.step("Проверка карточки триальной программы")
    def check_trial_program_card(
        self, main_instrument: MarketTileStates, instruments: list[MarketTileStates]
    ):
        service_title = self.get_service_title(service=self.service)
        element = self.elements.program_card_by_name.format_selector(
            title=service_title
        )
        element.check_status_message(status=self.test_data.trial_period_started)
        element.check_action_button(instrument=main_instrument)
        element.check_options(instruments=instruments)

    @allure.step("Проверка, что программа подключена")
    def check_trial_program_connected(
        self, main_instrument: MarketTileStates, instruments: list[MarketTileStates]
    ):
        self.check_trial_program_card(
            main_instrument=main_instrument, instruments=instruments
        )
        self.elements.button_by_text.format_selector(
            text=self.test_data.my_programs
        ).click()
        self.check_trial_program_card(
            main_instrument=main_instrument, instruments=instruments
        )

    @allure.step("Проверка карточки с площадкой на проверке")
    def check_card_with_place_on_moderation(self):
        service_title = self.get_service_title(service=self.service)
        element = self.elements.program_card_by_name.format_selector(
            title=service_title
        )
        element.check_status_message(status=self.test_data.place_checking)
        expect(element.elements.card_action_button).not_to_be_visible()
        expect(element.elements.open_dropdown_button).not_to_be_visible()

    @allure.step("Проверка, что площадка на проверке")
    def check_place_on_moderation(self) -> Self:
        self.check_card_with_place_on_moderation()
        self.elements.button_by_text.format_selector(
            text=self.test_data.my_programs
        ).click()
        self.check_card_with_place_on_moderation()
        return self

    @allure.step("Проверка отображения статуса программы")
    def check_programs_status(
        self,
        status: ProgramsStatus,
        tooltip: ProgramsTooltip | None = None,
        services: list[Service] | None = None,
    ):
        services_to_check = services or Service.get_actual_services()
        for service in services_to_check:
            card = self.elements.program_card_by_name.format_selector(
                title=self.get_service_title(service)
            )
            expect(card.elements.program_card_status).to_have_text(
                status.value.get(self.lang)
            )
            if tooltip:
                card.elements.status_comment.locator.hover()
                expect(card.elements.tooltip).to_have_text(tooltip.value.get(self.lang))
