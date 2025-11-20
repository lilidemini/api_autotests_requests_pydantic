from copy import deepcopy
from typing import Self

import allure

from common.common.waiters import wait_for
from common.frontend.elements.base_element import expect
from common.frontend.locators.onboarding.onboarding import (
    OnboardingElements,
    RegistrationOnboardingElements,
)
from common.frontend.pages.root_page import RootPage
from common.onboarding.common.constants import TimelineStatus
from common.places.models import EmptyPlaceStructure
from common.services.test_data import (
    Service,
    ServiceTitle,
)
from playwright import sync_api
from playwright.sync_api import Page

from distribution_interface.backend.onboarding.common.test_data.timeline import Timelines
from distribution_interface.frontend.constants import Endpoints
from distribution_interface.frontend.test_data.onboarding_test_data import OnboardingTestData
from distribution_interface.frontend.utils import format_str_to_backend_style


class OnboardingPage(RootPage):
    def __init__(
        self,
        page: Page,
        endpoint: str | None = None,
        lang: str | None = None,
        status: TimelineStatus = None,
    ) -> None:
        self.endpoint = endpoint or "/v2/onboarding/"
        self.service = page.service if hasattr(page, "service") else Service.MARKET
        self.page = page
        self.lang = lang
        self.status = status
        super().__init__(
            page=self.page,
            endpoint=self.endpoint,
            lang=self.lang,
        )
        self.elements = OnboardingElements(self, lang)
        self.test_data = OnboardingTestData(
            lang=lang, service=self.service.name
        ).add_place_data

    @allure.step("Размещение инструмента")
    def place_tools(self) -> Self:
        self.check_header_button_text()
        place_tools_button = self._get_header_button()
        expect(place_tools_button).to_be_visible()
        place_tools_button.click()
        tool_placed_button = self._get_header_button(
            text=self.test_data.tool_placed.value.action.caption
        )
        expect(tool_placed_button).not_to_be_visible(timeout=30_000)
        return self

    @allure.step("Переход на страницу заполнения анкеты")
    def fill_signup_form(self, expected_endpoint: Endpoints) -> Self:
        button = self._get_header_button()
        button.click()
        self.page.wait_for_url(
            url=self.page.url.replace(self.endpoint, expected_endpoint.value)
        )
        return self

    @allure.step("Подключение к программе")
    def connect_to_program(self) -> Self:
        self.elements.select_product_module.connect_to_program()
        return self

    @allure.step("Проверка текста заголовка")
    def check_title(self) -> Self:
        header_info = self.test_data.header_info.get(self.status)
        self.elements.title.wait_for_element_to_have_text(
            header_info.value.caption.replace("-", "—")
        )
        return self

    @allure.step("Проверка текста подзаголовка")
    def check_subtitle(self) -> Self:
        header_info = self.test_data.header_info.get(self.status)
        expect(self.elements.subtitle).to_have_text(header_info.value.description)
        return self

    @allure.step("Проверка текста кнопки в заголовке")
    def check_header_button_text(self) -> Self:
        button = self._get_header_button()
        expect(button).to_be_visible()
        return self

    @allure.step("Проверка сообщения о статусе")
    def check_status_message(self) -> Self:
        header_info = self.test_data.header_info.get(self.status)
        expect(self.elements.status_message).to_have_text(header_info.value.description)
        return self

    @allure.step("Проверка карточек действий для подключенной программы")
    def check_program_cards(self) -> Self:
        cards_info = deepcopy(self.test_data.cards_info)
        if self.service == Service.MARKET and self.status in [
            TimelineStatus.CONTRACT_CONCLUDED,
            TimelineStatus.AUDI_ACTIONS,
        ]:
            cards_info.insert(1, self.test_data.additional_card)
        self.elements.content_cards.wait_for_elements_count(count=len(cards_info))
        for info, card in zip(
            cards_info, self.elements.content_cards.all(), strict=False
        ):
            sync_api.expect(card).to_contain_text(info.value.caption)
            assert format_str_to_backend_style(
                info.value.description
            ) in format_str_to_backend_style(
                card.text_content()
            ), "Описание карточки программы"
            sync_api.expect(card).to_contain_text(info.value.action.caption)
        return self

    @allure.step("Проверка открытия инструментов Маркета со страницы онбординга")
    def check_market_tools(self, expected_cards_len: int):
        wait_for(lambda: len(self.elements.content_cards.all()) == expected_cards_len)
        for card in self.elements.content_cards.elements.button.all():
            card.wait_for(state="visible")
            card.click()
            self.elements.market_widget.wait_for(state="visible", timeout=60_000)
            self.page.reload()

    @allure.step("Проверка отображения блока подтверждения прав на площадку")
    def check_confirm_place_module(self, place_info: EmptyPlaceStructure):
        self.elements.confirm_place_module.check_elements_visibility(place_info)

    @allure.step("Проверка текста таймлайнов на онбординге")
    def check_timeline(self) -> Self:
        expected_timeline = Timelines.get_timeline_states(self.service, self.lang).get(
            self.status
        )
        timeline = self.elements.timeline
        expect(timeline).to_have_count(count=len(expected_timeline))
        expect(timeline).to_have_text(
            expected=[element.caption for element in expected_timeline]
        )
        return self

    @allure.step("Проверка предложенных для подключения программ")
    def check_select_program_elements(self) -> Self:
        self.elements.select_product_module.check_elements_visibility()
        return self

    @allure.step("Проверка дополнительных блоков по сервису")
    def check_video_block(self) -> Self:
        if self.service == Service.MARKET:
            title = ServiceTitle.get_service_title(
                service=self.service, lang=self.lang
            ).title
            expect(self.elements.video_block).to_have_text(expected=title)
        return self

    @allure.step("Проверка инструментов монетизации")
    def check_monetization_tools(self) -> Self:
        self.elements.monetization_tools.check_elements_visibility()
        return self

    @allure.step("Проверка целевых действий")
    def check_target_actions(self) -> Self:
        self.elements.target_actions.check_elements_visibility()
        return self

    def _get_header_button(self, text: str | None = None):
        text = text or self.test_data.header_info.get(self.status).value.action.caption
        return self.elements.header_button.format_selector(text=text)


class RegistrationOnboardingPage(RootPage):
    def __init__(self, page: Page, lang: str | None = None) -> None:
        self.service = page.service.name if hasattr(page, "service") else "new"
        self.endpoint = f"/v2/create/partner/{self.service.lower()}/"
        super().__init__(page=page, endpoint=self.endpoint, lang=lang)
        self.elements = RegistrationOnboardingElements(self, lang, self.service)

    @allure.step("Проверка дополнительных блоков по сервису")
    def check_additional_blocks(self) -> None:
        if self.service == Service.MARKET.name:
            title = ServiceTitle.get_service_title(
                service=Service.MARKET, lang=self.lang
            ).title
            expect(self.elements.video_block).to_have_text(expected=title)

    @allure.step("Проверки всех элементов страницы")
    def check_all_elements(self) -> Self:
        self.elements.add_place_module.check_elements()
        self.elements.add_place_module.check_legal_links()
        self.elements.add_place_module.check_promo_text()
        self.check_additional_blocks()
        self.elements.add_place_module.check_legal_text()
        return self

    @allure.step("Регистрация площадки")
    def register_place(self) -> Self:
        self.elements.add_place_module.check_register_place()
        return self
