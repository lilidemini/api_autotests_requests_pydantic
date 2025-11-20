from common.frontend.elements.base_element import BaseElement


class PostsAddItemsModalElements:
    def __init__(self, page: BaseElement):
        self.title = BaseElement(selector="h1", parent=page)
        self.create_post_btn = BaseElement(
            selector='[data-testid="posts__create-post-btn"]', parent=page
        )
