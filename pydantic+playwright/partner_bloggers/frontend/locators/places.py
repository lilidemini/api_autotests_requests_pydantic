from common.frontend.pages.base_page import BasePage
from partner_bloggers.frontend.modules.add_place_module import PartnerBloggersAddPlaceModule


class PartnerBloggersPlaceElements:
    def __init__(self, page: BasePage):
        self.pb_add_place_module = PartnerBloggersAddPlaceModule(
            selector="div", parent=page
        )
