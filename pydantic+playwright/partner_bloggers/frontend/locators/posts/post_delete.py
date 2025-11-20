from common.frontend.elements.base_element import BaseElement


class PostDeleteModalElements:
    def __init__(self, page: BaseElement):
        self.title = BaseElement(selector="h1", parent=page)
        self.subtitle = BaseElement(selector="p", parent=page)
        self.close_btn = BaseElement(
            selector='(//*[@class="Modal-Content"]//button)[1]', parent=page
        )
        self.delete_btn = BaseElement(
            selector='(//*[@class="Modal-Content"]//button)[2]', parent=page
        )
        self.cancel_btn = BaseElement(
            selector='(//*[@class="Modal-Content"]//button)[3]', parent=page
        )
