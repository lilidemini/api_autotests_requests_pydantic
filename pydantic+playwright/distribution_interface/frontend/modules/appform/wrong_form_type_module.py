import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.backend.appform.models import UnsupportedService
from distribution_interface.frontend.locators.appform.wrong_form_type import WrongFormTypeElements
from distribution_interface.frontend.test_data.appform_test_data import AppformTestData


class WrongFormTypeModule(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.test_data = AppformTestData(lang).first_step_data
        self.elements = WrongFormTypeElements(self)

    @allure.step("Закрытие окна")
    def close(self):
        self.elements.button_by_text.format_selector(
            text=self.test_data.buttons[1]
        ).click()
        self.elements.title.wait_for(state="hidden")

    @allure.step("Проверка списка неподдерживаемых сервисов")
    def check_unsupported_services(self, unsupported_service: UnsupportedService):
        supported = unsupported_service.supported_services
        button = self.elements.button_by_text.format_selector(
            text=self.test_data.buttons[0]
        )
        if supported:
            text = self.test_data.supported_services.format(
                services=", ".join(supported)
            )
            expect(self.elements.supported_subtitle).to_have_text(text)
            expect(button).to_be_enabled()
        else:
            expect(button).to_be_disabled()
        unsupported = unsupported_service.unsupported_services
        text = self.test_data.unsupported_services.format(
            services=", ".join(unsupported)
        )
        expect(self.elements.unsupported_subtitle).to_have_text(text)

    @allure.step("Проверка элементов окна")
    def check_elements(self, unsupported_service: UnsupportedService):
        self.elements.title.wait_for(state="visible")
        expect(self.elements.title).to_have_text(self.test_data.wrong_form_type_title)
        for button in self.test_data.buttons:
            expect(
                self.elements.button_by_text.format_selector(text=button)
            ).to_be_visible()
        self.check_unsupported_services(unsupported_service)
