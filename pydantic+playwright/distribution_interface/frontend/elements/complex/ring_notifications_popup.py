import re

import allure

from common.admin.notifications.models import CreateNotificationModel
from common.admin.notifications.test_data import NotificationsTestData
from common.common.waiters import wait_for
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)

from distribution_interface.frontend.elements.simple.ring_notification import RingNotification
from distribution_interface.frontend.locators.notifications.ring import RingNotificationsElements
from distribution_interface.frontend.test_data.notifications_test_data import RingNotificationsTestData


class RingNotificationsPopup(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = RingNotificationsElements(self)
        self.i18n = RingNotificationsTestData(lang=self.parent.lang).i18n

    def select_option(self, option: str):
        self.elements.options_dropdown.click()
        self.elements.option_by_text.format_selector(text=option).click()

    @allure.step("Проверка отображения элементов")
    def check_elements_visibility(self):
        expect(self.elements.title).to_be_visible()
        expect(self.elements.title).to_have_text(self.i18n["title"])
        expect(self.elements.options_dropdown).to_be_visible()
        self.elements.options_dropdown.click()
        expect(
            self.elements.option_by_text.format_selector(text=self.i18n["hide_read"])
        ).to_be_visible()
        expect(
            self.elements.option_by_text.format_selector(
                text=self.i18n["mark_all_as_read"]
            )
        ).to_be_visible()
        self.elements.options_dropdown.click()

    @allure.step("Проверка кнопок прочтения уведомления")
    def check_mark_as_read_button(self, notification: RingNotification):
        button = notification.elements.button.format_selector(
            text=self.i18n["mark_as_read"]
        )
        button.locator.hover()
        expect(button).to_be_visible()
        button.click()
        expect(
            notification.elements.button.format_selector(
                text=self.i18n["mark_as_not_read"]
            )
        ).to_be_visible()

    @allure.step("Проверка отображения уведомлений")
    def check_notifications(
        self, expected_notifications: list[CreateNotificationModel]
    ):
        expect(self).to_be_visible()
        self.check_elements_visibility()
        for notification in expected_notifications:
            title = notification.__getattribute__(f"title_{self.parent.lang}")
            element = self.elements.notification_by_title.format_selector(text=title)
            expect(element).to_contain_text(title)
            message = notification.__getattribute__(f"message_{self.parent.lang}")
            if notification.params:
                link_data = next(iter(notification.params.items()))
                message = re.sub(r"{|}", "", message).replace(
                    link_data[0], link_data[1].value
                )
            expect(element).to_contain_text(message)
            self.check_mark_as_read_button(notification=element)
            if notification.params:
                element.check_link(expected_notification=notification)

    @allure.step("Проверка отображения уведомлений")
    def check_existing_notifications(
        self, expected_notifications: list[NotificationsTestData]
    ):
        expect(self).to_be_visible()
        for notification in expected_notifications:
            element = self.elements.notification_by_title.format_selector(
                text=notification.value.title
            )
            wait_for(lambda x=element: len(x.all_elements()) > 0)

    @allure.step("Проверка скрытия прочитанных уведомлений")
    def check_hide_read_notifications(
        self, expected_notification: CreateNotificationModel
    ):
        title = expected_notification.__getattribute__(f"title_{self.parent.lang}")
        element = self.elements.notification_by_title.format_selector(text=title)
        expect(element).to_be_visible(timeout=30_000)
        element.elements.button.format_selector(text=self.i18n["mark_as_read"]).click()
        expect(
            element.elements.button.format_selector(text=self.i18n["mark_as_not_read"])
        ).to_be_visible()
        self.select_option(option=self.i18n["hide_read"])
        expect(element).not_to_be_visible()
        self.select_option(option=self.i18n["show_read"])
        expect(element).to_be_visible()

    @allure.step("Проверка помечивания всех уведомлений прочитанными")
    def check_mark_all_read(self, expected_notification: CreateNotificationModel):
        element = self.elements.notification_by_title.format_selector(
            text=expected_notification.__getattribute__(f"title_{self.parent.lang}")
        )
        expect(element).to_be_visible(timeout=30_000)
        self.select_option(option=self.i18n["mark_all_as_read"])
        expect(
            element.elements.button.format_selector(text=self.i18n["mark_as_not_read"])
        ).to_be_visible()
        self.select_option(option=self.i18n["hide_read"])
        assert (
            self.elements.subtitle.text_content() in self.i18n["no_notifications"]
        ), "Текст не равен ожидаемому"
