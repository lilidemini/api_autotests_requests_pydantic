import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.frontend.locators.onboarding.bot_confirm_place import BotConfirmPlaceElements
from common.frontend.test_data.confirm_place_test_data import ConfirmPlaceTestData

SCREEN_EXAMPLES_COUNT = 5


class BotConfirmPlaceModule(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.test_data = ConfirmPlaceTestData(lang).confirm_place_data
        self.bot_name = ConfirmPlaceTestData(lang).bot_name
        self.elements = BotConfirmPlaceElements(self)

    @allure.step("Проверка примеров экрана")
    def check_screen_examples(self):
        expect(self.elements.screen_example).to_have_count(SCREEN_EXAMPLES_COUNT)
        screen_examples = self.elements.screen_example.all_elements()
        for example_accordion in screen_examples:
            example_accordion.check_title(self.test_data.screen_example)
            example_accordion.open_accordion()
            example_accordion.check_image_visibility()

    @allure.step("Проверка шагов")
    def check_steps(self):
        formatted_steps = [
            step.format(bot_name=self.bot_name) for step in self.test_data.bot_steps
        ]
        expect(self.elements.steps).to_have_text(formatted_steps)

    @allure.step("Проверка элементов при подтверждении площадки ботом")
    def check_elements(self):
        self.check_steps()
        self.check_screen_examples()
        expect(self.elements.bot_name_field).to_have_attribute("value", self.bot_name)
        expect(self.elements.copy_code_button).to_be_enabled()
        expect(self.elements.bot_confirm_rights).to_have_text(
            self.test_data.bot_confirm_rights
        )
        expect(self.elements.bot_confirm_can_do).to_have_text(
            self.test_data.bot_confirm_can_do
        )
        expect(self.elements.confirm_button).to_be_enabled()
        expect(self.elements.confirm_button).to_have_text(self.test_data.confirm_button)
