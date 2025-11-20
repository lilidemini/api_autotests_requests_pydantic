from common.frontend.elements.base_element import BaseElement


class PostsDetailsImagesElements:
    def __init__(self, page: BaseElement):
        self.image_item = BaseElement(
            selector='[data-testid="posts__image-item"]', parent=page
        )
        self.image_checkbox = BaseElement(selector="span.Checkbox-Box", parent=page)
        self.image_action_sheet = BaseElement(selector="span.Dropdown", parent=page)
        self.image = BaseElement(selector="img", parent=page)
