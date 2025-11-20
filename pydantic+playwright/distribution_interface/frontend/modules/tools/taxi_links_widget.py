import allure

from common.common.base_enums import ClidType
from common.frontend.elements.base_element import BaseElement
from common.users.db_actions import User
from playwright.sync_api import expect

from distribution_interface.frontend.locators.tools.taxi_links_widget import TaxiLinksWidgetElements
from distribution_interface.frontend.test_data.tools.taxi_links_widget_test_data import TaxiLinksWidgetTestData


class TaxiLinksWidget(BaseElement):
    def __init__(self, selector, parent, lang):
        super().__init__(selector, parent)
        self.elements = TaxiLinksWidgetElements(self)
        self.i18n = TaxiLinksWidgetTestData(lang).i18n
        self.frame = self.parent.page.frame_locator(self.selector)

    @allure.step("Проверка отображения элементов")
    def check_elements(self):
        title = self.frame.locator(self.elements.title.selector)
        expect(title).to_be_visible()
        expect(title).to_have_text(self.i18n["title"])
        clid = User.get_clid_by_type(
            login=self.parent.fake_login, type_id=ClidType.TAXI_LINK_APP
        )
        expect(self.frame.locator(self.elements.clid.selector)).to_have_attribute(
            "value", clid
        )
