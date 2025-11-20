from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.elements.simple.field_with_label import FieldWithLabel
from distribution_interface.frontend.modules.appform.company_check_module import CompanyCheckModule


class LegalEntityElements:
    def __init__(self, page: BaseElement, lang: str):
        self.title = BaseElement(selector="h1", parent=page)
        self.subtitle = BaseElement(selector="p", parent=page)
        self.field_by_text = FieldWithLabel(selector='//div[text()="{text}"]/following::div[1]', parent=page)
        self.form_types = BaseElement(selector='[class="Menu-Text"]', parent=page)
        self.tax_options = BaseElement(selector='[class="Radiobox-Text"]', parent=page)
        self.button_by_text = BaseElement(selector='//span[text()="{text}"]', parent=page)
        self.company_check_module = CompanyCheckModule(
            selector='[class="Modal-Content"]', parent=page.parent, lang=lang
        )
