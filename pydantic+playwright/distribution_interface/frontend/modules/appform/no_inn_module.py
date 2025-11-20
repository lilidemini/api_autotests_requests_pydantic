import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.locators.appform.no_inn_module import NoInnElements
from distribution_interface.frontend.test_data.appform_test_data import (
    NALOG_RU_LINK,
    AppformTestData,
)


class NoInnModule(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.test_data = AppformTestData(lang).personal_step_data
        self.elements = NoInnElements(self)

    @allure.step("Закрытие окна")
    def close(self):
        self.elements.button_by_text.format_selector(
            text=self.test_data.recheck_data
        ).click()
        expect(self.elements.title).not_to_be_visible()

    @allure.step("Проверка элементов окна")
    def check_elements(self):
        self.elements.title.wait_for(state="visible")
        expect(self.elements.title).to_have_text(self.test_data.no_inn_title)
        expect(self.elements.subtitle).to_have_text(self.test_data.no_inn_subtitle)
        recheck_data = self.elements.button_by_text.format_selector(
            text=self.test_data.recheck_data
        )
        expect(recheck_data).to_be_visible()
        get_inn_button = self.elements.button_by_text.format_selector(
            text=self.test_data.get_inn
        )
        expect(get_inn_button).to_be_visible()
        expect(get_inn_button).to_have_attribute("href", NALOG_RU_LINK)
