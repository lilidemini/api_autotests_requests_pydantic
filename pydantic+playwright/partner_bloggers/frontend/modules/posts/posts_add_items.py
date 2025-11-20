from typing import Self

import allure

from common.frontend.elements.base_element import (
    BaseElement,
    expect,
)
from partner_bloggers.backend.posts.constants import (
    LinkType,
    ScenarioType,
)
from partner_bloggers.frontend.locators.posts.posts_add_items import PostsAddItemsElements
from partner_bloggers.frontend.test_data.posts.add_items import AddItemsTestData


class PostsAddItems(BaseElement):
    def __init__(
        self, selector, parent, scenario_type: ScenarioType, link_type: LinkType
    ):
        super().__init__(selector, parent)
        self.link_type = link_type
        self.scenario_type = scenario_type
        self.test_data = AddItemsTestData(
            scenario_type=self.scenario_type, link_type=self.link_type
        ).test_data
        self.elements = PostsAddItemsElements(self)

    @allure.step("Выбрать категорию")
    def select_category(self) -> Self:
        self.elements.category.click()
        expect(self.elements.search_result_title).to_have_text(
            self.test_data.search_result_title
        )

    @allure.step("Выбрать из результатов поиска")
    def select_item_from_search_result(self) -> Self:
        self.elements.select_item_btn.first_element().click()
        if self.scenario_type == ScenarioType.ST_GOOD:
            self.elements.next_btn.click()
        self.elements.add_items_modal.create_post()
        return self

    @allure.step("Вставить ссылку")
    def fill_link(self) -> Self:
        shop_link = self.elements.shop_link.first_element().get_attribute("href")
        self.elements.search_input.fill(shop_link)
        self.elements.next_btn.click()
        self.elements.add_items_modal.create_post()
        return self

    @allure.step("Проверка элементов страницы")
    def check_elements(self) -> Self:
        expect(self.elements.title).to_have_text(self.test_data.title)
        expect(self.elements.search_input).to_have_attribute(
            name="placeholder", value=self.test_data.search_input
        )
        expect(self.elements.categories).to_be_visible()
        return self
