import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.locators.tools.market_widget import MarketWidgetElements
from distribution_interface.frontend.test_data.tools.market_widget_test_data import MarketWidgetTestData
from distribution_interface.frontend.test_data.tools.ord_widget_test_data import OrdWidgetTestData


class MarketLinksWidget(BaseElement):
    def __init__(self, selector, parent, lang) -> None:
        super().__init__(selector, parent)
        self.elements = MarketWidgetElements(self)
        self.i18n = MarketWidgetTestData().i18n
        self.test_data = MarketWidgetTestData().test_data
        self.ord_i18n = OrdWidgetTestData(lang).i18n

    @allure.step("Создание ссылки")
    def create_link(self, place_name: str):
        self.click_create_link_button()
        self.click_new_link_button()
        self.fill_in_market_link()
        self.select_place(place_name)
        self.click_create_link_button()

    @allure.step("Нажатие кнопки создания ссылки")
    def click_create_link_button(self):
        create_link_btn = self.elements.button_by_text.format_selector(
            text=self.i18n["create_link"]
        )
        create_link_btn.click()
        if not self.was_link_created():
            create_link_btn.click()

    @allure.step("Нажатие кнопки создания новой ссылки")
    def click_new_link_button(self):
        self.elements.button_by_text.format_selector(text=self.i18n["new_link"]).click()

    @allure.step("Заполняем ссылку на Маркет в поле для URL")
    def fill_in_market_link(self):
        self.elements.url_field.fill(self.test_data["market_link"])

    @allure.step("Выбираем площадку в селекторе виджета Маркета")
    def select_place(self, place_name: str):
        if self.elements.place_select.text_content() != place_name:
            self.elements.place_select.click()
            place_name = place_name.split("/")[-1]
            element = self.elements.place_by_name.format_selector(name=place_name)
            expect(element).to_be_visible()
            element.click()
        expect(self.elements.place_select).to_contain_text(place_name)

    @allure.step("Нажимаем «Получить токен в ОРД Яндекса»")
    def click_get_ord_token(self):
        expect(self.elements.get_ord_token_button).to_be_enabled()
        self.elements.get_ord_token_button.locator.click()

    @allure.step("Проверяем, что попали на страницу с партнёрскими ссылками")
    def was_link_created(self) -> bool:
        short_link = self.elements.element_by_text.format_selector(
            text=self.i18n["short_link_with_token"]
        )
        full_link = self.elements.element_by_text.format_selector(
            text=self.i18n["full_link_with_token"]
        )
        return short_link.is_hidden() and full_link.is_hidden()
