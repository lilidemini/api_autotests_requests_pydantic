import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from partner_bloggers.backend.posts.constants import PostStatus
from partner_bloggers.frontend.locators.posts.posts_status_block import PostsStatusBlockElements
from partner_bloggers.frontend.test_data.posts.status_block import StatusBlockTestData


class PostStatusBlock(BaseElement):
    def __init__(self, selector, parent, post_status: PostStatus):
        super().__init__(selector, parent)
        self.test_data = StatusBlockTestData(post_status).test_data
        self.elements = PostsStatusBlockElements(self)
        self.post_status = post_status

    @allure.step("Проверка блока статуса поста")
    def check_elements(self):
        expect(self.elements.title).to_have_text(self.test_data.title)
        match self.post_status:
            case PostStatus.CREATED:
                expect(self.elements.button).to_be_disabled()
                expect(self.elements.button).to_have_text(self.test_data.button)
                expect(self.elements.input).to_have_attribute(
                    "placeholder", self.test_data.input
                )
            case PostStatus.IN_PROGRESS:
                expect(self.elements.description).to_have_text(
                    self.test_data.description
                )
            case PostStatus.REJECTED:
                expect(self.elements.input).to_have_attribute(
                    "placeholder", self.test_data.input
                )
