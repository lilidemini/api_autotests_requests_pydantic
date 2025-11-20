import allure

from common.appform.models import (
    CountriesStructure,
    FormTypes,
    SignupType,
)
from common.appform.test_data.form_types_data import FormTypesData
from common.appform.test_data.test_data import RESIDENT_COUNTRY
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.locators.appform.first_step import FirstStepElements
from distribution_interface.frontend.test_data.appform_test_data import AppformTestData


class AppformFirstStepModule(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.test_data = AppformTestData(lang).first_step_data
        self.elements = FirstStepElements(self, lang)

    @allure.step("Заполнение первого шага анкеты")
    def fill_form(
        self, form_type_label: str, country: CountriesStructure | None = None
    ):
        self.elements.label_by_text.format_selector(label=form_type_label).click()
        if form_type_label == FormTypesData.SELF_EMPLOYED_RU.value["label"]:
            return
        if not country:
            return
        self.elements.country_selector.click()
        self.elements.country.format_selector(label=country.label).click()
        if (
            country.id == RESIDENT_COUNTRY.id
            and form_type_label == FormTypesData.INDIVIDUAL_RU.value["label"]
        ):
            description = self.elements.description_by_text.format_selector(
                text=self.test_data.resident_description
            )
            expect(description).to_be_visible()

    @allure.step("Подтверждение первого шага анкеты")
    def submit(self):
        self.elements.start_button.click()

    @allure.step("Проверка элементов первого шага анкеты")
    def check_elements(self, form_types: list[FormTypes]):
        expect(self.elements.title).to_have_text(self.test_data.title)
        expect(
            self.elements.description_by_text.format_selector(
                text=self.test_data.subtitle
            )
        ).to_be_visible()
        self.check_form_type_elements(form_types)
        self.check_country_selector_elements()
        expect(self.elements.start_button).to_be_visible()
        expect(self.elements.start_button).to_have_text(self.test_data.start)
        self.check_chat_if_country_not_in_list()

    @allure.step("Проверка элементов выбора типа сотрудничества")
    def check_form_type_elements(self, form_types: list[FormTypes]):
        form_type_title = self.elements.label_by_text.format_selector(
            label=self.test_data.form_type_title
        )
        expect(form_type_title).to_be_visible()
        for form_type in form_types:
            label = self.elements.label_by_text.format_selector(label=form_type.label)
            expect(label).to_be_visible()

    @allure.step("Проверка элементов выбора страны")
    def check_country_selector_elements(self):
        expect(self.elements.country_title).to_have_text(
            self.test_data.country_selector_title
        )
        expect(self.elements.country_not_in_list).to_be_visible()
        expect(self.elements.country_not_in_list).to_have_text(
            self.test_data.no_country_in_list
        )

    @allure.step("Проверка открытия чата поддержки, если страны нет в списке")
    def check_chat_if_country_not_in_list(self):
        self.elements.country_not_in_list.click()
        frame_text_content = self.parent.wait_for_frame_text_content(
            frame_index=1, selector=self.elements.chat_message.selector
        )
        assert (
            frame_text_content == self.test_data.no_country_in_list
        ), "Чат с поддержкой не появился"
        self.parent.page.reload()

    @allure.step("Проверка выбора неподходящего типа сотрудничества")
    def check_unsupported_services(
        self,
        signup_type_info: SignupType,
        country: CountriesStructure,
        *,
        is_resident: bool
    ):
        unsupported_service = self._get_unsupported_service(
            signup_type_info, is_resident=is_resident
        )
        if unsupported_service:
            unsupported_service = next(iter(unsupported_service))
            form_type = next(
                form_type
                for form_type in signup_type_info.possible_form_types
                if form_type.id == unsupported_service.form_type
            )
            self.fill_form(
                form_type_label=form_type.label,
                country=country,
            )
            self.submit()
            self.elements.wrong_form_type_module.check_elements(unsupported_service)
            self.elements.wrong_form_type_module.close()

    @staticmethod
    def _get_unsupported_service(signup_type_info: SignupType, *, is_resident: bool):
        possible_form_types = [
            form_type.id for form_type in signup_type_info.possible_form_types
        ]
        return [
            service
            for service in signup_type_info.unsupported_services
            if service.form_type in possible_form_types
            and service.unsupported_services
            and service.is_resident == is_resident
        ]
