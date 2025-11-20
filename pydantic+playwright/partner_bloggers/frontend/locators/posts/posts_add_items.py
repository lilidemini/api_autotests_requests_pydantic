from common.frontend.elements.base_element import BaseElement
from partner_bloggers.frontend.modules.posts.posts_add_items_modal import PostsAddItemsModal


class PostsAddItemsElements:
    def __init__(self, page: BaseElement):
        self.title = BaseElement(selector="h1", parent=page)
        self.search_input = BaseElement(selector="input", parent=page)
        self.categories = BaseElement(
            selector='[data-tooltip-anchor="cpa-gen__categories-list"]', parent=page
        )
        self.category = BaseElement(
            selector='(//*[@data-tooltip-anchor="cpa-gen__categories-list"]//button)[2]',
            parent=page,
        )
        self.search_result_title = BaseElement(
            selector='[data-testid="posts__search-results-title"]', parent=page
        )
        self.select_item_btn = BaseElement(
            selector='[data-testid="posts__select-item-btn"]',
            parent=page,
        )
        self.add_items_modal = PostsAddItemsModal(
            selector="div.Modal-Content, div.Drawer-Content", parent=page.parent
        )
        self.shop_link = BaseElement(
            selector='[data-testid="posts__search-results-item"] a', parent=page
        )
        self.next_btn = BaseElement(
            selector='[data-testid="posts__next-btn"]', parent=page
        )
