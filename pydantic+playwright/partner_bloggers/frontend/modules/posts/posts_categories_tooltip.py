import allure

from common.frontend.elements.base_element import BaseElement
from partner_bloggers.frontend.locators.posts.posts_categories_tooltip import PostsCategoriesTooltipElements


class PostsCategoriesTooltip(BaseElement):
    def __init__(self, selector, parent):
        super().__init__(selector, parent)
        self.elements = PostsCategoriesTooltipElements(self)

    @allure.step("Закрыть тултип с категориями")
    def close_categories_tooltip(self):
        self.elements.close_tooltip_btn.click()
