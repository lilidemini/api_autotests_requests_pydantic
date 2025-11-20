from common.frontend.elements.base_element import BaseElement


class SidebarElements:
    def __init__(self, page: BaseElement):
        self.create_post_btn = BaseElement(selector="span.button__text", parent=page)
