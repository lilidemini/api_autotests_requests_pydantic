from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.modules.appform.wrong_form_type_module import WrongFormTypeModule


class FirstStepElements:
    def __init__(self, page: BaseElement, lang: str):
        self.title = BaseElement(selector="h1", parent=page)
        self.description_by_text = BaseElement(selector='//p[text()="{text}"]', parent=page)
        self.form_type_title = BaseElement(selector='[data-testid="field-with-label"]', parent=page)
        self.country_title = BaseElement(selector='[for="country"]', parent=page)
        self.label_by_text = BaseElement(
            selector='//*[@data-testid="field-with-label"]//*[text()="{label}"]', parent=page
        )
        self.country_selector = BaseElement(selector='[data-testid="country-selector"]', parent=page)
        self.country = BaseElement(selector='//*[@class="Menu-Text"][text()="{label}"]', parent=page.parent)
        self.country_not_in_list = BaseElement(selector='[data-testid="field-with-label"] a', parent=page)
        self.start_button = BaseElement(selector="button", parent=page)
        self.chat_message = BaseElement(selector='[data-testid="listRef"]', parent=page)
        self.close_chat = BaseElement(selector='[data-test-tag="close app"]', parent=page.parent)
        self.wrong_form_type_module = WrongFormTypeModule(
            selector='[class="Modal-Content"]', parent=page.parent, lang=lang
        )
