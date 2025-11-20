from common.frontend.elements.base_element import BaseElement


class AddPlaceElements:
    def __init__(self, parent: BaseElement):
        self.confirm_button = BaseElement(
            selector='[data-testid="places__add-place-confirm-button"]', parent=parent
        )
        self.cancel_button = BaseElement(
            selector='[data-testid="places__add-place-cancel-button"]', parent=parent
        )
        self.type_select = BaseElement(
            selector='[data-testid="places__add-place-type-select"]', parent=parent
        )
        self.place_type = BaseElement(
            selector='//span[contains(text(), "{text}")]', parent=parent
        )
        self.place_link = BaseElement(selector="#add_place_link", parent=parent)
        self.place_name = BaseElement(selector="#add_place_name", parent=parent)
