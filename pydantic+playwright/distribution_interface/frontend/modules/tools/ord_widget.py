import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from faker import Faker

from distribution_interface.frontend.locators.tools.ord_widget import OrdWidgetElements
from distribution_interface.frontend.test_data.tools.ord_widget_test_data import OrdWidgetTestData

fake = Faker(["ru_RU"])


class OrdWidget(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.elements = OrdWidgetElements(self)
        self.i18n = OrdWidgetTestData(lang).i18n
        self.test_data = OrdWidgetTestData(lang).test_data

    @allure.step("Заполняем анкету в модалке ОРД (Физик резидент)")
    def fill_ord_widget_info(self):
        self.fill_in_russian_citizenship()
        self.click_continue_button()
        self.fill_in_name_and_inn()
        self.click_continue_button()
        self.fill_in_creative_data()
        self.click_continue_button()

    @allure.step("Заполняем первый шаг анкеты в модалке ОРД (Физик резидент)")
    def fill_in_russian_citizenship(self):
        country_field = self.elements.country_selector
        expect(country_field).to_have_attribute(
            "placeholder", self.i18n["select_your_citizenship"]
        )
        country_field.click()
        self.elements.element_by_text.format_selector(
            text=self.i18n["russia"]
        ).wait_and_click()
        self.elements.element_by_text.format_selector(
            text=self.i18n["individual"]
        ).wait_and_click()

    @allure.step("Нажимаем кнопку Продолжить")
    def click_continue_button(self):
        self.elements.element_by_text.format_selector(
            text=self.i18n["continue"]
        ).click()

    @allure.step("Заполняем второй шаг анкеты в модалке ОРД (ФИО + ИНН)")
    def fill_in_name_and_inn(self):
        self.elements.last_name.fill(fake.last_name())
        self.elements.first_name.fill(fake.first_name())
        self.elements.patronym.fill(fake.middle_name())
        self.elements.inn.fill(self.test_data["inn"])

    @allure.step("Заполняем данные про креатив")
    def fill_in_creative_data(self):
        description = self.elements.element_by_placeholder.format_selector(
            text=self.i18n["adv_object_description"]
        )
        description.fill(fake.sentence())
        self.click_continue_button()
        expect(self.elements.status_message).to_have_text(
            self.i18n["you_need_to_add_text_or_media_of_creative"]
        )
        self.elements.element_by_text.format_selector(
            text=self.i18n["add_creative_text"]
        ).click()
        self.elements.creative_text.fill(fake.sentence())
