import random

from typing import Self

import allure

from common.frontend.elements.base_element import expect
from common.frontend.pages.root_page import RootPage
from common.registration.models import TypePlace
from common.registration.utils import get_random_place_link
from common.services.test_data import Service
from partner_bloggers.frontend.locators.registration import PartnerBloggersRegistrationElements
from partner_bloggers.frontend.test_data.registration_test_data import PartnerBloggersRegistrationTestData
from playwright import sync_api
from playwright.sync_api import Page


class PartnerBloggersRegistrationPage(RootPage):
    def __init__(self, page: Page) -> None:
        self.service = (
            page.service.name if hasattr(page, "service") else Service.NEW.name
        )
        self.endpoint = f"/v2/create/partner/{self.service.lower()}/"
        self.type_place = random.choice(TypePlace.get_pb_types_place())
        self.lang = "ru"
        super().__init__(page=page, endpoint=self.endpoint, lang=self.lang)
        self.elements = PartnerBloggersRegistrationElements(self)
        self.test_data = PartnerBloggersRegistrationTestData().test_data

    @allure.step("Проверка заголовка страницы регистрации")
    def check_title(self) -> None:
        title = self.elements.title
        expect(title).to_be_visible()
        expect(title).to_have_text(self.test_data["title"])

    @allure.step("Проверка юридических текстов на странице регистрации")
    def check_legal_text(self) -> None:
        legal_text = self.elements.legal_text
        expect(legal_text).to_have_text(expected=self.test_data["agreement_text"])

    @allure.step("Проверка ссылок на странице регистрации")
    def check_legal_links(self) -> None:
        for text, link in self.test_data["agreement_links_texts"]:
            link_elem = self.page.get_by_text(text=text)
            sync_api.expect(link_elem).to_be_visible()
            sync_api.expect(link_elem).to_have_attribute(name="href", value=link)

    @allure.step("Проверка элементов на странице регистрации")
    def check_all_elements(self) -> None:
        self.check_title()
        expect(self.elements.place_link_input).to_have_attribute(
            name="placeholder", value=self.test_data["input_placeholder"]
        )
        expect(self.elements.caption).to_have_text(self.test_data["caption"])
        expect(self.elements.add_email).to_have_text(
            self.test_data["button_email_dropdown"]
        )
        expect(self.elements.signup_button).to_have_text(
            self.test_data["signup_button"]
        )
        self.check_legal_text()
        self.check_legal_links()

    @allure.step("Нажатие на кнопку регистрации")
    def click_signup_button(self, *, with_errors: bool = False) -> Self:
        signup_button = self.elements.signup_button
        signup_button.wait_and_click()
        if with_errors:
            self.check_place_link_validation()
        else:
            expect(signup_button).not_to_be_visible(timeout=30_000)

    @allure.step("Проверка ошибки при регистрации без ссылки на площадку")
    def check_place_link_validation(self) -> Self:
        error = self.elements.place_link_error
        expect(error).to_be_visible()
        expect(error).to_have_text(self.test_data["text_error"])
        return self

    @allure.step("Заполнение ссылки на площадку")
    def fill_place_link(self) -> Self:
        place_link_input = self.elements.place_link_input
        expect(place_link_input).to_be_enabled()
        input_value = get_random_place_link(type_place=self.type_place)
        place_link_input.fill(value=input_value)
        expect(place_link_input).to_have_value(value=input_value)
        return self

    @allure.step("Проверка регистрации площадки")
    def check_place_registration(self) -> None:
        self.click_signup_button(with_errors=True)
        self.fill_place_link()
        self.click_signup_button()
