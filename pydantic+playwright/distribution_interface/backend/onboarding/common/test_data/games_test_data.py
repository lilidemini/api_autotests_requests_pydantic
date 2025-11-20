from common.onboarding.common.constants import TimelineStatus

from distribution_interface.backend.onboarding.common.test_data.tile_states import (
    CommonTileStates,
    GamesTileStates,
    TileStatesCombination,
)

GAMES_TILE_STATES_RU = {
    TimelineStatus.PLACE_ADDED: [
        CommonTileStates.CONFIRMING_CHECK_RU.value,
    ],
    TimelineStatus.PLACE_CONFIRMED: [
        CommonTileStates.PARTNER_PROGRAMS_RU.value,
        CommonTileStates.ADD_PLACE_INFO_RU.value,
    ],
    TimelineStatus.PROGRAMS_CONNECTED: [
        CommonTileStates.PLACE_ON_MODERATION_RU.value,
        GamesTileStates.BANNERS_WITH_SERVICE_DISABLED_RU.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        CommonTileStates.FILLING_ANKETA_RU.value,
        GamesTileStates.BANNERS_WITH_SERVICE_DISABLED_RU.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        GamesTileStates.BANNERS_WITH_SERVICE_RU.value,
        CommonTileStates.AUDI_ACTIONS_INFO_RU.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        GamesTileStates.BANNERS_WITH_SERVICE_RU.value,
        CommonTileStates.AUDI_ACTIONS_INFO_RU.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        GamesTileStates.BANNERS_WITH_SERVICE_DISABLED_RU.value,
        CommonTileStates.DOCS_CHECKING_RU.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        GamesTileStates.BANNERS_WITH_SERVICE_RU.value,
        CommonTileStates.TOOL_PLACE_RU.value,
    ],
}
GAMES_TILE_STATES_EN = {
    TimelineStatus.PLACE_ADDED: [
        CommonTileStates.CONFIRMING_CHECK_EN.value,
    ],
    TimelineStatus.PLACE_CONFIRMED: [
        CommonTileStates.PARTNER_PROGRAMS_EN.value,
        CommonTileStates.ADD_PLACE_INFO_EN.value,
    ],
    TimelineStatus.PROGRAMS_CONNECTED: [
        CommonTileStates.PLACE_ON_MODERATION_EN.value,
        GamesTileStates.BANNERS_WITH_SERVICE_DISABLED_EN.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        CommonTileStates.FILLING_ANKETA_EN.value,
        GamesTileStates.BANNERS_WITH_SERVICE_DISABLED_EN.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        GamesTileStates.BANNERS_WITH_SERVICE_EN.value,
        CommonTileStates.AUDI_ACTIONS_INFO_EN.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        GamesTileStates.BANNERS_WITH_SERVICE_EN.value,
        CommonTileStates.AUDI_ACTIONS_INFO_EN.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        GamesTileStates.BANNERS_WITH_SERVICE_DISABLED_EN.value,
        CommonTileStates.DOCS_CHECKING_EN.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        GamesTileStates.BANNERS_WITH_SERVICE_EN.value,
        CommonTileStates.TOOL_PLACE_EN.value,
    ],
}

GAMES_OTHER_TILE_STATES_RU = {
    TimelineStatus.PLACE_ADDED: [],
    TimelineStatus.PLACE_CONFIRMED: [],
    TimelineStatus.PROGRAMS_CONNECTED: [],
    TimelineStatus.PLACE_CHECKED: [],
    TimelineStatus.TOOL_PLACED: [
        TileStatesCombination.GAMES_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TileStatesCombination.GAMES_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TileStatesCombination.GAMES_TOOLS_RU.value,
    ],
    TimelineStatus.FIRST_PAYMENT: [
        TileStatesCombination.GAMES_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_RU.value,
    ],
    TimelineStatus.COMPLETE_REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_RU.value,
    ],
}
GAMES_OTHER_TILE_STATES_EN = {
    TimelineStatus.PLACE_ADDED: [],
    TimelineStatus.PLACE_CONFIRMED: [],
    TimelineStatus.PROGRAMS_CONNECTED: [],
    TimelineStatus.PLACE_CHECKED: [],
    TimelineStatus.TOOL_PLACED: [
        TileStatesCombination.GAMES_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TileStatesCombination.GAMES_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TileStatesCombination.GAMES_TOOLS_EN.value,
    ],
    TimelineStatus.FIRST_PAYMENT: [
        TileStatesCombination.GAMES_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_EN.value,
    ],
    TimelineStatus.COMPLETE_REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_EN.value,
    ],
}
