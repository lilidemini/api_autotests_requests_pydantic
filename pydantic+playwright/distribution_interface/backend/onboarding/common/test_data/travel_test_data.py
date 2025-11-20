from common.onboarding.common.constants import TimelineStatus

from distribution_interface.backend.onboarding.common.test_data.tile_states import (
    CommonTileStates,
    TileStatesCombination,
    TravelTileStates,
)

TRAVEL_TILE_STATES_RU = {
    TimelineStatus.PLACE_ADDED: [
        CommonTileStates.CONFIRMING_CHECK_RU.value,
    ],
    TimelineStatus.PLACE_CONFIRMED: [
        CommonTileStates.PARTNER_PROGRAMS_RU.value,
        CommonTileStates.ADD_PLACE_INFO_RU.value,
    ],
    TimelineStatus.PROGRAMS_CONNECTED: [
        TravelTileStates.BANNERS_WITH_SERVICE_RU.value,
        TravelTileStates.PARTNER_LINKS_WITH_SERVICE_RU.value,
        CommonTileStates.PLACE_ON_MODERATION_RU.value,
        TravelTileStates.WIDGETS_WITH_SERVICE_RU.value,
        TravelTileStates.PROMOCODES_WITH_SERVICE_DISABLED_RU.value,
        TravelTileStates.PARTNER_API_WITH_SERVICE_DISABLED_RU.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        CommonTileStates.TOOL_PLACE_RU.value,
        TravelTileStates.BANNERS_WITH_SERVICE_RU.value,
        TravelTileStates.PARTNER_LINKS_WITH_SERVICE_RU.value,
        TravelTileStates.WIDGETS_WITH_SERVICE_RU.value,
        TravelTileStates.PROMOCODES_WITH_SERVICE_DISABLED_RU.value,
        TravelTileStates.PARTNER_API_WITH_SERVICE_DISABLED_RU.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        TravelTileStates.BANNERS_WITH_SERVICE_RU.value,
        TravelTileStates.PARTNER_LINKS_WITH_SERVICE_RU.value,
        TravelTileStates.WIDGETS_WITH_SERVICE_RU.value,
        TravelTileStates.PROMOCODES_WITH_SERVICE_DISABLED_RU.value,
        TravelTileStates.PARTNER_API_WITH_SERVICE_DISABLED_RU.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TravelTileStates.BANNERS_WITH_SERVICE_RU.value,
        TravelTileStates.PARTNER_LINKS_WITH_SERVICE_RU.value,
        CommonTileStates.FILLING_ANKETA_TRIAL_RU.value,
        TravelTileStates.WIDGETS_WITH_SERVICE_RU.value,
        TravelTileStates.PARTNER_API_WITH_SERVICE_NOT_DISABLED_RU.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        CommonTileStates.DOCS_CHECKING_RU.value,
        TravelTileStates.BANNERS_WITH_SERVICE_RU.value,
        TravelTileStates.PARTNER_LINKS_WITH_SERVICE_RU.value,
        TravelTileStates.WIDGETS_WITH_SERVICE_RU.value,
        TravelTileStates.PROMOCODES_WITH_SERVICE_DISABLED_RU.value,
        TravelTileStates.PARTNER_API_WITH_SERVICE_DISABLED_RU.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TravelTileStates.BANNERS_WITH_SERVICE_RU.value,
        TravelTileStates.PARTNER_LINKS_WITH_SERVICE_RU.value,
        CommonTileStates.AUDI_ACTIONS_INFO_RU.value,
        TravelTileStates.WIDGETS_WITH_SERVICE_RU.value,
        TravelTileStates.PROMOCODES_WITH_SERVICE_RU.value,
        TravelTileStates.PARTNER_API_WITH_SERVICE_NOT_DISABLED_RU.value,
    ],
}
TRAVEL_TILE_STATES_EN = {
    TimelineStatus.PLACE_ADDED: [
        CommonTileStates.CONFIRMING_CHECK_EN.value,
    ],
    TimelineStatus.PLACE_CONFIRMED: [
        CommonTileStates.PARTNER_PROGRAMS_EN.value,
        CommonTileStates.ADD_PLACE_INFO_EN.value,
    ],
    TimelineStatus.PROGRAMS_CONNECTED: [
        TravelTileStates.BANNERS_WITH_SERVICE_EN.value,
        TravelTileStates.PARTNER_LINKS_WITH_SERVICE_EN.value,
        CommonTileStates.PLACE_ON_MODERATION_EN.value,
        TravelTileStates.WIDGETS_WITH_SERVICE_EN.value,
        TravelTileStates.PROMOCODES_WITH_SERVICE_DISABLED_EN.value,
        TravelTileStates.PARTNER_API_WITH_SERVICE_DISABLED_EN.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        CommonTileStates.TOOL_PLACE_EN.value,
        TravelTileStates.BANNERS_WITH_SERVICE_EN.value,
        TravelTileStates.PARTNER_LINKS_WITH_SERVICE_EN.value,
        TravelTileStates.WIDGETS_WITH_SERVICE_EN.value,
        TravelTileStates.PROMOCODES_WITH_SERVICE_DISABLED_EN.value,
        TravelTileStates.PARTNER_API_WITH_SERVICE_DISABLED_EN.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        TravelTileStates.BANNERS_WITH_SERVICE_EN.value,
        TravelTileStates.PARTNER_LINKS_WITH_SERVICE_EN.value,
        TravelTileStates.WIDGETS_WITH_SERVICE_EN.value,
        TravelTileStates.PROMOCODES_WITH_SERVICE_DISABLED_EN.value,
        TravelTileStates.PARTNER_API_WITH_SERVICE_DISABLED_EN.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TravelTileStates.BANNERS_WITH_SERVICE_EN.value,
        TravelTileStates.PARTNER_LINKS_WITH_SERVICE_EN.value,
        CommonTileStates.FILLING_ANKETA_TRIAL_EN.value,
        TravelTileStates.WIDGETS_WITH_SERVICE_EN.value,
        TravelTileStates.PARTNER_API_WITH_SERVICE_NOT_DISABLED_EN.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        CommonTileStates.DOCS_CHECKING_EN.value,
        TravelTileStates.BANNERS_WITH_SERVICE_EN.value,
        TravelTileStates.PARTNER_LINKS_WITH_SERVICE_EN.value,
        TravelTileStates.WIDGETS_WITH_SERVICE_EN.value,
        TravelTileStates.PROMOCODES_WITH_SERVICE_DISABLED_EN.value,
        TravelTileStates.PARTNER_API_WITH_SERVICE_DISABLED_EN.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TravelTileStates.BANNERS_WITH_SERVICE_EN.value,
        TravelTileStates.PARTNER_LINKS_WITH_SERVICE_EN.value,
        CommonTileStates.AUDI_ACTIONS_INFO_EN.value,
        TravelTileStates.WIDGETS_WITH_SERVICE_EN.value,
        TravelTileStates.PROMOCODES_WITH_SERVICE_EN.value,
        TravelTileStates.PARTNER_API_WITH_SERVICE_NOT_DISABLED_EN.value,
    ],
}

TRAVEL_OTHER_TILE_STATES_RU = {
    TimelineStatus.PLACE_ADDED: [],
    TimelineStatus.PLACE_CONFIRMED: [],
    TimelineStatus.PROGRAMS_CONNECTED: [
        TileStatesCombination.TRAVEL_TOOLS_RU.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        TileStatesCombination.TRAVEL_TOOLS_RU.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        TileStatesCombination.TRAVEL_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TileStatesCombination.TRAVEL_TOOLS_WITH_PARTNER_API_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        TileStatesCombination.TRAVEL_TOOLS_RU.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TileStatesCombination.TRAVEL_TOOLS_WITH_PARTNER_API_PROMOCODE_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.FIRST_PAYMENT: [
        TileStatesCombination.TRAVEL_TOOLS_WITH_PARTNER_API_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_RU.value,
    ],
    TimelineStatus.COMPLETE_REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_RU.value,
    ],
}
TRAVEL_OTHER_TILE_STATES_EN = {
    TimelineStatus.PLACE_ADDED: [],
    TimelineStatus.PLACE_CONFIRMED: [],
    TimelineStatus.PROGRAMS_CONNECTED: [
        TileStatesCombination.TRAVEL_TOOLS_EN.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        TileStatesCombination.TRAVEL_TOOLS_EN.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        TileStatesCombination.TRAVEL_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TileStatesCombination.TRAVEL_TOOLS_WITH_PARTNER_API_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        TileStatesCombination.TRAVEL_TOOLS_EN.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TileStatesCombination.TRAVEL_TOOLS_WITH_PARTNER_API_PROMOCODE_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.FIRST_PAYMENT: [
        TileStatesCombination.TRAVEL_TOOLS_WITH_PARTNER_API_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_EN.value,
    ],
    TimelineStatus.COMPLETE_REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_EN.value,
    ],
}
