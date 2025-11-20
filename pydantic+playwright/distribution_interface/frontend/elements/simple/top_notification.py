import allure

from common.admin.notifications.models import CreateNotificationModel
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.locators.notifications.top import TopNotificationElements


class TopNotification(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = TopNotificationElements(self)

    @allure.step("Проверка текста уведомления")
    def check_notification(self, expected_notification: CreateNotificationModel):
        title = expected_notification.__getattribute__(f"title_{self.parent.lang}")
        message = expected_notification.__getattribute__(f"message_{self.parent.lang}")
        expect(self.elements.message).to_have_text(f"{title} {message}")
