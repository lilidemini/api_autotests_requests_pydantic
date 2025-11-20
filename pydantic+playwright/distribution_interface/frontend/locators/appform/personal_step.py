from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.elements.simple.field_with_label import FieldWithLabel
from distribution_interface.frontend.modules.appform.no_inn_module import NoInnModule


class PersonalStepElements:
    def __init__(self, page: BaseElement, lang: str):
        self.title = BaseElement(selector="h1", parent=page)
        self.subtitle = BaseElement(selector="//h1//following-sibling::p", parent=page)
        self.labels = BaseElement(selector="label", parent=page)
        self.last_name = FieldWithLabel(selector='//*[@for="last_name"]/ancestor::div[1]', parent=page)
        self.first_name = FieldWithLabel(selector='//*[@for="first_name"]/ancestor::div[1]', parent=page)
        self.patronym = FieldWithLabel(selector='//*[@for="patronym"]/ancestor::div[1]', parent=page)
        self.birth_date = FieldWithLabel(selector='//*[@for="birth_date"]/ancestor::div[1]', parent=page)
        self.passport_series = FieldWithLabel(selector='//*[@for="passport_series"]/ancestor::div[1]', parent=page)
        self.issued_by = FieldWithLabel(selector='//*[@for="issued_by"]/ancestor::div[1]', parent=page)
        self.issue_date = FieldWithLabel(selector='//*[@for="issue_date"]/ancestor::div[1]', parent=page)
        self.issuer_code = FieldWithLabel(selector='//*[@for="issuer_code"]/ancestor::div[1]', parent=page)
        self.legal_address = FieldWithLabel(selector='//*[@for="legal_address"]/ancestor::div[1]', parent=page)
        self.legal_address_apt = FieldWithLabel(selector='//*[@for="legal_address_apt"]/ancestor::div[1]', parent=page)
        self.button_by_text = BaseElement(selector='//span[text()="{text}"]', parent=page)
        self.no_inn_module = NoInnModule(selector='[class="Modal-Content"]', parent=page.parent, lang=lang)
