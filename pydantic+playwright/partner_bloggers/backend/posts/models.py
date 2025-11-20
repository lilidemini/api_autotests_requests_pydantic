from common.registration.models import TypePlace
from partner_bloggers.backend.posts.constants import (
    LinkType,
    PostStatus,
    ScenarioType,
)
from partner_bloggers.backend.posts.utils import generate_shop_link
from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class Promocode(BaseModel):
    code: StrictStr
    description: StrictStr
    start_date: int
    finish_date: int
    rules_short_plain: StrictStr | None


class PromoData(BaseModel):
    creative_urls: list[str] | None
    promocodes: list[Promocode] | None


class BaseItem(BaseModel):
    url: StrictStr
    color: StrictStr
    link_types: list[str]


class ShopsItem(BaseItem):
    shop_name: StrictStr
    shop_description: StrictStr
    overall_icon: StrictStr
    promo_data: list[PromoData]


class GoodsItem(BaseItem):
    model_name: StrictStr
    model_id: StrictStr
    image_urls: list[StrictStr]


class CategoryInfo(BaseModel):
    category_name: StrictStr
    count: StrictInt
    saas_query: StrictStr


class ScenarioResponse(BaseModel):
    ST_GOOD: list[GoodsItem] | None
    ST_SHOP: list[ShopsItem] | None


class CategoriesInfoResponse(BaseModel):
    market_categories_info: list[CategoryInfo]
    custom_categories_info: list[CategoryInfo]


class RejectReasons(BaseModel):
    id: StrictInt | None
    description: StrictStr
    caption: StrictStr


class BaseLink(BaseModel):
    prompt: StrictStr
    color: StrictStr | None
    url: StrictStr
    images: list[str]
    domain: StrictStr | None
    promo_data: list[PromoData]
    link_type: LinkType | None
    redirect_url: StrictStr | None
    description: StrictStr | None


class LinkInfoRequest(BaseLink):
    model_id: StrictStr | None


class LinkInfoResponse(BaseLink):
    short_link: StrictStr
    salted_post_id: StrictStr
    post_id: StrictInt
    link_id: StrictInt


class PostLink(BaseLink):
    short_link: StrictStr | None
    long_link: StrictStr | None
    id: StrictInt


class PlaceInfoRequest(BaseModel):
    links_info: list[LinkInfoRequest]
    page_id: StrictInt
    place_id: StrictInt


class PlaceInfoResponse(BaseModel):
    links_info: list[LinkInfoResponse]


class PostCreationRequest(BaseModel):
    scenario_type: ScenarioType
    place_info: list[PlaceInfoRequest]


class PostCreationData(BaseModel):
    scenario_type: ScenarioType
    place_info: list[PlaceInfoResponse]


class PostCreationResponse(BaseModel):
    data: PostCreationData | StrictStr
    result: StrictStr


class Post(BaseModel):
    id: StrictInt
    salted_post_id: StrictStr
    dt: StrictStr | None
    created_dt: StrictStr | None
    status_slug: StrictStr
    status_caption: StrictStr
    place_id: StrictInt
    place_name: StrictStr
    place_url: StrictStr
    is_total: bool
    post_link: StrictStr | None
    scenario_type: StrictInt | None
    links: list[PostLink]
    reject_reasons: list[RejectReasons]


class PostsData(BaseModel):
    count: StrictInt
    next: StrictStr | None
    previous: StrictStr | None
    results: list[Post]


class PostsResponse(BaseModel):
    data: PostsData
    result: StrictStr


class ApprovedPlace(BaseModel):
    page_id: StrictInt
    place_id: StrictInt
    place_name: StrictStr
    place_url: StrictStr


class ApprovedPlacesResponse(BaseModel):
    data: list[ApprovedPlace]


class PostError(BaseModel):
    description: StrictStr
    field: StrictStr | None
    message: list | StrictStr


class PostInfoResponse(BaseModel):
    data: Post | list[PostError] | StrictStr | PostError
    result: StrictStr


class ExistenceInfo(BaseModel):
    url: StrictStr
    exists: bool
    search_products_url: StrictStr


class ExistenceResponse(BaseModel):
    objects: list[ExistenceInfo]


class ScenarioModel(BaseModel):
    scenario_type: ScenarioType
    link_type: LinkType


class PostCreationValidationModel(BaseModel):
    scenario_type: ScenarioType
    validation_field: str
    error_message: StrictStr


class PostModerationValidationModel(BaseModel):
    type_place: TypePlace | None
    link: StrictStr | None
    post_url: StrictStr | None
    error: StrictStr | None
    short_link: StrictStr | None


class PostUrlsModel(BaseModel):
    type_place: TypePlace
    place_name: str
    domain: str
    path: str


class PostsDataRequest(BaseModel):
    search_query: StrictStr | None
    place_id: StrictInt | None
    status: PostStatus | None


def build_links_structure_for_goods(
    links: list[GoodsItem], **kwargs
) -> list[LinkInfoRequest]:
    return [
        LinkInfoRequest(
            model_id=kwargs.get("model_id", link.model_id),
            prompt=link.model_name.strip(),
            images=link.image_urls,
            color=link.color,
            url=link.url,
            promo_data=[],
        )
        for link in links
    ]


def build_promo_data_structure(promo_data: list[PromoData]) -> list[PromoData]:
    return [
        PromoData(
            creative_urls=data.creative_urls,
            promocodes=[
                Promocode(
                    code=promocode.code.strip(),
                    description=promocode.description.strip(),
                    start_date=promocode.start_date,
                    finish_date=promocode.finish_date,
                    rules_short_plain=promocode.rules_short_plain.strip(),
                )
                for promocode in data.promocodes
            ],
        )
        for data in promo_data
    ]


def build_links_structure_for_shops(
    links: list[ShopsItem], link_type: LinkType, **kwargs
) -> list[LinkInfoRequest]:
    return [
        LinkInfoRequest(
            prompt=link.shop_name,
            images=[link.overall_icon],
            color=link.color,
            url=link.url,
            description=link.shop_description,
            domain=kwargs.get("domain", link.url),
            link_type=link_type,
            promo_data=build_promo_data_structure(promo_data=link.promo_data) or [],
            redirect_url=generate_shop_link(link.url)
            if link_type == LinkType.LT_PARTNER_LINK
            else None,
        )
        for link in links
    ]


def build_create_post_request_body(
    links_info: list[LinkInfoRequest],
    place_info: ApprovedPlace,
    scenario_type: ScenarioType,
) -> PostCreationRequest:
    return PostCreationRequest(
        scenario_type=scenario_type,
        place_info=[
            PlaceInfoRequest(
                page_id=place_info.page_id,
                place_id=place_info.place_id,
                links_info=links_info,
            )
        ],
    ).dict()
