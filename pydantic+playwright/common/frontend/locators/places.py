from common.frontend.elements.base_element import BaseElement
from common.frontend.modules.add_place_module import AddPlaceModule
from common.frontend.modules.delete_place_module import DeletePlaceModule
from common.frontend.modules.empty_place_module import EmptyPlaceModule
from common.frontend.pages.base_page import BasePage


class PlaceElements:
    def __init__(self, page: BasePage):
        self.place_heading = BaseElement(
            selector='[data-testid="places__page-heading"]', parent=page
        )
        self.place_add_button = BaseElement(
            selector='[data-testid="places__place-add-button"]', parent=page
        )
        self.empty_place_item = EmptyPlaceModule(
            selector='[data-testid="places__empty-place-item"]', parent=page
        )
        self.delete_place_module = DeletePlaceModule(
            selector='[data-testid="places__place-delete-confirm-content"]', parent=page
        )
        self.add_place_module = AddPlaceModule(selector="div", parent=page)
        self.title_by_text = BaseElement(
            selector='//h1[contains(text(), "{text}")]', parent=page
        )
        self.subtitle_by_text = BaseElement(
            selector='//p//div[contains(text(), "{text}")]', parent=page
        )
        self.button_by_text = BaseElement(
            selector='//button//span[contains(text(), "{text}")]', parent=page
        )
        self.hide_places_button = BaseElement(
            selector='[data-testid="places__show-hidden-places-button"]', parent=page
        )
