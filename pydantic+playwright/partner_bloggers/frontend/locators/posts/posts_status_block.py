from common.frontend.elements.base_element import BaseElement


class PostsStatusBlockElements:
    def __init__(self, page: BaseElement):
        self.title = BaseElement(
            selector='[data-testid="posts__status-block-title"]', parent=page
        )
        self.description = BaseElement(
            selector='[data-testid="posts__status-block-description"]', parent=page
        )
        self.button = BaseElement(selector="button", parent=page)
        self.input = BaseElement(selector="input", parent=page)
