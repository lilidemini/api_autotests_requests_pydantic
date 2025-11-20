import allure

from common.common.base_enums import FormType
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from faker import Faker

from distribution_interface.backend.appform.models import Bank
from distribution_interface.backend.appform.test_data import BIC
from distribution_interface.frontend.locators.appform.payment_details_step import PaymentDetailsStepElements
from distribution_interface.frontend.test_data.appform_test_data import (
    WRONG_NUM,
    AppformTestData,
)


class AppfromPaymentDetailsStep(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.test_data = AppformTestData(lang).payment_details
        self.elements = PaymentDetailsStepElements(self)

    @allure.step("Выбор валюты")
    def fill_currency(self):
        self.elements.field_by_text.format_selector(
            text=self.test_data.currency
        ).click()
        self.elements.currency_options.all_elements()[0].click()

    @allure.step("Выбор типа оплаты")
    def select_non_resident_payment_type(self, index_: int):
        self.elements.button_by_text.format_selector(
            text=self.test_data.payment_types_non_res[index_]
        ).click()

    @allure.step("Заполнение формы нерезидента")
    def fill_non_resident_form(self, data: Bank):
        self.select_non_resident_payment_type(index_=1)
        self.fill_currency()
        self.fill_field(
            self.test_data.account_non_res_required_fields[0], data.account_nr
        )
        self.fill_field(
            self.test_data.account_non_res_required_fields[1], data.swift_code
        )

    @allure.step("Заполнение формы резидента")
    def fill_resident_form(self, data: Bank):
        self.fill_field(self.test_data.bic, data.bic)
        self.fill_field(self.test_data.account, data.account_nr)

    @allure.step("Заполнение формы")
    def fill_form(self, data: Bank, form_type: FormType):
        self.fill_non_resident_form(data) if form_type in (
            FormType.INDIVIDUAL_NON_RES,
            FormType.LEGAL_ENTITY_NON_RES,
        ) else self.fill_resident_form(data)
        self.submit()

    @allure.step("Заполнение поля")
    def fill_field(self, field: str, value: str):
        self.elements.field_by_text.fill_formatted(field, value)

    @allure.step("Сохранение формы")
    def submit(self):
        self.elements.button_by_text.format_selector(
            text=self.test_data.continue_
        ).click()

    @allure.step("Проверка элементов адреса для отправки актов")
    def check_payment_address(self):
        expect(self.elements.same_address_checkbox).to_have_text(
            self.test_data.checkbox
        )
        for field in self.test_data.disabled_fileds:
            expect(
                self.elements.field_by_text.format_selector(text=field).elements.field
            ).to_be_disabled()
        self.elements.same_address_checkbox.click()
        expect(
            self.elements.field_by_text.format_selector(text=self.test_data.extra_field)
        ).to_be_visible()
        for field in self.test_data.disabled_fileds:
            expect(
                self.elements.field_by_text.format_selector(text=field).elements.field
            ).to_be_enabled()

    @allure.step("Проверка элементов выбора валюты")
    def check_currency_fields(self):
        currency_dropdown = self.elements.field_by_text.format_selector(
            text=self.test_data.currency
        )
        expect(currency_dropdown).to_be_visible()
        currency_dropdown.click()
        expect(self.elements.currency_options).to_have_text(
            self.test_data.currency_options
        )

    @allure.step("Проверка элементов выбора типа банковского счета")
    def check_payment_type_non_res(self):
        expect(
            self.elements.field_by_text.format_selector(
                text=self.test_data.payment_type_non_res
            )
        ).to_be_visible()
        for payment_type in self.test_data.payment_types_non_res:
            expect(
                self.elements.button_by_text.format_selector(text=payment_type)
            ).to_be_visible()
        for field in self.test_data.iban_fields:
            expect(
                self.elements.field_by_text.format_selector(text=field)
            ).to_be_visible()
        self.elements.button_by_text.format_selector(
            text=self.test_data.payment_types_non_res[1]
        ).click()
        for field in self.test_data.account_fields_non_res:
            expect(
                self.elements.field_by_text.format_selector(text=field)
            ).to_be_visible()
        for field in self.test_data.disabled_fileds_non_res:
            expect(
                self.elements.field_by_text.format_selector(text=field).elements.field
            ).to_be_disabled()

    @allure.step("Проверка основных элементов шага с заполнением банковских реквизитов")
    def check_base_elements(self):
        self.elements.title.wait_for(state="visible", timeout=30_000)
        expect(self.elements.title).to_have_text(self.test_data.title)
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.continue_)
        ).to_be_visible()
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.back)
        ).to_be_visible()

    @allure.step("Проверка элементов шага с заполнением банковских реквизитов")
    def check_elements(self, form_type: FormType):
        self.check_base_elements()
        if form_type in (FormType.INDIVIDUAL_NON_RES, FormType.LEGAL_ENTITY_NON_RES):
            subtitle = self.test_data.subtitle_non_res
            self.check_currency_fields()
            self.check_payment_type_non_res()
        else:
            subtitle = self.test_data.subtitle
            for field in self.test_data.account_fields:
                expect(
                    self.elements.field_by_text.format_selector(text=field)
                ).to_be_visible()
            self.check_payment_address()
        expect(self.elements.subtitle).to_have_text(subtitle)

    @allure.step("Проверка обязательных полей расчетного счета")
    def check_required_fields(self, fields):
        for field in fields:
            self.elements.field_by_text.format_selector(text=field).fill("")
        self.submit()
        for field in fields:
            self.check_wrong_field_validation(
                field=field, error=self.test_data.required_field
            )

    @allure.step("Проверка ошибки при неверно заполненном БИК")
    def check_wrong_bic_validation(self):
        self.fill_field(self.test_data.bic, WRONG_NUM)
        self.submit()
        self.check_wrong_field_validation(
            field=self.test_data.bic, error=self.test_data.wrong_bic
        )

    @allure.step("Проверка ошибки при неверно заполненном расчетном счете")
    def check_wrong_account_validation(self):
        self.fill_field(self.test_data.bic, BIC)
        self.fill_field(self.test_data.account, str(Faker().random_number(20)))
        self.submit()
        element = self.elements.field_by_text.format_selector(
            text=self.test_data.account
        )
        expect(element.elements.error_msg).to_be_visible()

    @allure.step("Проверка ошибки при неверно заполненном расчетном счете нерезидента")
    def check_wrong_iban_validation(self):
        self.select_non_resident_payment_type(index_=0)
        for field in self.test_data.iban_required_fields:
            self.fill_field(field, WRONG_NUM)
        self.submit()
        self.check_wrong_field_validation(
            field=self.test_data.iban_required_fields[0],
            error=self.test_data.wrong_iban,
        )
        self.check_wrong_field_validation(
            field=self.test_data.iban_required_fields[1],
            error=self.test_data.wrong_swift,
        )

    @allure.step("Проверка ошибки при неверно заполненном поле")
    def check_wrong_field_validation(self, field, error):
        element = self.elements.field_by_text.format_selector(text=field)
        expect(element.elements.error_msg).to_have_text(error)

    @allure.step("Проверка валидации полей")
    def check_validation(self, form_type: FormType):
        if form_type in (FormType.INDIVIDUAL_NON_RES, FormType.LEGAL_ENTITY_NON_RES):
            self.select_non_resident_payment_type(index_=0)
            self.check_required_fields(fields=self.test_data.iban_required_fields)
            self.select_non_resident_payment_type(index_=1)
            self.check_required_fields(
                fields=self.test_data.account_non_res_required_fields
            )
            self.check_wrong_iban_validation()
        else:
            self.check_required_fields(fields=self.test_data.account_required_fields)
            self.check_wrong_bic_validation()
            self.check_wrong_account_validation()
