from common.frontend.elements.base_element import BaseElement


class TopNotificationElements:
    def __init__(self, parent: BaseElement):
        self.message = BaseElement(selector="p", parent=parent)
        self.close = BaseElement(selector="button", parent=parent)
