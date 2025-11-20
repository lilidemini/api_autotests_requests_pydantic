from common.frontend.elements.base_element import BaseElement


class TaxiLinksWidgetElements:
    def __init__(self, parent: BaseElement):
        self.title = BaseElement(selector=".link-builder__title", parent=parent)
        self.clid = BaseElement(selector="#clid", parent=parent)
