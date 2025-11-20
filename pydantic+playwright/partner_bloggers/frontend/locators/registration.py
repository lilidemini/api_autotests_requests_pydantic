from common.frontend.elements.base_element import BaseElement
from common.frontend.pages.base_page import BasePage


class PartnerBloggersRegistrationElements:
    def __init__(self, page: BasePage):
        self.title = BaseElement(
            selector='[data-testid="onboarding__platform-registration-heading"]',
            parent=page,
        )
        self.caption = BaseElement(
            selector='[data-testid="field-with-label"] div span', parent=page
        )
        self.place_link_input = BaseElement(selector="#place_link_filed", parent=page)
        self.place_link_error = BaseElement(
            selector='[data-testid="registration__place-input-error"]', parent=page
        )
        self.add_email = BaseElement(
            selector='[data-testid="registration__add-email-button"]', parent=page
        )
        self.signup_button = BaseElement(
            selector='[data-testid="registration__signup-button"]', parent=page
        )
        self.legal_text = BaseElement(
            selector='[data-testid="registration__legal-text"]', parent=page
        )
