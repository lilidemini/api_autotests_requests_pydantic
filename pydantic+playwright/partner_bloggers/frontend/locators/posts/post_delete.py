from common.frontend.elements.base_element import BaseElement


class PostDeleteModalElements:
    def __init__(self, page: BaseElement):
        self.title = BaseElement(selector="h1", parent=page)
        self.subtitle = BaseElement(selector="p", parent=page)
        self.btn_by_text = BaseElement(
            selector='button:has-text("{text}")', parent=page
        )
