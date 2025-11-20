from common.frontend.elements.base_element import BaseElement
from partner_bloggers.frontend.elements.post_status_block import PostStatusBlock
from partner_bloggers.frontend.modules.posts.post_delete import PostDeleteModal
from partner_bloggers.frontend.modules.posts.posts_details_images import PostsDetailsImages


class PostsDetailsElements:
    def __init__(self, page: BaseElement):
        self.status_block = PostStatusBlock(
            selector='[data-testid="posts__status-block"]',
            parent=page,
        )
        self.title = BaseElement(selector="h1", parent=page)
        self.post_link = BaseElement(
            selector='[data-testid="posts__post-link"]', parent=page
        )
        self.post_link_input = BaseElement(
            selector='[data-testid="posts__post-link"] input', parent=page
        )
        self.open_post_link_btn = BaseElement(
            selector='[data-testid="posts__open-post-link-btn"]', parent=page
        )
        self.images_title = BaseElement(
            selector='[data-testid="posts__images-title"]', parent=page
        )
        self.image_marker_checkbox = BaseElement(
            selector=".Checkbox-Label", parent=page
        )
        self.images = PostsDetailsImages(
            selector='[data-testid="posts__image-item"]', parent=page
        )
        self.more_images_btn = BaseElement(
            selector='[data-testid="posts__images"] > button', parent=page
        )
        self.load_image_btn = BaseElement(
            selector='[data-testid="posts__images"] > label', parent=page
        )
        self.text_gen = BaseElement(
            selector='[data-testid="posts__text-gen"]', parent=page
        )
        self.law_info = BaseElement(
            selector='[data-testid="posts__advertising-law"] p', parent=page
        )
        self.law_input = BaseElement(
            selector='[data-testid="posts__advertising-law"] input', parent=page
        )
        self.law_copy_btn = BaseElement(
            selector='[data-testid="posts__advertising-law"] input', parent=page
        )
        self.label_by_text = BaseElement(
            selector="label.RadioButton-Radio:has-text('{text}')", parent=page
        )
        self.preview_title = BaseElement(
            selector='[data-testid="posts__preview_title"]', parent=page
        )
        self.preview_images = BaseElement(
            selector='[data-testid="posts__preview_images"]', parent=page
        )
        self.preview_text = BaseElement(
            selector='[data-testid="posts__preview"]', parent=page
        )
        self.open_posts_history_btn = BaseElement(
            selector='[data-testid="posts__actions"] a', parent=page
        )
        self.action_sheet = BaseElement(
            selector='[data-testid="posts__actions"] [class="Dropdown"] button',
            parent=page,
        )
        self.action_sheet_buttons = BaseElement(
            selector='[data-testid="context-menu"] button',
            parent=page,
        )
        self.action_sheet_button_by_text = BaseElement(
            selector='//*[@data-testid="context-menu"]//span[text()="{text}"]',
            parent=page,
        )
        self.post_delete_modal = PostDeleteModal(
            selector=".Modal-Content, .Drawer-Content", parent=page.parent
        )
