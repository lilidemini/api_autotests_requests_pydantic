from common.frontend.elements.base_element import BaseElement


class AccordionElements:
    def __init__(self, parent: BaseElement):
        self.toggle_button = BaseElement(selector="> button", parent=parent)
        self.title = BaseElement(
            selector='> button > [data-testid="accordion__title"]', parent=parent
        )
        self.subtitle = BaseElement(
            selector='> button > [data-testid="accordion__subtitle"]', parent=parent
        )
        self.section = BaseElement(selector="> section", parent=parent)
        self.image = BaseElement(selector="section img", parent=parent)
