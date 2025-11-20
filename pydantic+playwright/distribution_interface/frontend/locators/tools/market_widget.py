from common.frontend.elements.base_element import BaseElement


class MarketWidgetElements:
    def __init__(self, parent: BaseElement):
        self.url_field = BaseElement(selector='[inputmode="url"]', parent=parent)
        self.place_select = BaseElement(selector=".Select2 button", parent=parent)
        self.place_by_name = BaseElement(
            selector='//div[@role="listbox"]//*[contains(text(), "{name}")]', parent=parent
        )
        self.get_ord_token_button = BaseElement(selector='(//a[@type="button"])[1]', parent=parent)
        self.button_by_text = BaseElement(selector='//span[contains(text(), "{text}")]', parent=parent)
        self.element_by_text = BaseElement(selector='//*[contains(text(), "{text}")]', parent=parent)
        self.element_by_placeholder = BaseElement(selector='[placeholder="{text}"]', parent=parent)
