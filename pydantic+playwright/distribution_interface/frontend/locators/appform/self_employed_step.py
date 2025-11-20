from common.frontend.elements.base_element import BaseElement


class SelfEmployedStepElements:
    def __init__(self, page: BaseElement):
        self.title = BaseElement(selector="h1", parent=page)
        self.field = BaseElement(selector='//div[text()="{text}"]', parent=page)
        self.button_by_text = BaseElement(selector='//span[text()="{text}"]', parent=page)
