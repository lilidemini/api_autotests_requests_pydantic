from common.frontend.elements.base_element import BaseElement
from common.frontend.pages.base_page import BasePage


class OrdWidgetElements:
    def __init__(self, parent: BaseElement | BasePage):
        self.title = BaseElement(selector="h1", parent=parent)
        self.country_selector = BaseElement(selector='[data-testid="country-selector"]', parent=parent)
        self.element_by_text = BaseElement(selector='//span[contains(text(), "{text}")]', parent=parent.parent)
        self.element_by_placeholder = BaseElement(selector='[placeholder="{text}"]', parent=parent)
        self.last_name = BaseElement(selector='[data-testid="ord-modal__last-name"]', parent=parent)
        self.first_name = BaseElement(selector='[data-testid="ord-modal__first-name"]', parent=parent)
        self.patronym = BaseElement(selector='[data-testid="ord-modal__patronym"]', parent=parent)
        self.inn = BaseElement(selector='[data-testid="ord-modal__inn"]', parent=parent)
        self.status_message = BaseElement(selector='[data-testid="status-message"]', parent=parent)
        self.creative_text = BaseElement(selector='[data-testid="ord-modal__creative-text"]', parent=parent)
