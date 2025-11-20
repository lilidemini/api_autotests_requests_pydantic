from common.frontend.elements.base_element import BaseElement


class ConfirmProgramSelectionElements:
    def __init__(self, parent: BaseElement):
        self.title = BaseElement(selector='//*[@class="Modal-Content"]//h1', parent=parent)
        self.close_button = BaseElement(selector='(//*[@class="Modal-Content"]//button)[1]', parent=parent)
        self.continue_button = BaseElement(selector='(//*[@class="Modal-Content"]//button)[2]', parent=parent)
        self.comment = BaseElement(selector='//*[@class="Modal-Content"]//p', parent=parent)
