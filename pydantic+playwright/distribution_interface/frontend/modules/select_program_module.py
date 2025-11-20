from typing import Self

import allure

from common.frontend.elements.base_element import BaseElement
from common.services.test_data import (
    Service,
    ServiceTitle,
)

from distribution_interface.frontend.locators.select_program import SelectProgramElements
from distribution_interface.frontend.test_data.program_test_data import ProgramsTestData


class SelectProgramModule(BaseElement):
    def __init__(self, selector, parent, lang) -> None:
        super().__init__(selector, parent)
        self.lang = lang
        self.elements = SelectProgramElements(
            self, lang=lang, service=self.parent.service
        )
        self.test_data = ProgramsTestData(lang, self.parent.service).programs_data
        self.service_title = ServiceTitle.get_service_title(
            service=self.parent.service, lang=lang
        ).title

    @allure.step("Выбор программы")
    def select_program(self):
        self.elements.program_button.format_selector(
            service_title=self.service_title
        ).click()

    @allure.step("Подключение программы")
    def connect_to_program(self):
        self.select_program()
        if self.parent.service.is_trial(self.parent.service):
            self.elements.confirm_selection_module.check_elements_visibility()
            self.elements.confirm_selection_module.confirm_selection()
            self.elements.confirm_selection_module.elements.title.wait_for(
                state="hidden"
            )

    @allure.step("Проверка отображения элементов")
    def check_elements_visibility(self) -> Self:
        programs = self.elements.programs
        programs.wait_for_elements_count(count=len(Service.get_actual_services()))
        assert [
            program.get_attribute("alt") for program in programs.all()
        ] == ServiceTitle.get_actual_services_titles(self.lang)
        return self
