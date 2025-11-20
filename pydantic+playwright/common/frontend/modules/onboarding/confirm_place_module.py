import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.frontend.locators.onboarding.confirm_place import ConfirmPlaceElements
from common.frontend.test_data.confirm_place_test_data import ConfirmPlaceTestData
from common.places.models import EmptyPlaceStructure
from common.registration.models import TypePlace


class ConfirmPlaceModule(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.test_data = ConfirmPlaceTestData(lang).confirm_place_data
        self.elements = ConfirmPlaceElements(self, lang)

    @allure.step("Проверка заголовка блока подтверждения площадки")
    def check_title(self, place: EmptyPlaceStructure):
        expect(self.elements.title.first_element()).to_have_text(
            self.test_data.confirm_place.format(place_name=place.name)
        )

    @allure.step("Проверка аккордеонов в блоке подтверждения площадки")
    def check_accordions(self):
        self.elements.accordion.check_title(self.test_data.confirm_types)
        self.elements.accordion.check_subtitle(self.test_data.confirm_time)
        self.elements.accordion.first_element().open_accordion()
        self.elements.bot_confirm_module.check_elements()
        self.elements.accordion.first_element().close_accordion()
        self.elements.accordion.last_element().open_accordion()
        self.elements.code_confirm_module.check_elements()
        self.elements.accordion.last_element().close_accordion()

    @allure.step("Проверка элементов при подтверждении площадки специальным кодом")
    def check_elements(self, place: EmptyPlaceStructure):
        expect(self.elements.steps).to_have_text(self.test_data.steps)
        expect(self.elements.generated_code_field).to_be_visible()
        expect(self.elements.place_link).to_have_text(place.name)
        expect(self.elements.confirm_url_field).to_be_visible()
        expect(self.elements.confirm_url_field).to_have_attribute(
            "placeholder", place.name
        )
        expect(self.elements.confirm_button).to_be_enabled()
        expect(self.elements.confirm_button).to_have_text(self.test_data.confirm_button)

    @allure.step("Проверка элементов блока подтверждения площадки")
    def check_elements_visibility(self, place: EmptyPlaceStructure):
        self.check_title(place)
        match place.type_place:
            case TypePlace.YOUTUBE.label | TypePlace.VK_GROUP.label:
                expect(self.elements.description).to_have_text(
                    self.test_data.description
                )
                expect(self.elements.confirm_button).to_be_enabled()
                expect(self.elements.confirm_button).to_have_text(
                    self.test_data.confirm_button
                )
            case TypePlace.TELEGRAM.label:
                self.check_accordions()
            case _:
                self.check_elements(place)
