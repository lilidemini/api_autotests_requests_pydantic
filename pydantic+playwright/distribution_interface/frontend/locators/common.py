from common.frontend.elements.base_element import BaseElement

from distribution_interface.frontend.elements.complex.ring_notifications_popup import RingNotificationsPopup
from distribution_interface.frontend.elements.simple.promo_notification import PromoNotification
from distribution_interface.frontend.elements.simple.top_notification import TopNotification


class CommonElements:
    def __init__(self, parent):
        self.side_messages_block = BaseElement(selector=".p-side-messages__container", parent=parent)
        self.side_messages_close = BaseElement(selector='data-testid=["side_message__close-button"]', parent=parent)
        self.wallet = BaseElement(selector='div > a[href="/v2/finance/"]', parent=parent)
        self.promo_notification = PromoNotification(selector='(//*[@class="carousel-row"])[1]', parent=parent)
        self.ring = BaseElement(selector='[title="Уведомления"],[title="Notifications"]', parent=parent)
        self.ring_popup = RingNotificationsPopup(selector='[class*="Popup2_visible"]', parent=parent)
        self.top_notification = TopNotification(selector=".p-top-banner__container", parent=parent)
        self.modal_close_button = BaseElement(selector='[class="Modal-Content"] button', parent=parent)
