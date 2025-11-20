from common.frontend.elements.base_element import BaseElement


class NoInnElements:
    def __init__(self, page: BaseElement):
        self.title = BaseElement(selector='//div[contains(text(),"Не") or contains(text(),"INN")]', parent=page)
        self.subtitle = BaseElement(selector='//div[contains(text(),"В") or contains(text(),"TIN")]', parent=page)
        self.button_by_text = BaseElement(selector='//span[text()="{text}"]/ancestor::a', parent=page)
