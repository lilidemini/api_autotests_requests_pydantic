from typing import Self

import allure

from common.common.base_enums import Platform
from common.frontend.elements.base_element import expect
from common.frontend.pages.root_page import RootPage
from partner_bloggers.backend.posts.constants import (
    PostStatus,
    ScenarioType,
)
from partner_bloggers.frontend.locators.posts.posts import PostsElements
from partner_bloggers.frontend.test_data.posts.post_card import POST_ID
from partner_bloggers.frontend.test_data.posts.posts_test_data import PostsTestData
from playwright.sync_api import Page


class PostsPage(RootPage):
    def __init__(
        self,
        page: Page,
        scenario_type: ScenarioType | None = None,
        post_status: PostStatus | None = None,
        platform: Platform | None = None,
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
        self.platform = platform
        self.elements = PostsElements(
            self, self.post_status, self.scenario_type, self.platform
        )
        self.test_data = PostsTestData(self.platform).test_data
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
        expect(self.elements.place_on_title).to_have_attribute(
            "title", self.test_data["all_places"]
        )
        return self

    @allure.step("Проверка инпута поиска и фильтров на странице истории постов")
    def check_search_and_filters(self) -> Self:
        expect(self.elements.search_input.first_element()).to_have_attribute(
            name="placeholder", value=self.test_data["input_placeholder"]
        )
        expect(self.elements.selected_filter).to_have_text(
            self.test_data["filters"][self.filter]
        )
        if self.platform == Platform.DESKTOP:
            expect(self.elements.filters).to_have_text(
                list(self.test_data["filters"].values())
            )
        return self

    @allure.step("Проверка элементов на странице истории постов")
    def check_posts_history_elements(self):
        self.check_title()
        self.check_search_and_filters()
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
        deleting_post_id = (
            self.elements.post_card.first_element()
            .elements.post_definition_by_text.format_selector(text=POST_ID)
            .text_content()
        )
        self.elements.post_card.first_element().open_post_details()
        self.elements.post_details.delete_post()
        self.check_title()
        expect(
            self.elements.post_card.first_element().elements.post_title
        ).not_to_have_text(deleting_post_id)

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
        if self.scenario_type == ScenarioType.ST_HOMEPAGE:
            self.elements.add_items.fill_link()
        else:
            self.elements.add_items.select_item_from_search_result()
        expect(self.elements.post_details).to_be_visible()
        return self

    @allure.step("Проверка заглушки об отсутствии постов")
    def check_no_posts_form(self):
        self.check_title()
        self.check_search_and_filters()
        expect(self.elements.title.last_element()).to_have_text(
            self.test_data["no_posts_title"]
        )
