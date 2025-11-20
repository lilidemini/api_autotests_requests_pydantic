from common.frontend.elements.base_element import BaseElement


class SidebarElements:
    def __init__(self, page: BaseElement):
        self.create_post_btn = BaseElement(selector="span.button__text", parent=page)
        self.open_sidebar_btn = BaseElement(
            selector="div.p-mobile-menu__button", parent=page.parent
        )
        self.sidebar = BaseElement(selector="ul.a-navigation", parent=page.parent)
