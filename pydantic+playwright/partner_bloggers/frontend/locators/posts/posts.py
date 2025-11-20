from common.common.base_enums import Platform
from common.frontend.elements.base_element import BaseElement
from common.frontend.modules.sidebar import Sidebar
from common.frontend.pages.base_page import BasePage
from partner_bloggers.backend.posts.constants import (
    PostStatus,
    ScenarioType,
)
from partner_bloggers.frontend.modules.posts.posts_add_items import PostsAddItems
from partner_bloggers.frontend.modules.posts.posts_add_items_modal import PostsAddItemsModal
from partner_bloggers.frontend.modules.posts.posts_card import PostsCard
from partner_bloggers.frontend.modules.posts.posts_categories_tooltip import PostsCategoriesTooltip
from partner_bloggers.frontend.modules.posts.posts_details import PostsDetails
from partner_bloggers.frontend.modules.posts.select_post_scenario_module import SelectPostScenarioModule


class PostsElements:
    def __init__(
        self,
        page: BasePage,
        post_status: PostStatus,
        scenario_type: ScenarioType,
        platform: Platform,
    ):
        self.title = BaseElement(selector="h1", parent=page)
        self.place_on_title = BaseElement(
            selector='[data-testid="onboarding__timeline-item-block"]',
            parent=page,
        )
        self.search_input = BaseElement(
            selector='[data-testid="text-input"] input', parent=page
        )
        self.filters = BaseElement(selector="label.RadioButton-Radio", parent=page)
        self.selected_filter = BaseElement(
            selector="label.RadioButton-Radio_checked, [data-testid='posts__filters'] span.Button2-Text",
            parent=page,
        )
        self.post_card = PostsCard(
            selector='[data-testid="posts__post-card"]',
            parent=page,
        )
        self.post_details = PostsDetails(
            selector='[data-testid="posts__post-details"]',
            parent=page,
            post_status=post_status,
            platform=platform,
        )
        self.add_items_modal = PostsAddItemsModal(
            selector="div.Modal-Content, div.Drawer-Content", parent=page
        )
        self.sidebar = Sidebar(
            selector="ul.a-navigation", parent=page, platform=platform
        )
        self.select_post_scenario = SelectPostScenarioModule(
            selector='[data-testid="cpa-gen__select-scenario-block"]',
            parent=page,
            platform=platform,
            scenario_type=scenario_type,
        )
        self.add_items = PostsAddItems(
            selector='[data-testid="posts__select-items"]',
            parent=page,
            scenario_type=scenario_type,
        )
        self.categories_tooltip = PostsCategoriesTooltip(
            selector="div.Tooltip-Content", parent=page
        )
