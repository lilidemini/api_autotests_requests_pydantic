from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.elements.simple.ring_notification import RingNotification


class RingNotificationsElements:
    def __init__(self, parent: BaseElement):
        self.title = BaseElement(selector="h2", parent=parent)
        self.options_dropdown = BaseElement(selector=".Dropdown", parent=parent)
        self.option_by_text = BaseElement(
            selector='//*[@data-testid="context-menu"]//span[text()="{text}"]', parent=parent
        )
        self.notification_by_title = RingNotification(selector='//h3[text()="{text}"]/ancestor::li', parent=parent)
        self.subtitle = BaseElement(selector="p", parent=parent)
