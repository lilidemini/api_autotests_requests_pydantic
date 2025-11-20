from typing import Self

import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from partner_bloggers.backend.posts.constants import PostStatus
from partner_bloggers.frontend.locators.posts.posts_images import PostsDetailsImagesElements
from partner_bloggers.frontend.test_data.posts.posts_test_data import PostsTestData


class PostsDetailsImages(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = PostsDetailsImagesElements(self)
        self.test_data = PostsTestData(self.parent.platform).test_data

    @allure.step("Проверка элементов изображений поста")
    def check_elements(self, post_status: PostStatus) -> Self:
        if post_status == PostStatus.CREATED:
            expect(self.elements.image_checkbox).to_be_enabled()
        expect(self.elements.image_action_sheet).to_be_enabled()
        expect(self.elements.image).to_be_visible()
        return self
