from typing import Self

import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.services.test_data import (
    Service,
    ServiceTitle,
)

from distribution_interface.frontend.locators.confirm_program_selection import ConfirmProgramSelectionElements
from distribution_interface.frontend.test_data.program_test_data import ProgramsTestData


class ConfirmProgramSelectionModule(BaseElement):
    def __init__(self, selector, parent, lang: str, service: Service) -> None:
        super().__init__(selector, parent)
        self.elements = ConfirmProgramSelectionElements(self)
        self.test_data = ProgramsTestData(lang, service).programs_data
        self.service_title = ServiceTitle.get_service_title(
            service=service, lang=lang
        ).title

    @allure.step("Подтверждение выбора программы")
    def confirm_selection(self) -> Self:
        self.elements.continue_button.click()
        return self

    @allure.step("Проверка отображения элементов")
    def check_elements_visibility(self) -> Self:
        expect(self.elements.title).to_have_text(
            self.test_data.connect_to_program.format(service_title=self.service_title)
        )
        expect(self.elements.comment).to_have_text(
            self.test_data.agreement.format(service_title=self.service_title)
        )
        expect(self.elements.close_button).to_be_visible()
        expect(self.elements.continue_button).to_be_visible()
        return self
