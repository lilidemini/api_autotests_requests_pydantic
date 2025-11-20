from typing import Any

from common.services.test_data import Service
from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class BlockModel(BaseModel):
    preset_slug: StrictStr
    type: StrictInt
    label: StrictStr


class BlockWithHashModel(BaseModel):
    hash: StrictStr
    preset_slug: StrictStr
    type: StrictInt | None
    label: StrictStr | None


class TabModel(BaseModel):
    blocks: list[BlockModel]
    slug: StrictStr
    name: StrictStr


class TabWithHashModel(BaseModel):
    blocks: list[BlockWithHashModel]
    slug: StrictStr
    name: StrictStr


class TabsData(BaseModel):
    tabs: list[TabModel]


class TabsWithHashData(BaseModel):
    tabs: list[TabWithHashModel]


class TabsResponse(BaseModel):
    data: list[TabsData]


class TabsWithHashResponse(BaseModel):
    data: list[TabsWithHashData]


class ShowIfModel(BaseModel):
    field: StrictStr
    values: list[str] | None


class ChoiceModel(BaseModel):
    id: StrictStr
    label: StrictStr
    slug: StrictStr | None
    show_if: ShowIfModel | None


class FilterModel(BaseModel):
    id: StrictStr
    type: StrictStr | None
    label: StrictStr | None
    placeholder: StrictStr | None
    hint: StrictStr | None
    small_hint: StrictStr | None
    group: StrictInt | None
    value: Any
    choices: list[ChoiceModel] | None
    show_if: ShowIfModel | None


class BlocksModel(BaseModel):
    id: StrictStr
    fields: list[FilterModel]


class FiltersData(BaseModel):
    blocks: list[BlocksModel]


class FiltersResponse(BaseModel):
    data: FiltersData


class TotalModel(BaseModel):
    default_fixed_partner_reward_metric: StrictStr | None
    mmarketapprovedordersstatistics_partner_wo_nds: StrictStr | None
    mmarketcreatedordersstatistics_partner_wo_nds: StrictStr | None
    marketordersstatistics_partner_wo_nds_alt: StrictStr | None
    marketordersstatistics_partner_wo_nds: StrictStr | None
    mmarketpartnerwidgetstatistics_widget_clicks: StrictStr | None
    mmarketwidgetvisitsstatistics_widget_visits: StrictStr | None
    mmarketpartnerwidgetstatistics_widget_shows: StrictStr | None
    mmarketcreatedordersstatistics_orders: StrictStr | None
    mmarketpartnerwidgetstatistics_ctr_market_widget: StrictStr | None
    mmarketapprovedordersstatistics_orders: StrictStr | None
    marketordersstatistics_all_wo_nds: StrictStr | None
    mtravelapprovedordershotel_orders: StrictStr | None
    mtravelapprovedordershotel_partner_wo_nds: StrictStr | None
    traveldetails_hotel_partner_wo_nds: StrictStr | None
    traveldetails_hotel_commission: StrictStr | None
    mtravelcreatedordershotel_visits: StrictStr | None
    mtravelcreatedordershotel_orders: StrictStr | None
    mtravelcreatedordershotel_conversion_visits_to_order: StrictStr | None
    mtravelcreatedordershotel_partner_wo_nds: StrictStr | None
    mtravelapprovedorderstrain_orders: StrictStr | None
    mtravelapprovedorderstrain_partner_wo_nds: StrictStr | None
    traveldetails_train_partner_wo_nds: StrictStr | None
    mtravelcreatedorderstrain_visits: StrictStr | None
    mtravelcreatedorderstrain_orders: StrictStr | None
    mtravelcreatedorderstrain_conversion_visits_to_order: StrictStr | None
    mtravelcreatedorderstrain_partner_wo_nds: StrictStr | None
    mtravelapprovedordersavia_orders: StrictStr | None
    mtravelapprovedordersavia_partner_wo_nds: StrictStr | None
    traveldetails_avia_partner_wo_nds: StrictStr | None
    traveldetails_hotel_commission: StrictStr | None
    mtravelcreatedordersavia_visits: StrictStr | None
    mtravelcreatedordersavia_orders: StrictStr | None
    mtravelcreatedordersavia_conversion_visits_to_order: StrictStr | None
    mtravelcreatedordersavia_partner_wo_nds: StrictStr | None


class RowModel(BaseModel):
    default_field_dt: StrictStr
    default_fixed_partner_reward_metric: StrictStr | None
    default_field_clid: StrictInt | None
    default_field_clid_type_id: StrictStr | None
    default_field_pack_domain: StrictStr | None
    default_field_order_id: StrictInt | None
    default_field_is_first_order: StrictStr | None
    default_field_user_login: StrictStr | None
    default_field_simple_order_id: StrictStr | None

    mmarketpartnerwidgetstatistics_widget_clicks: StrictStr | None
    mmarketwidgetvisitsstatistics_widget_visits: StrictStr | None
    mmarketpartnerwidgetstatistics_widget_shows: StrictStr | None
    mmarketpartnerwidgetstatistics_ctr_market_widget: StrictStr | None
    mmarketcreatedordersstatistics_orders: StrictStr | None
    mmarketapprovedordersstatistics_orders: StrictStr | None

    mmarketcreatedordersstatistics_partner_wo_nds: StrictStr | None
    marketordersstatistics_partner_wo_nds_alt: StrictStr | None
    marketordersstatistics_partner_wo_nds: StrictStr | None
    marketordersstatistics_all_wo_nds: StrictStr | None
    partner_share_for_marketactivations: StrictStr | None
    mmarketrsstatistics_partner_wo_nds: StrictStr | None
    mmarketapprovedordersstatistics_partner_wo_nds: StrictStr | None

    mmarketallclicksstatistics_all_wo_nds: StrictStr | None
    mmarketrsstatistics_all_wo_nds: StrictStr | None
    mmarketcparsstatistics_all_wo_nds: StrictStr | None
    turnover_registered_referrals: StrictStr | None

    mtravelapprovedordershotel_orders: StrictStr | None
    mtravelapprovedordershotel_partner_wo_nds: StrictStr | None
    traveldetails_hotel_partner_wo_nds: StrictStr | None
    traveldetails_hotel_commission: StrictStr | None
    mtravelcreatedordershotel_visits: StrictStr | None
    mtravelcreatedordershotel_orders: StrictStr | None
    mtravelcreatedordershotel_conversion_visits_to_order: StrictStr | None
    mtravelcreatedordershotel_partner_wo_nds: StrictStr | None
    mtravelapprovedorderstrain_orders: StrictStr | None
    mtravelapprovedorderstrain_partner_wo_nds: StrictStr | None
    traveldetails_train_partner_wo_nds: StrictStr | None
    mtravelcreatedorderstrain_visits: StrictStr | None
    mtravelcreatedorderstrain_orders: StrictStr | None
    mtravelcreatedorderstrain_conversion_visits_to_order: StrictStr | None
    mtravelcreatedorderstrain_partner_wo_nds: StrictStr | None
    mtravelapprovedordersavia_orders: StrictStr | None
    mtravelapprovedordersavia_partner_wo_nds: StrictStr | None
    traveldetails_avia_partner_wo_nds: StrictStr | None
    traveldetails_hotel_commission: StrictStr | None
    mtravelcreatedordersavia_visits: StrictStr | None
    mtravelcreatedordersavia_orders: StrictStr | None
    mtravelcreatedordersavia_conversion_visits_to_order: StrictStr | None
    mtravelcreatedordersavia_partner_wo_nds: StrictStr | None
    traveldetails_hotel_commission: Any | None
    default_field_external_id_parent: StrictStr | None
    acts_partner_wo_nds: StrictStr | None


class DetailsRowModel(BaseModel):
    default_field_dt: StrictStr
    default_field_order_id: StrictInt | None
    default_field_is_first_order: StrictStr | None
    default_field_user_login: StrictStr | None
    default_field_simple_order_id: StrictStr | None
    marketordersstatistics_all_wo_nds: StrictStr | None
    traveldetails_hotel_partner_wo_nds: StrictStr | None
    traveldetails_hotel_commission: StrictStr | None
    traveldetails_avia_partner_wo_nds: StrictStr | None
    traveldetails_hotel_commission: StrictStr | None
    traveldetails_hotel_commission: Any | None


class RowModelWithoutRewards(BaseModel):
    default_field_dt: StrictStr
    default_field_clid: StrictInt | None
    default_field_clid_type_id: StrictStr | None
    default_field_pack_domain: StrictStr | None
    default_field_vid: StrictStr | None
    mmarketcreatedordersstatistics_orders: StrictStr | None
    default_field_order_id: StrictInt | None
    default_field_is_first_order: StrictStr | None
    marketordersstatistics_partner_wo_nds_alt: StrictStr | None
    marketordersstatistics_all_wo_nds: StrictStr | None
    default_field_user_login: StrictStr | None


class ColumnModel(BaseModel):
    field: StrictStr | None
    label: StrictStr | None
    columns: list | None
    type_stats: list | None


class TableData(BaseModel):
    label: StrictStr
    columns: list[ColumnModel]
    totals: list[list[TotalModel]]
    rows: list[list[RowModel]]
    filters: FiltersData | None


class TableInfo(BaseModel):
    label: StrictStr | None
    columns: list[ColumnModel]
    totals: list[list[TotalModel]] = []
    rows: list[list[RowModel]] = []
    columns_to_check: list[Any]
    type_stats: list[int] | None


class TitleModel(BaseModel):
    text: StrictStr


class ChartModel(BaseModel):
    type: StrictStr | None
    height: StrictInt


class SeriesModel(BaseModel):
    name: StrictStr
    data: list


class OptionsModel(BaseModel):
    title: TitleModel | None
    chart: ChartModel | None
    series: list[SeriesModel] | None


class TableResponse(BaseModel):
    data: TableData


class GraphInfo(BaseModel):
    label: StrictStr
    subtitle: StrictStr | None = ""
    options: OptionsModel
    columns_to_check: list
    type_stats: list[int] | None


class GraphData(BaseModel):
    id: StrictInt
    label: StrictStr
    subtitle: StrictStr
    options: OptionsModel
    filters: FiltersData


class GraphResponse(BaseModel):
    data: GraphData


class StatisticsTestData(BaseModel):
    service: Service
    slug: str
    partner_rewards: list[str] = []
    turnovers: list[str] = []
    metrics: list[str] = []
    analitics: list[str] = []
    tables_to_check: list[str] = []


class RewardModel(BaseModel):
    value: float
    currency: StrictStr


class ItemsModel(BaseModel):
    amount: RewardModel
    reward: RewardModel


class DescriptionModel(BaseModel):
    text: StrictStr


class OrderContentModel(BaseModel):
    description: DescriptionModel
    items: list[ItemsModel]


class HistoryModel(BaseModel):
    slug: StrictStr
    text: StrictStr
    enabled: bool


class StatusModel(BaseModel):
    current: StrictStr
    history: list[HistoryModel]


class OrderData(BaseModel):
    number: StrictInt | StrictStr
    created: StrictStr
    is_first_order: bool | None
    multi_order_description: StrictStr | None
    status: StatusModel
    partner_reward: RewardModel
    order_amount: RewardModel | None
    paid_promo_amount: RewardModel | None
    order_content: OrderContentModel | None


class OrderResponse(BaseModel):
    data: OrderData


class WalletData(BaseModel):
    value: float
    currency: StrictStr


class WalletResponse(BaseModel):
    data: list[WalletData]
