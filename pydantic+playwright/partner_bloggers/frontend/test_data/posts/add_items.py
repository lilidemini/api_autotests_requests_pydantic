from enum import Enum

from partner_bloggers.backend.posts.constants import ScenarioType


class AddItems(Enum):
    ST_GOOD = dict(
        title="Реклама товаров",
        search_input="название товара",
        search_result_title="Вот, что нашлось",
    )
    ST_SHOP = dict(
        title="Реклама магазина",
        search_input="название магазина или категории",
        search_result_title="Вот, что нашлось",
    )
    ST_HOMEPAGE = dict(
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
    def __init__(self, scenario_type: ScenarioType) -> None:
        self.scenario_type = scenario_type
        self.test_data = AddItems[self.scenario_type.name]
