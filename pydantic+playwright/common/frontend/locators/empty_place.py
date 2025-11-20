from common.frontend.elements.base_element import BaseElement


class EmptyPlaceElements:
    def __init__(self, parent: BaseElement):
        self.place_name = BaseElement(
            selector='[data-testid="places__place-name"]', parent=parent
        )
        self.place_type = BaseElement(
            selector='[data-testid="places__place-type"]', parent=parent
        )
        self.place_link = BaseElement(
            selector='[data-testid="places__place-link"]', parent=parent
        )
        self.hide_button = BaseElement(
            selector='[data-testid="places__place-hide-button"]', parent=parent
        )
        self.status_message = BaseElement(
            selector='[data-testid="status-message"]', parent=parent
        )
        self.status_button = BaseElement(
            selector='[data-testid="places__place-status-button"]', parent=parent
        )
        self.edit_button = BaseElement(
            selector='[data-testid="places__place-name-edit-button"]', parent=parent
        )
        self.edit_input = BaseElement(
            selector='[data-testid="places__place-name-edit-input"]', parent=parent
        )
        self.edit_confirm_button = BaseElement(
            selector='[data-testid="places__place-name-edit-confirm-button"]',
            parent=parent,
        )
        self.edit_cancel_button = BaseElement(
            selector='[data-testid="places__place-name-edit-cancel-button"]',
            parent=parent,
        )
        self.delete_button = BaseElement(
            selector='[data-testid="places__place-delete-button"]', parent=parent
        )
        self.hide_button = BaseElement(
            selector='[data-testid="places__place-hide-button"]:first-of-type',
            parent=parent,
        )
