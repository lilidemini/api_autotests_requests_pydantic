from typing import Self

import allure

from common.common.base_enums import Platform
from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from partner_bloggers.backend.posts.constants import PostStatus
from partner_bloggers.frontend.locators.posts.posts_details import PostsDetailsElements
from partner_bloggers.frontend.test_data.posts.post_card import PostCardTestData
from partner_bloggers.frontend.test_data.posts.posts_test_data import PostsTestData

MAX_VISIBLE_IMAGES = 10


class PostsDetails(BaseElement):
    def __init__(self, selector, parent, post_status: PostStatus, platform: Platform):
        super().__init__(selector, parent)
        self.post_status = post_status
        self.platform = platform
        self.test_data = PostsTestData(self.platform).test_data
        self.post_card = PostCardTestData(self.post_status).test_data
        self.elements = PostsDetailsElements(self)

    @allure.step("Перейти в историю постов")
    def open_posts_history(self) -> Self:
        self.elements.open_posts_history_btn.click()
        return self

    @allure.step("Удалить пост")
    def delete_post(self) -> Self:
        self.elements.action_sheet.wait_and_click()
        delete_btn = self.elements.action_sheet_button_by_text.format_selector(
            text=self.test_data["delete_post_btn"]
        )
        delete_btn.click()
        self.elements.post_delete_modal.check_elements()
        self.elements.post_delete_modal.cancel()
        expect(self.elements.post_delete_modal).not_to_be_visible()
        delete_btn.click()
        self.elements.post_delete_modal.delete()
        return self

    @allure.step("Дублировать пост")
    def duplicate_post(self) -> Self:
        self.elements.action_sheet.click()
        duplicate_btn = self.elements.action_sheet_button_by_text.format_selector(
            text=self.test_data["duplicate_post_btn"]
        )
        duplicate_btn.click()
        return self

    @allure.step("Проверка экшн-шит на детальной странице поста")
    def check_action_sheet(self) -> Self:
        expect(self.elements.action_sheet).to_be_enabled()
        self.elements.action_sheet.click()
        self.elements.action_sheet_buttons.expect_to_have_texts_in_any_order(
            self.post_card.action_sheet_buttons
        )
        return self

    @allure.step("Проверка изображений на детальной странице поста")
    def check_images(self) -> Self:
        expect(self.elements.images_title).to_have_text(self.test_data["images_title"])
        if self.post_status == PostStatus.CREATED:
            expect(self.elements.image_marker_checkbox).to_have_text(
                self.test_data["images_checkbox"]
            )
            expect(self.elements.load_image_btn).to_be_enabled()
        for image in self.elements.images.all_elements():
            image.check_elements(post_status=self.post_status)
        if len(self.elements.images.all_elements()) > MAX_VISIBLE_IMAGES:
            expect(self.elements.more_images_btn).to_be_enabled()
        else:
            expect(self.elements.more_images_btn).not_to_be_visible()
        return self

    @allure.step("Проверка маркировки рекламы на детальной странице поста")
    def check_law_info(self) -> Self:
        expect(self.elements.law_info).to_have_text(self.test_data["law_info"])
        expect(self.elements.law_input).to_be_visible()
        expect(self.elements.law_input).to_have_attribute(
            name="value", value=self.test_data["law_input"]
        )
        expect(self.elements.law_copy_btn).to_be_enabled()
        return self

    @allure.step("Проверка превью поста на детальной странице поста")
    def check_preview(self) -> Self:
        if self.platform == Platform.MOBILE:
            self.elements.label_by_text.format_selector(
                text=self.test_data["preview"]
            ).click()
        expect(self.elements.preview_title).to_have_text(
            self.test_data["preview_title"]
        )
        expect(self.elements.preview_images).to_be_visible()
        expect(self.elements.preview_text).to_be_visible()
        return self

    @allure.step("Проверка кнопки перехода в историю постов")
    def check_open_posts_history_btn(self) -> Self:
        expect(self.elements.open_posts_history_btn).to_be_enabled()
        expect(self.elements.open_posts_history_btn).to_have_text(
            self.test_data["back_to_posts_btn"]
        )
        expect(self.elements.open_posts_history_btn).to_have_attribute(
            name="href", value=self.parent.endpoint[:13]
        )
        return self

    @allure.step("Проверка элементов на детальной странице поста")
    def check_elements(self, place_name: str, links_count: int) -> Self:
        expect(self.elements.title).to_have_text(
            self.test_data["post_details_title"].format(place_name=place_name)
        )
        expect(self.elements.status_block).to_have_count(
            self.test_data["status_block_count"]
        )
        status_blocks = self.elements.status_block.all_elements()
        for block in status_blocks:
            block.check_elements()
        expect(self.elements.post_link).to_have_count(links_count)
        expect(self.elements.post_link_input).to_have_count(links_count)
        self.check_images()
        expect(self.elements.text_gen).to_be_visible()
        self.check_law_info()
        self.check_preview()
        self.check_open_posts_history_btn()
        self.check_action_sheet()
        return self
