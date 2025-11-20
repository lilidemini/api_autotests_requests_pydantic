from common.frontend.elements.base_element import BaseElement
from common.frontend.pages.base_page import BasePage

from distribution_interface.frontend.modules.tools.market_links_widget import MarketLinksWidget
from distribution_interface.frontend.modules.tools.ord_widget import OrdWidget
from distribution_interface.frontend.modules.tools.taxi_links_widget import TaxiLinksWidget


class ToolsElements:
    def __init__(self, parent: BaseElement | BasePage, lang):
        self.market_links_widget = MarketLinksWidget(selector="#ymarket-affiliate", parent=parent, lang=lang)
        self.get_ord_token_widget = OrdWidget(selector="form", parent=parent, lang=lang)
        self.taxi_links_widget = TaxiLinksWidget(selector="#taxiTools", parent=parent, lang=lang)
