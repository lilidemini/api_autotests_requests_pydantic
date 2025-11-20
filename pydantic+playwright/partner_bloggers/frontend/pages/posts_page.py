from typing import Self

import allure

from common.frontend.elements.base_element import expect
from common.frontend.pages.root_page import RootPage
from partner_bloggers.backend.posts.constants import (
    LinkType,
    PostStatus,
    ScenarioType,
)
from partner_bloggers.frontend.locators.posts.posts import PostsElements
from partner_bloggers.frontend.test_data.posts.posts_test_data import PostsTestData
from playwright.sync_api import Page


class PostsPage(RootPage):
    def __init__(
        self,
        page: Page,
        scenario_type: ScenarioType | None = None,
        post_status: PostStatus | None = None,
        link_type: LinkType | None = None,
    ) -> None:
        self.post_status = post_status or PostStatus.CREATED
        self.filter = (
            "all"
            if self.post_status == PostStatus.CREATED
            else post_status.name.lower()
        )
        self.endpoint = f"/v2/cpa/posts/?statusFilter={self.filter}"
        self.page = page
        self.lang = "ru"
        self.scenario_type = scenario_type or ScenarioType.ST_GOOD
        self.link_type = link_type or LinkType.LT_DEFAULT
        self.elements = PostsElements(
            self, self.post_status, self.scenario_type, self.link_type
        )
        self.test_data = PostsTestData().test_data
        super().__init__(
            page=self.page,
            endpoint=self.endpoint,
            lang=self.lang,
        )

    @allure.step("Проверка заголовка страницы истории постов")
    def check_title(self) -> Self:
        expect(self.elements.title.first_element()).to_have_text(
            self.test_data["title"]
        )
        expect(self.elements.place_on_title).to_have_text(self.test_data["all_places"])
        return self

    @allure.step("Проверка элементов на странице истории постов")
    def check_posts_history_elements(self):
        self.check_title()
        expect(self.elements.search_input.first_element()).to_have_attribute(
            name="placeholder", value=self.test_data["input_placeholder"]
        )
        self.elements.filter.check_tabs(list(self.test_data["filters"].values()))
        self.elements.filter.check_selected_tab(self.test_data["filters"][self.filter])
        self.elements.post_card.first_element().check_elements()

    @allure.step("Проверка элементов на детальной странице поста")
    def check_post_details_elements(self):
        place_name = (
            self.elements.post_card.first_element().elements.place_name.text_content()
        )
        links_count = int(
            self.elements.post_card.first_element().elements.post_link_count.text_content()
        )
        self.elements.post_card.first_element().elements.post_details_btn.click()
        self.elements.post_details.check_elements(place_name, links_count)
        self.elements.post_details.open_posts_history()
        self.check_title()

    @allure.step("Удаление поста")
    def check_post_deleting(self):
        deleting_post_title = (
            self.elements.post_card.first_element().elements.post_title.text_content()
        )
        self.elements.post_card.first_element().open_post_details()
        self.elements.post_details.delete_post()
        self.check_title()
        expect(
            self.elements.post_card.first_element().elements.post_title
        ).not_to_have_text(deleting_post_title)

    @allure.step("Дублирование поста")
    def check_post_duplication(self):
        self.elements.post_card.first_element().open_post_details()
        self.elements.post_details.duplicate_post()
        self.elements.add_items_modal.create_post()
        expect(self.elements.post_details).to_be_visible()

    @allure.step("Создание ссылочного поста")
    def check_link_post_creation(self) -> Self:
        self.elements.add_items.fill_link()
        self.elements.add_items.elements.next_btn.click()
        return self

    @allure.step("Создание поста")
    def check_post_creation(self) -> Self:
        self.elements.sidebar.click_create_post_btn()
        self.elements.select_post_scenario.select_scenario()
        if self.scenario_type == ScenarioType.ST_GOOD:
            self.elements.categories_tooltip.close_categories_tooltip()
        self.elements.add_items.check_elements()
        self.elements.add_items.select_category()
        if self.link_type == LinkType.LT_PARTNER_LINK:
            self.elements.add_items.fill_link()
        else:
            self.elements.add_items.select_item_from_search_result()
        expect(self.elements.post_details).to_be_visible()
        return self

    @allure.step("Проверка заглушки об отсутствии постов")
    def check_no_posts_form(self):
        self.check_title()
        expect(self.elements.search_input).to_have_attribute(
            name="placeholder", value=self.test_data["input_placeholder"]
        )
        self.elements.filter.check_tabs(list(self.test_data["filters"].values()))
        self.elements.filter.check_selected_tab(self.test_data["filters"][self.filter])
        expect(self.elements.title.last_element()).to_have_text(
            self.test_data["no_posts_title"]
        )
