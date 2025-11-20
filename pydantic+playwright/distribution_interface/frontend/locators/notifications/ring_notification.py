from common.frontend.elements.base_element import BaseElement


class RingNotificationElements:
    def __init__(self, parent: BaseElement):
        self.title = BaseElement(selector="h3", parent=parent)
        self.button = BaseElement(selector='//button[@title="{text}"]', parent=parent)
        self.link = BaseElement(selector='[href="{text}"]', parent=parent)
