from enum import Enum

from partner_bloggers.backend.posts.constants import (
    LinkType,
    ScenarioType,
)


class AddItems(Enum):
    ST_GOOD_LT_DEFAULT = dict(
        title="Реклама товаров",
        search_input="название товара",
        search_result_title="Вот, что нашлось",
    )
    ST_SHOP_LT_DEFAULT = dict(
        title="Реклама магазина",
        search_input="название магазина или категории",
        search_result_title="Вот, что нашлось",
    )
    ST_SHOP_LT_PARTNER_LINK = dict(
        title="Ссылки на товары или акции из магазинов",
        search_input="ссылка на товар в магазине",
        search_result_title="Вот, что нашлось",
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.title = self.result["title"]
        self.search_input = self.result["search_input"]
        self.search_result_title = self.result["search_result_title"]


class AddItemsTestData:
    def __init__(self, scenario_type: ScenarioType, link_type: LinkType) -> None:
        self.scenario_type = scenario_type
        self.link_type = link_type
        self.test_data = AddItems[f"{self.scenario_type.name}_{self.link_type.name}"]
