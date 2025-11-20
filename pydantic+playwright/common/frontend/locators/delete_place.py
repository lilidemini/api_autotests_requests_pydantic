from common.frontend.elements.base_element import BaseElement


class DeletePlaceElements:
    def __init__(self, parent: BaseElement):
        self.place_name = BaseElement(
            selector='[data-testid="places__place-name"]', parent=parent
        )
        self.confirm_button = BaseElement(
            selector='[data-testid="places__place-delete-confirm-button"]',
            parent=parent,
        )
        self.cancel_button = BaseElement(
            selector='[data-testid="places__place-delete-cancel-button"]', parent=parent
        )
