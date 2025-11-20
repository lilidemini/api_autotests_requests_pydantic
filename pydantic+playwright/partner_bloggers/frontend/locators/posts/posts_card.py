from common.frontend.elements.base_element import BaseElement
from partner_bloggers.backend.posts.constants import PostStatus
from partner_bloggers.frontend.elements.post_status_block import PostStatusBlock


class PostsCardElements:
    def __init__(self, page: BaseElement, post_status: PostStatus):
        self.post_title = BaseElement(
            selector='[data-testid="posts__post-title"]', parent=page
        )
        self.post_title_icon = BaseElement(
            selector='[data-testid="posts__post-title"] > div', parent=page
        )
        self.open_post_link_btn = BaseElement(
            selector='[data-testid="posts__open-post-link-btn"]', parent=page
        )
        self.post_details_btn = BaseElement(
            selector='[data-testid="posts__post-details-btn"]', parent=page
        )
        self.post_definitions = BaseElement(
            selector='[data-testid="posts__post-definition"] span:first-child',
            parent=page,
        )
        self.post_url = BaseElement(
            selector='[data-testid="posts__post-definition"] > div', parent=page
        )
        self.post_url_copy_btn = BaseElement(
            selector='[data-testid="posts__post-definition"] button', parent=page
        )
        self.place_name = BaseElement(
            selector='[data-testid="link-social"]', parent=page
        )
        self.post_link_count = BaseElement(
            selector='[data-testid="posts__post-definition"]:last-child span:last-child',
            parent=page,
        )
        self.post_link = BaseElement(
            selector='[data-testid="posts__post-link"]', parent=page
        )
        self.show_more_links = BaseElement(
            selector='[data-testid="posts__show-more"]', parent=page
        )
        self.status_block = PostStatusBlock(
            selector='[data-testid="posts__status-block"]',
            parent=page,
            post_status=post_status,
        )
