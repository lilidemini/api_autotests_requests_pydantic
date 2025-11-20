import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from common.services.test_data import (
    Service,
    ServiceTitle,
)

from distribution_interface.frontend.locators.appform.submit_step import SubmitStepElements
from distribution_interface.frontend.test_data.appform_test_data import AppformTestData
from distribution_interface.frontend.test_data.contracts.contract_info import CONTRACT_INFO_IF_RESIDENT
from distribution_interface.frontend.test_data.contracts.contracts_test_data import AGREEMENT_IF_RESIDENT
from distribution_interface.frontend.utils import read_from_zip


class AppformSubmitStep(BaseElement):
    def __init__(self, selector, parent, lang, is_resident):
        super().__init__(selector, parent)
        self.lang = lang
        self.is_resident = is_resident
        self.test_data = AppformTestData(lang).submit
        self.elements = SubmitStepElements(self)

    @allure.step("Заполнение формы")
    def fill_form(self, services: list[Service]):
        send = (
            self.test_data.send_one_service
            if len(services) == 1
            else self.test_data.send
        )
        button = self.elements.button_by_text.format_selector(text=send)
        expect(button).to_be_visible(timeout=60_000)
        button.click()
        button.wait_for(state="hidden", timeout=60_000)

    @allure.step("Скачивание заявления на заключение договора")
    def check_downloaded_files(self, is_resident):
        with self.parent.page.expect_download() as download_info:
            self.elements.link_by_text.format_selector(
                text=self.test_data.download
            ).click()
        files_content = [
            row.replace(" ", "")
            for row in read_from_zip(path=download_info.value.path())
        ]
        for file_text in files_content:
            for info in CONTRACT_INFO_IF_RESIDENT.get(is_resident):
                assert (
                    info.replace(" ", "") in file_text
                ), f"Информации нет в договоре - {info}"

    @allure.step("Проверка основных элементов шага отправки анкеты")
    def check_base_elements(self, services: list[Service]):
        programs = [
            ServiceTitle.get_service_title(service=service, lang=self.lang).title
            for service in services
        ]
        if len(services) == 1:
            title = self.test_data.title_one_service
            subtitle = self.test_data.subtitle_one_service
            description = self.test_data.description_one_service.format(
                program=programs[0]
            )
            send = self.test_data.send_one_service
        else:
            title = self.test_data.title
            subtitle = self.test_data.subtitle
            description = self.test_data.description.format(
                programs=", ".join([f"«{program}»" for program in programs])
            )
            send = self.test_data.send
        expect(self.elements.title).to_have_text(title)
        expect(self.elements.subtitle).to_have_text(subtitle)
        expect(self.elements.description).to_have_text(description)
        expect(self.elements.button_by_text.format_selector(text=send)).to_be_visible()

    @allure.step("Проверка элементов шага отправки анкеты")
    def check_elements(self, services: list[Service]):
        self.check_base_elements(services)
        for service in services:
            program = ServiceTitle.get_service_title(
                service=service, lang=self.lang
            ).title
            expect(
                self.elements.program_by_text.format_selector(text=program)
            ).to_be_visible()
            expect(
                self.elements.program_by_text.format_selector(text=program)
            ).to_be_checked()
        expect(
            self.elements.link_by_text.format_selector(text=self.test_data.download)
        ).to_be_visible()
        expect(
            self.elements.button_by_text.format_selector(text=self.test_data.back)
        ).to_be_visible()
        assert self.elements.description.elements.link.get_attribute(
            "href"
        ) in AGREEMENT_IF_RESIDENT.get(self.is_resident), "Неверная ссылка на договор"

    @allure.step("Проверка валидации полей")
    def check_validation(self, services: list[Service]):
        send = (
            self.test_data.send_one_service
            if len(services) == 1
            else self.test_data.send
        )
        for service in services:
            program = ServiceTitle.get_service_title(
                service=service, lang=self.lang
            ).title
            self.elements.program_by_text.format_selector(text=program).click()
        self.elements.button_by_text.format_selector(text=send).click()
        expect(
            self.elements.error.format_selector(text=self.test_data.error)
        ).to_be_visible()
