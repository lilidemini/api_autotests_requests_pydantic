from common.onboarding.common.constants import TimelineStatus

from distribution_interface.backend.onboarding.common.test_data.tile_states import (
    CommonTileStates,
    TaxiTileStates,
    TileStatesCombination,
)

TAXI_TILE_STATES_RU = {
    TimelineStatus.PLACE_ADDED: [
        CommonTileStates.CONFIRMING_CHECK_RU.value,
    ],
    TimelineStatus.PLACE_CONFIRMED: [
        CommonTileStates.PARTNER_PROGRAMS_RU.value,
        CommonTileStates.ADD_PLACE_INFO_RU.value,
    ],
    TimelineStatus.PROGRAMS_CONNECTED: [
        CommonTileStates.PLACE_ON_MODERATION_RU.value,
        TaxiTileStates.WIDGET_WITH_SERVICE_RU.value,
        TaxiTileStates.CALC_TAXI_WITH_SERVICE_RU.value,
        TaxiTileStates.LINK_TO_APP_WITH_SERVICE_RU.value,
        TaxiTileStates.LINK_TO_APP_PRO_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        CommonTileStates.TOOL_PLACE_RU.value,
        TaxiTileStates.WIDGET_WITH_SERVICE_RU.value,
        TaxiTileStates.CALC_TAXI_WITH_SERVICE_RU.value,
        TaxiTileStates.LINK_TO_APP_WITH_SERVICE_RU.value,
        TaxiTileStates.LINK_TO_APP_PRO_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        TaxiTileStates.WIDGET_WITH_SERVICE_RU.value,
        TaxiTileStates.CALC_TAXI_WITH_SERVICE_RU.value,
        CommonTileStates.FILLING_ANKETA_TRIAL_RU.value,
        TaxiTileStates.LINK_TO_APP_WITH_SERVICE_RU.value,
        TaxiTileStates.LINK_TO_APP_PRO_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TaxiTileStates.WIDGET_WITH_SERVICE_RU.value,
        TaxiTileStates.CALC_TAXI_WITH_SERVICE_RU.value,
        CommonTileStates.AUDI_ACTIONS_INFO_RU.value,
        TaxiTileStates.LINK_TO_APP_WITH_SERVICE_RU.value,
        TaxiTileStates.LINK_TO_APP_PRO_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        CommonTileStates.DOCS_CHECKING_RU.value,
        TaxiTileStates.WIDGET_WITH_SERVICE_RU.value,
        TaxiTileStates.CALC_TAXI_WITH_SERVICE_RU.value,
        TaxiTileStates.LINK_TO_APP_WITH_SERVICE_RU.value,
        TaxiTileStates.LINK_TO_APP_PRO_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TaxiTileStates.WIDGET_WITH_SERVICE_RU.value,
        TaxiTileStates.CALC_TAXI_WITH_SERVICE_RU.value,
        CommonTileStates.AUDI_ACTIONS_INFO_RU.value,
        TaxiTileStates.LINK_TO_APP_WITH_SERVICE_RU.value,
        TaxiTileStates.LINK_TO_APP_PRO_WITH_SERVICE_RU.value,
    ],
}
TAXI_TILE_STATES_EN = {
    TimelineStatus.PLACE_ADDED: [
        CommonTileStates.CONFIRMING_CHECK_EN.value,
    ],
    TimelineStatus.PLACE_CONFIRMED: [
        CommonTileStates.PARTNER_PROGRAMS_EN.value,
        CommonTileStates.ADD_PLACE_INFO_EN.value,
    ],
    TimelineStatus.PROGRAMS_CONNECTED: [
        CommonTileStates.PLACE_ON_MODERATION_EN.value,
        TaxiTileStates.WIDGET_WITH_SERVICE_EN.value,
        TaxiTileStates.CALC_TAXI_WITH_SERVICE_EN.value,
        TaxiTileStates.LINK_TO_APP_WITH_SERVICE_EN.value,
        TaxiTileStates.LINK_TO_APP_PRO_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        CommonTileStates.TOOL_PLACE_EN.value,
        TaxiTileStates.WIDGET_WITH_SERVICE_EN.value,
        TaxiTileStates.CALC_TAXI_WITH_SERVICE_EN.value,
        TaxiTileStates.LINK_TO_APP_WITH_SERVICE_EN.value,
        TaxiTileStates.LINK_TO_APP_PRO_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        TaxiTileStates.WIDGET_WITH_SERVICE_EN.value,
        TaxiTileStates.CALC_TAXI_WITH_SERVICE_EN.value,
        CommonTileStates.FILLING_ANKETA_TRIAL_EN.value,
        TaxiTileStates.LINK_TO_APP_WITH_SERVICE_EN.value,
        TaxiTileStates.LINK_TO_APP_PRO_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TaxiTileStates.WIDGET_WITH_SERVICE_EN.value,
        TaxiTileStates.CALC_TAXI_WITH_SERVICE_EN.value,
        CommonTileStates.AUDI_ACTIONS_INFO_EN.value,
        TaxiTileStates.LINK_TO_APP_WITH_SERVICE_EN.value,
        TaxiTileStates.LINK_TO_APP_PRO_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        CommonTileStates.DOCS_CHECKING_EN.value,
        TaxiTileStates.WIDGET_WITH_SERVICE_EN.value,
        TaxiTileStates.CALC_TAXI_WITH_SERVICE_EN.value,
        TaxiTileStates.LINK_TO_APP_WITH_SERVICE_EN.value,
        TaxiTileStates.LINK_TO_APP_PRO_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TaxiTileStates.WIDGET_WITH_SERVICE_EN.value,
        TaxiTileStates.CALC_TAXI_WITH_SERVICE_EN.value,
        CommonTileStates.AUDI_ACTIONS_INFO_EN.value,
        TaxiTileStates.LINK_TO_APP_WITH_SERVICE_EN.value,
        TaxiTileStates.LINK_TO_APP_PRO_WITH_SERVICE_EN.value,
    ],
}

TAXI_OTHER_TILE_STATES_RU = {
    TimelineStatus.PLACE_ADDED: [],
    TimelineStatus.PLACE_CONFIRMED: [],
    TimelineStatus.PROGRAMS_CONNECTED: [
        TileStatesCombination.TAXI_TOOLS_RU.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        TileStatesCombination.TAXI_TOOLS_RU.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        TileStatesCombination.TAXI_TOOLS_RU.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TileStatesCombination.TAXI_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        TileStatesCombination.TAXI_TOOLS_RU.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TileStatesCombination.TAXI_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.FIRST_PAYMENT: [
        TileStatesCombination.TAXI_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_RU.value,
    ],
    TimelineStatus.COMPLETE_REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_RU.value,
    ],
}
TAXI_OTHER_TILE_STATES_EN = {
    TimelineStatus.PLACE_ADDED: [],
    TimelineStatus.PLACE_CONFIRMED: [],
    TimelineStatus.PROGRAMS_CONNECTED: [
        TileStatesCombination.TAXI_TOOLS_EN.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        TileStatesCombination.TAXI_TOOLS_EN.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        TileStatesCombination.TAXI_TOOLS_EN.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TileStatesCombination.TAXI_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        TileStatesCombination.TAXI_TOOLS_EN.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TileStatesCombination.TAXI_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.FIRST_PAYMENT: [
        TileStatesCombination.TAXI_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_EN.value,
    ],
    TimelineStatus.COMPLETE_REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_EN.value,
    ],
}
