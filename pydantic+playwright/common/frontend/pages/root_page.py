import re

from typing import Self

import allure

from common.admin.notifications.models import CreateNotificationModel
from common.admin.notifications.test_data import NotificationsTestData
from common.frontend.elements.base_element import expect
from common.frontend.pages.base_page import BasePage
from playwright.sync_api import Page

from distribution_interface.frontend.locators.common import CommonElements


class RootPage(BasePage):
    def __init__(
        self,
        page: Page,
        endpoint: str | None = None,
        lang: str | None = None,
    ) -> None:
        self.endpoint = endpoint
        self.page = page
        self.lang = lang
        super().__init__(
            page=self.page,
            endpoint=self.endpoint,
            lang=self.lang,
        )
        self.common_elements = CommonElements(self)

    @allure.step("Переход на страницу с закрытием подсказок")
    def open_page(self, *, without_side_messages: bool = True) -> Self:
        self.open()
        if without_side_messages:
            self.close_side_message()
        return self

    @allure.step("Закрытие всплывающих уведомлений")
    def close_side_message(self):
        side_messages_block = self.common_elements.side_messages_block.locator
        side_messages_block.evaluate("e => e.remove()")

    @allure.step("Закрытие промо уведомления")
    def close_promo_notification(self) -> Self:
        expect(self.common_elements.promo_notification).to_be_visible(timeout=60_000)
        self.common_elements.promo_notification.elements.close_button.click()
        return self

    @allure.step("Закрытие уведомления над шапкой")
    def close_top_notification(self) -> Self:
        expect(self.common_elements.top_notification).to_be_visible(timeout=60_000)
        self.common_elements.top_notification.elements.close.click()
        return self

    @allure.step("Проверка отображения кошелька")
    def check_wallet_visibility(self):
        expect(self.common_elements.wallet).to_be_visible(timeout=60_000)

    @allure.step("Проверка отображения кошелька")
    def check_wallet_value(self, value: str):
        self.check_wallet_visibility()
        expect(self.common_elements.wallet).to_have_text(value.replace(".", ","))

    @allure.step("Проверка отображения уведомления")
    def check_notification(self, expected_notification: NotificationsTestData) -> Self:
        expect(self.common_elements.promo_notification).to_be_visible(timeout=60_000)
        expect(self.common_elements.promo_notification).to_contain_text(
            expected_notification.value.title
        )
        for message in expected_notification.value.message:
            expect(self.common_elements.promo_notification).to_contain_text(message)
        return self

    @allure.step("Проверка отображения уведомления")
    def check_promo_notification(
        self, expected_notification: CreateNotificationModel | NotificationsTestData
    ) -> Self:
        expect(self.common_elements.promo_notification).to_be_visible(timeout=60_000)
        if isinstance(expected_notification, CreateNotificationModel):
            _title = expected_notification.__getattribute__(f"title_{self.lang}")
            message = expected_notification.__getattribute__(f"message_{self.lang}")
            if expected_notification.params:
                link_data = next(iter(expected_notification.params.items()))
                message = re.sub(r"{|}", "", message).replace(
                    link_data[0], link_data[1].value
                )
            _messages = [message]
        else:
            _title = expected_notification.value.title
            _messages = expected_notification.value.message
        expect(self.common_elements.promo_notification).to_contain_text(_title)
        for message in _messages:
            expect(self.common_elements.promo_notification).to_contain_text(message)
        return self

    @allure.step("Проверка отсутствия уведомления")
    def check_no_promo_notification(self):
        expect(self.common_elements.promo_notification).not_to_be_visible()

    @allure.step("Проверка отображения уведомления в колокольчике")
    def check_ring_notification(
        self,
        expected_notifications: list[CreateNotificationModel | NotificationsTestData],
    ) -> Self:
        expect(self.common_elements.ring).to_be_visible(timeout=60_000)
        if isinstance(expected_notifications[0], CreateNotificationModel):
            self.common_elements.ring.wait_for_element_to_have_text(
                text=str(len(expected_notifications))
            )
            self.common_elements.ring.click()
            self.common_elements.ring_popup.check_notifications(
                expected_notifications=expected_notifications
            )
        else:
            self.common_elements.ring.click()
            self.common_elements.ring_popup.check_existing_notifications(
                expected_notifications=expected_notifications
            )
        return self

    @allure.step("Проверка скрытия прочитанных уведомлений в колокольчике")
    def check_hide_read_ring_notifications(
        self, expected_notification: CreateNotificationModel
    ):
        self.common_elements.ring.click()
        self.common_elements.ring_popup.check_hide_read_notifications(
            expected_notification=expected_notification
        )

    @allure.step("Проверка отметки всех уведомлений прочитанными в колокольчике")
    def check_mark_all_read_ring_notifications(
        self, expected_notifications: list[CreateNotificationModel]
    ):
        self.common_elements.ring.click()
        self.common_elements.ring_popup.check_mark_all_read(
            expected_notification=expected_notifications[0]
        )

    @allure.step("Проверка отображения уведомления над шапкой")
    def check_top_notification(
        self, expected_notification: CreateNotificationModel
    ) -> Self:
        expect(self.common_elements.top_notification).to_be_visible(timeout=60_000)
        self.common_elements.top_notification.check_notification(
            expected_notification=expected_notification
        )
        return self

    @allure.step("Проверка отображения ссылки в промо уведомлении")
    def check_link_in_promo_notification(
        self, expected_notification: CreateNotificationModel
    ):
        self.common_elements.promo_notification.check_link(
            expected_notification=expected_notification
        )
