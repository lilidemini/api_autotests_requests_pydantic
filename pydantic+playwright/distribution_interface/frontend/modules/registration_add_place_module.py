import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from faker import Faker
from playwright import sync_api

from distribution_interface.frontend.locators.registration_add_place import RegistrationAddPlaceElements
from distribution_interface.frontend.test_data.add_place_test_data import AddPlaceTestData


class RegistrationAddPlaceModule(BaseElement):
    def __init__(self, selector, parent, lang, service):
        super().__init__(selector, parent)
        self.test_data = AddPlaceTestData(lang=lang, service=service).add_place_data
        self.elements = RegistrationAddPlaceElements(self)

    @allure.step("Заполнение url площадки")
    def filling_place(self, url: str | None = None) -> None:
        input_place = self.elements.input_place
        expect(input_place).to_be_enabled()
        input_value = url if url else Faker().dga()
        input_place.fill(value=input_value)
        expect(input_place).to_have_value(value=input_value)

    @allure.step("Выбор типа площадки")
    def choose_place_type(self):
        self.elements.place_type_dropdown.wait_and_click()
        self.parent.page.get_by_text(text=self.test_data.dropdown_values[1]).click()

    @allure.step("Нажатие на кнопку регистрации")
    def click_submit_button(self, with_errors: list[BaseElement] | None = None):
        button_register = self.elements.add_place
        button_register.wait_and_click()
        if with_errors:
            for element in with_errors:
                with allure.step(f"Проверка получения ошибки для поля {element}"):
                    expect(element).to_be_visible()
                    expect(element).to_have_text(expected=self.test_data.text_error)
            return
        expect(button_register).not_to_be_visible(timeout=30_000)

    @allure.step("Проверка регистрации площадки")
    def check_register_place(self) -> None:
        self.click_submit_button(
            with_errors=[
                self.elements.input_place_error,
                self.elements.place_type_dropdown_error,
            ]
        )
        self.filling_place()
        self.click_submit_button(with_errors=[self.elements.place_type_dropdown_error])
        self.choose_place_type()
        self.click_submit_button()

    @allure.step("Проверка элементов регистрации площадки")
    def check_elements(self):
        expect(self.elements.input_place).to_be_visible(timeout=30_000)
        expect(self.elements.input_place).to_be_enabled()
        expect(self.elements.input_place).to_have_attribute(
            name="placeholder", value=self.test_data.input_placeholder
        )
        expect(self.elements.place_type_dropdown).to_be_enabled()
        expect(self.elements.place_type_dropdown).to_have_text(
            expected=self.test_data.dropdown_placeholder
        )
        self.elements.place_type_dropdown.click()
        expect(self.elements.dropdown_elements).to_have_text(
            expected=self.test_data.dropdown_values
        )
        expect(self.elements.add_email).to_have_text(
            expected=self.test_data.button_email_dropdown
        )
        expect(self.elements.add_place).to_have_text(
            expected=self.test_data.button_add_place
        )

    @allure.step("Проверка юридических текстов на онбординге регистрации")
    def check_legal_text(self) -> None:
        legal_text = self.elements.legal_text
        expect(legal_text).to_have_text(expected=self.test_data.agreement_text)

    @allure.step("Проверка текстов на онбординге регистрации")
    def check_promo_text(self) -> None:
        title = self.elements.title
        expect(title).to_be_visible()
        expect(title).to_have_text(expected=self.test_data.promo_header)
        promo_text = self.elements.promo_text
        expect(promo_text).to_have_text(expected=self.test_data.promo_text)

    @allure.step("Проверка ссылок на онбординге регистрации")
    def check_legal_links(self) -> None:
        for text, link in self.test_data.link_user_agreements_texts:
            link_elem = self.parent.page.get_by_text(text=text)
            sync_api.expect(link_elem.first).to_be_visible()
            sync_api.expect(link_elem).to_have_attribute(name="href", value=link)
