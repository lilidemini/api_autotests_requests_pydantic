from common.frontend.pages.root_page import RootPage
from playwright.sync_api import Page


class StatisticsPage(RootPage):
    def __init__(
        self,
        page: Page,
        endpoint: str | None = None,
        lang: str | None = None,
    ) -> None:
        self.endpoint = endpoint or "/v2/newstat/"
        self.page = page
        self.lang = lang
        super().__init__(
            page=self.page,
            endpoint=self.endpoint,
            lang=self.lang,
        )
