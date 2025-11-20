from common.frontend.elements.base_element import BaseElement


class PostsCategoriesTooltipElements:
    def __init__(self, page: BaseElement):
        self.close_tooltip_btn = BaseElement(selector="button", parent=page)
