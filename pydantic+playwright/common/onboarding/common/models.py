from pydantic import (
    BaseModel,
    StrictInt,
    StrictStr,
)


class FilterModel(BaseModel):
    title: StrictStr
    value: StrictInt | list


class UserSpecificParamModel(BaseModel):
    type: StrictStr
    place_link: StrictStr | None
    place_name: StrictStr | None
    verification_code: StrictStr | None
    oauth_provider: StrictStr | None
    bot_name: StrictStr | None
    show_bot: bool | None


class UserSpecificParamWithActions(BaseModel):
    hash: StrictStr
    fixed_period: list[FilterModel]
    default_field_pack_domain: list[FilterModel]
    default_field_pack_service_id: StrictInt


class UserSpecificParamPosts(BaseModel):
    has_posts: bool


class LinkActionParams(BaseModel):
    link: str


class ReferralActionParams(BaseModel):
    status: StrictStr
    copy_title: StrictStr
    short_copy: bool
    templify_copy: bool
    status_message: StrictStr
    copy_text_placeholder: StrictStr
    copy_value: StrictStr


class TileStatesAction(BaseModel):
    goal: StrictStr | None
    caption: StrictStr | None
    not_ready: bool | None
    short_caption: StrictStr | None
    params: LinkActionParams | ReferralActionParams | dict | None


class ActionParams(BaseModel):
    copy_value: StrictStr | None


class TileStatesActionWithParams(BaseModel):
    params: ActionParams


class TileStatesHowTo(BaseModel):
    title: StrictStr | None
    description: StrictStr | None


class TileStatesStatesWithActionParams(BaseModel):
    slug: StrictStr
    action: TileStatesActionWithParams | None


class TileStatesStates(BaseModel):
    caption: StrictStr
    description: StrictStr | None
    slug: StrictStr
    disabled: bool | None
    action: TileStatesAction | None
    service: StrictStr | None
    service_title: StrictStr | None
    hint: StrictStr | None
    user_specific_param: UserSpecificParamModel | UserSpecificParamWithActions | UserSpecificParamPosts | dict | None
    how_to: TileStatesHowTo | None


class ServiceModel(BaseModel):
    name: StrictStr | None
    title: StrictStr | None


class Tools(BaseModel):
    service: ServiceModel
    actions: list[TileStatesStates]


class ToolsModel(BaseModel):
    tools: list[Tools]


class TimelineState(BaseModel):
    caption: StrictStr
    slug: StrictStr
    view: StrictStr = "default"


class TestData(BaseModel):
    tile_states: dict
    other_tile_states: dict


class TimelinesModel(BaseModel):
    id: StrictInt
    place_name: StrictStr
    place_id: StrictInt
    timeline_states: list[TimelineState]
    tile_states: list[TileStatesStates]


class TimelinesModelWithActionParams(BaseModel):
    tile_states: list[TileStatesStatesWithActionParams]


class SelectModel(BaseModel):
    place_name: StrictStr
    place_id: StrictInt
    place_url: StrictStr
    id: StrictInt
    service: StrictStr | None
    service_slug: StrictStr | None


class BoardModel(BaseModel):
    selects: list[SelectModel]
    timelines: dict[str, TimelinesModel]
    other_tile_states: list[TileStatesStates]


class BoardModelWithActionParams(BaseModel):
    timelines: dict[str, TimelinesModelWithActionParams]


class BoardResponse(BaseModel):
    data: BoardModel


class BoardResponseWithActionParams(BaseModel):
    data: BoardModelWithActionParams
