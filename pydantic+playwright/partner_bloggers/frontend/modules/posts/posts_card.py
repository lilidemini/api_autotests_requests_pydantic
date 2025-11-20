from typing import Self

import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from partner_bloggers.backend.posts.constants import PostStatus
from partner_bloggers.frontend.locators.posts.posts_card import PostsCardElements
from partner_bloggers.frontend.test_data.posts.post_card import (
    POST_URL,
    PostCardTestData,
)
from partner_bloggers.frontend.test_data.posts.posts_test_data import PostsTestData

FOUR_GOODS = 4
MAX_VISIBLE_LINKS = 3


class PostsCard(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.post_status = self.parent.post_status
        self.test_data = PostsTestData(self.parent.platform).test_data
        self.post_card = PostCardTestData(self.post_status).test_data
        self.elements = PostsCardElements(self)

    @allure.step("Открыть детальную страницу поста")
    def open_post_details(self) -> Self:
        self.elements.post_details_btn.click()
        return self

    @allure.step("Проверка кнопки открытия поста по ссылке")
    def check_open_post_link_button(self) -> Self:
        match self.post_status:
            case PostStatus.CREATED:
                expect(self.elements.open_post_link_btn).to_be_disabled()
                expect(self.elements.open_post_link_btn).to_have_text(
                    self.test_data["open_post_link_btn"]
                )
            case PostStatus.APPROVED | PostStatus.IN_PROGRESS:
                post_url = self.elements.post_definition_by_text.format_selector(
                    text=POST_URL
                ).text_content()
                expect(self.elements.open_post_link_btn).to_be_enabled()
                expect(self.elements.open_post_link_btn).to_have_attribute(
                    name="href", value=post_url
                )
        return self

    @allure.step("Проверка рекламных ссылок")
    def check_post_links(self) -> Self:  # TO DO: Add after fix bug DI-10541
        links_count = int(self.elements.post_link_count.text_content())
        if links_count > MAX_VISIBLE_LINKS:
            plural_form = "товара" if links_count == FOUR_GOODS else "товаров"
            expect(self.elements.show_more_links).to_have_text(
                self.test_data["show_more_links"].format(
                    links_count=links_count, plural_form=plural_form
                )
            )
        else:
            expect(self.elements.show_more_links).not_to_be_visible()
        return self

    @allure.step("Проверка элементов карточки поста в истории постов")
    def check_elements(self) -> Self:
        expect(self.elements.post_title).to_be_visible()
        expect(self.elements.post_title).to_contain_text(self.post_card.title)
        expect(self.elements.post_title_icon).to_have_attribute(
            name="data-icon", value=self.post_card.icon
        )
        self.check_open_post_link_button()
        expect(self.elements.post_details_btn).to_be_enabled()
        expect(self.elements.post_details_btn).to_have_text(
            self.test_data["post_details_btn"]
        )
        self.elements.post_definitions.expect_to_have_texts_in_any_order(
            self.post_card.definitions
        )
        if self.post_status != PostStatus.APPROVED:
            self.elements.status_block.check_elements()
        return self
