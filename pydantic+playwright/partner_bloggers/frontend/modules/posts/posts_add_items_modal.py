from typing import Self

import allure

from common.frontend.elements.base_element import BaseElement
from partner_bloggers.frontend.locators.posts.posts_add_items_modal import PostsAddItemsModalElements
from partner_bloggers.frontend.test_data.posts.posts_test_data import PostsTestData


class PostsAddItemsModal(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.test_data = PostsTestData(self.parent.platform).test_data
        self.elements = PostsAddItemsModalElements(self)

    @allure.step("Создать пост")
    def create_post(self) -> Self:
        self.elements.create_post_btn.click()
        return self
