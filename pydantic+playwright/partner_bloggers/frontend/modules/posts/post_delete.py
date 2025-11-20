from typing import Self

import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from partner_bloggers.frontend.locators.posts.post_delete import PostDeleteModalElements
from partner_bloggers.frontend.test_data.posts.posts_test_data import PostsTestData


class PostDeleteModal(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.test_data = PostsTestData(self.parent.platform).test_data
        self.elements = PostDeleteModalElements(self)

    @allure.step("Отменить удаление поста")
    def cancel(self) -> Self:
        cancel_btn = self.elements.btn_by_text.format_selector(
            text=self.test_data["cancel_btn"]
        )
        cancel_btn.click()
        return self

    @allure.step("Удалить пост")
    def delete(self) -> Self:
        delete_btn = self.elements.btn_by_text.format_selector(
            text=self.test_data["delete_btn"]
        )
        delete_btn.click()
        return self

    @allure.step("Проверка элементов в модалке подтверждения удаления поста")
    def check_elements(self) -> Self:
        expect(self.elements.title).to_have_text(
            self.test_data["deleting_post_modal_title"]
        )
        expect(self.elements.subtitle).to_have_text(
            self.test_data["deleting_post_modal_subtitle"]
        )
        expect(
            self.elements.btn_by_text.format_selector(text=self.test_data["cancel_btn"])
        ).to_be_enabled()
        expect(
            self.elements.btn_by_text.format_selector(text=self.test_data["delete_btn"])
        ).to_be_enabled()
        return self
