from common.frontend.elements.base_element import BaseElement


class TargetActionsElements:
    def __init__(self, parent: BaseElement):
        self.title = BaseElement(selector="h2", parent=parent)
        self.table = BaseElement(selector="table", parent=parent)
        self.error_button = BaseElement(
            selector='//*[@data-icon="ErrorIcon"]/following-sibling::button', parent=parent,
        )
        self.table_column_by_text = BaseElement(selector='//td//*[text()="{text}"]', parent=parent)
