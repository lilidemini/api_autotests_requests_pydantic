from common.frontend.elements.base_element import BaseElement


class RegistrationAddPlaceElements:
    def __init__(self, parent: BaseElement):
        self.title = BaseElement(
            selector='[data-testid="onboarding__platform-registration-heading"]', parent=parent
        )
        self.promo_text = BaseElement(
            selector='[data-testid="onboarding__platform-registration-text"]', parent=parent
        )
        self.link_about_places = BaseElement(selector='[data-testid="registration__signup-button"]', parent=parent)
        self.input_place = BaseElement(selector="#place_link_filed", parent=parent)
        self.input_place_error = BaseElement(selector='[data-testid="registration__place-input-error"]', parent=parent)
        self.place_type_dropdown = BaseElement(selector='[data-testid="registration__places-dropdown"]', parent=parent)
        self.place_type_dropdown_error = BaseElement(
            selector='[data-testid="registration__places-dropdown"]', parent=parent
        )
        self.dropdown_elements = BaseElement(selector=".Menu-Text", parent=parent)
        self.place_type_dropdown_error = BaseElement(
            selector='[data-testid="registration__place-select-error"]', parent=parent
        )
        self.add_email = BaseElement(selector='[data-testid="registration__add-email-button"]', parent=parent)
        self.add_place = BaseElement(selector='[data-testid="registration__signup-button"]', parent=parent)
        self.legal_text = BaseElement(selector='[data-testid="registration__legal-text"]', parent=parent)
