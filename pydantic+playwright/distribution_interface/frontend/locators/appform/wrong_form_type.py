from common.frontend.elements.base_element import BaseElement


class WrongFormTypeElements:
    def __init__(self, page: BaseElement):
        self.title = BaseElement(selector='//*[contains(text(),"все") or contains(text(),"Not")]', parent=page)
        self.supported_subtitle = BaseElement(
            selector='//*[contains(text(),"Можно") or contains(text(),"can ")]', parent=page
        )
        self.unsupported_subtitle = BaseElement(
            selector='//*[contains(text(),"Нельзя") or contains(text(),"can’t")]', parent=page
        )
        self.button_by_text = BaseElement(selector='//span[text()="{text}"]', parent=page)
