import time

import allure
import playwright

from common.common.waiters import wait_for
from playwright.sync_api import Page

from distribution_interface.frontend.constants import DEFAULT_RETRIES


class BasePage:
    def __init__(
        self,
        page: Page,
        endpoint: str,
        lang: str | None = None,
    ) -> None:
        self.endpoint = endpoint
        self.lang = lang or "ru"
        self.page = page
        self.locator = self.page.locator

    def open(self):
        with allure.step(f"Переход на страницу {self.endpoint}"):
            self.page.goto(self.endpoint)

    @allure.step("Ожидание прогрузки контента окна")
    def wait_for_frame_text_content(
        self, frame_index: int, selector: str
    ) -> str | None:
        retries = 0
        wait_for(lambda: len(self.page.frames) > frame_index)
        while retries < DEFAULT_RETRIES:
            try:
                return self.page.frames[frame_index].text_content(selector=selector)
            except playwright.sync_api.Error:
                time.sleep(2)
                retries += 1
        return None
