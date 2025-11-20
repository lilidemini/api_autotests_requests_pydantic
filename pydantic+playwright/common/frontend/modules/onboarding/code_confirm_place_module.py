import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.frontend.locators.onboarding.code_confirm_place import CodeConfirmPlaceElements
from common.frontend.test_data.confirm_place_test_data import ConfirmPlaceTestData

SCREEN_EXAMPLES_COUNT = 3


class CodeConfirmPlaceModule(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.test_data = ConfirmPlaceTestData(lang).confirm_place_data
        self.elements = CodeConfirmPlaceElements(self)

    @allure.step("Проверка примеров экрана")
    def check_screen_examples(self):
        expect(self.elements.screen_example).to_have_count(SCREEN_EXAMPLES_COUNT)
        screen_examples = self.elements.screen_example.all_elements()
        for example_accordion in screen_examples:
            example_accordion.check_title(self.test_data.screen_example)
            example_accordion.open_accordion()
            example_accordion.check_image_visibility()

    @allure.step("Проверка элементов при подтверждении площадки кодом")
    def check_elements(self):
        expect(self.elements.steps).to_have_text(self.test_data.code_steps)
        expect(self.elements.generated_code_field).to_be_visible()
        expect(self.elements.copy_code_button).to_be_enabled()
        self.check_screen_examples()
        expect(self.elements.confirm_button).to_be_enabled()
        expect(self.elements.confirm_button).to_have_text(self.test_data.confirm_button)
