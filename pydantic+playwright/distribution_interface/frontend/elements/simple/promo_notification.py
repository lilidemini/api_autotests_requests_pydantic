import allure

from common.admin.notifications.models import CreateNotificationModel
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.locators.notifications.promo import PromoNotificationElements


class PromoNotification(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = PromoNotificationElements(self)

    @allure.step("Проверка ссылки")
    def check_link(self, expected_notification: CreateNotificationModel):
        link_data = next(iter(expected_notification.params.values()))
        expect(self.elements.link.format_selector(text=link_data.href)).to_be_visible()
