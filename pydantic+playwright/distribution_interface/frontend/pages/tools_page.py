from typing import Self

import allure
import playwright

from common.frontend.elements.base_element import expect
from common.frontend.pages.root_page import RootPage
from playwright.sync_api import Page

from distribution_interface.frontend.locators.tools.tools import ToolsElements


class ToolsPage(RootPage):
    def __init__(
        self,
        page: Page,
        endpoint: str | None = "/v2/tools/",
        lang: str | None = None,
        fake_login: str | None = None,
    ) -> None:
        super().__init__(page=page, endpoint=endpoint, lang=lang)
        self.fake_login = fake_login
        self.elements = ToolsElements(self, lang)

    @allure.step("Получение ОРД токена")
    def get_ord_token(self, place_name: str) -> Self:
        self.elements.market_links_widget.fill_in_market_link()
        self.elements.market_links_widget.select_place(place_name)
        self.elements.market_links_widget.click_get_ord_token()
        try:
            self.elements.get_ord_token_widget.wait_for(state="visible", timeout=3_000)
        except playwright.sync_api.TimeoutError:
            self.elements.market_links_widget.click_get_ord_token()
        return self

    @allure.step("Заполнение информации в модалке ОРД")
    def fill_ord_widget(self) -> Self:
        self.elements.get_ord_token_widget.fill_ord_widget_info()
        expect(self.elements.get_ord_token_widget).not_to_be_visible(timeout=60_000)
        return self

    @allure.step("Проверка создания ссылки")
    def check_link_creation(self, place_name: str):
        self.elements.market_links_widget.create_link(place_name)

    @allure.step("Проверка генератора ссылок на установку приложения Яндекс Go")
    def check_taxi_links_widget(self):
        self.elements.taxi_links_widget.check_elements()
