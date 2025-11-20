import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.backend.onboarding.common.test_data.tile_states import MarketTileStates
from distribution_interface.frontend.locators.program_card import ProgramCardElements


class ProgramCard(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = ProgramCardElements(self)

    @allure.step("Проверка статуса программы")
    def check_status_message(self, status: str):
        expect(self.elements.program_card_status).to_be_visible()
        expect(self.elements.program_card_status).to_have_text(status)

    @allure.step("Проверка основной кнопки с инструментом")
    def check_action_button(self, instrument: MarketTileStates):
        expect(self.elements.card_action_button).to_be_visible()
        expect(self.elements.card_action_button).to_have_text(
            instrument.value.action.caption
        )

    @allure.step("Проверка списка инструментов")
    def check_options(self, instruments: list[MarketTileStates]):
        self.elements.open_dropdown_button.click()
        expect(self.elements.dropdown_options).to_have_count(len(instruments))
        assert self.elements.dropdown_options.locator.all_text_contents() == [
            instrument.value.action.caption for instrument in instruments
        ], "Список инструментов не соответствует ожидаемому"
