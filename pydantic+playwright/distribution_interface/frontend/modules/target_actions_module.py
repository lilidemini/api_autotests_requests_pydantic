import allure

from common.common.waiters import wait_for
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.services.test_data import ServiceTitle
from common.users.db_actions import RETRIES_COUNT

from distribution_interface.frontend.locators.target_actions import TargetActionsElements


class TargetActionsModule(BaseElement):
    def __init__(self, selector, parent, lang) -> None:
        super().__init__(selector, parent)
        self.lang = lang
        self.elements = TargetActionsElements(self)
        self.service_title = ServiceTitle.get_service_title(
            service=self.parent.service, lang=lang
        ).title

    @allure.step("Ожидание загрузки целевых действий")
    def wait_for_loaded(self, text: str):
        to_wait = True
        counter = 0
        while to_wait and counter < RETRIES_COUNT:
            is_visible = wait_for(
                lambda: (
                    self.elements.table_column_by_text.format_selector(
                        text=text
                    ).is_visible()
                    or self.elements.error_button.is_visible()
                ),
                timeout=300,
                strict=False,
            )
            if self.elements.error_button.is_visible():
                self.elements.error_button.click()
            elif is_visible:
                to_wait = False
            counter += 1

    @allure.step("Проверка отображения элементов")
    def check_elements_visibility(self):
        test_data = self.parent.test_data.target_actions
        expect(self.elements.title).to_have_text(test_data["title"])
        for value in test_data["table_values"]:
            self.elements.table.wait_for_element_to_contains_text(text=value)
