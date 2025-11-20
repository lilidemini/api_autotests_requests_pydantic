from common.frontend.elements.base_element import BaseElement


class PromoNotificationElements:
    def __init__(self, parent: BaseElement):
        self.close_button = BaseElement(selector='(//*[@data-testid="side_message__close-button"])[1]', parent=parent)
        self.link = BaseElement(selector='[href="{text}"]', parent=parent)
