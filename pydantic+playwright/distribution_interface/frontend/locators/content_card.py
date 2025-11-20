from common.frontend.elements.base_element import BaseElement


class ContentCardElements:
    def __init__(self, parent: BaseElement):
        self.button = BaseElement(selector="button", parent=parent)
