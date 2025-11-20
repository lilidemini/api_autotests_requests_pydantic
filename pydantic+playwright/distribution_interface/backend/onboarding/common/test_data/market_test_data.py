from common.onboarding.common.constants import TimelineStatus

from distribution_interface.backend.onboarding.common.test_data.tile_states import (
    CommonTileStates,
    MarketTileStates,
    TileStatesCombination,
)

MARKET_TILE_STATES_RU = {
    TimelineStatus.PLACE_ADDED: [
        CommonTileStates.CONFIRMING_CHECK_RU.value,
    ],
    TimelineStatus.PLACE_CONFIRMED: [
        CommonTileStates.PARTNER_PROGRAMS_RU.value,
        CommonTileStates.ADD_PLACE_INFO_RU.value,
    ],
    TimelineStatus.PROGRAMS_CONNECTED: [
        MarketTileStates.PARTNER_LINKS_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.WIDGETS_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.PROMOCODE_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.STUDYING_MARKET_WITH_SERVICE_RU.value,
        CommonTileStates.PLACE_ON_MODERATION_RU.value,
        MarketTileStates.ARTICLE_NUMBER_MARKET_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        CommonTileStates.TOOL_PLACE_RU.value,
        MarketTileStates.PARTNER_LINKS_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.WIDGETS_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.PROMOCODE_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.STUDYING_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.ARTICLE_NUMBER_MARKET_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        MarketTileStates.PARTNER_LINKS_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.WIDGETS_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.PROMOCODE_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.STUDYING_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.ARTICLE_NUMBER_MARKET_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        MarketTileStates.PARTNER_LINKS_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.WIDGETS_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.PROMOCODE_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.STUDYING_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.ARTICLE_NUMBER_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.MARKET_REFERRAL_PROGRAM_RU.value,
        CommonTileStates.FILLING_ANKETA_TRIAL_RU.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        CommonTileStates.DOCS_CHECKING_RU.value,
        MarketTileStates.PARTNER_LINKS_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.WIDGETS_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.PROMOCODE_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.STUDYING_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.ARTICLE_NUMBER_MARKET_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        MarketTileStates.MARKET_REFERRAL_PROGRAM_RU.value,
        CommonTileStates.AUDI_ACTIONS_INFO_RU.value,
        MarketTileStates.PARTNER_LINKS_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.WIDGETS_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.PROMOCODE_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.STUDYING_MARKET_WITH_SERVICE_RU.value,
        MarketTileStates.ARTICLE_NUMBER_MARKET_WITH_SERVICE_RU.value,
    ],
}

MARKET_TILE_STATES_EN = {
    TimelineStatus.PLACE_ADDED: [
        CommonTileStates.CONFIRMING_CHECK_EN.value,
    ],
    TimelineStatus.PLACE_CONFIRMED: [
        CommonTileStates.PARTNER_PROGRAMS_EN.value,
        CommonTileStates.ADD_PLACE_INFO_EN.value,
    ],
    TimelineStatus.PROGRAMS_CONNECTED: [
        MarketTileStates.PARTNER_LINKS_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.WIDGETS_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.PROMOCODE_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.STUDYING_MARKET_WITH_SERVICE_EN.value,
        CommonTileStates.PLACE_ON_MODERATION_EN.value,
        MarketTileStates.ARTICLE_NUMBER_MARKET_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        CommonTileStates.TOOL_PLACE_EN.value,
        MarketTileStates.PARTNER_LINKS_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.WIDGETS_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.PROMOCODE_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.STUDYING_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.ARTICLE_NUMBER_MARKET_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        MarketTileStates.PARTNER_LINKS_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.WIDGETS_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.PROMOCODE_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.STUDYING_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.ARTICLE_NUMBER_MARKET_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        MarketTileStates.PARTNER_LINKS_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.WIDGETS_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.PROMOCODE_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.STUDYING_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.ARTICLE_NUMBER_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.MARKET_REFERRAL_PROGRAM_EN.value,
        CommonTileStates.FILLING_ANKETA_TRIAL_EN.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        CommonTileStates.DOCS_CHECKING_EN.value,
        MarketTileStates.PARTNER_LINKS_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.WIDGETS_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.PROMOCODE_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.STUDYING_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.ARTICLE_NUMBER_MARKET_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        MarketTileStates.MARKET_REFERRAL_PROGRAM_EN.value,
        CommonTileStates.AUDI_ACTIONS_INFO_EN.value,
        MarketTileStates.PARTNER_LINKS_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.WIDGETS_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.PROMOCODE_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.STUDYING_MARKET_WITH_SERVICE_EN.value,
        MarketTileStates.ARTICLE_NUMBER_MARKET_WITH_SERVICE_EN.value,
    ],
}

MARKET_OTHER_TILE_STATES_RU = {
    TimelineStatus.PLACE_ADDED: [],
    TimelineStatus.PLACE_CONFIRMED: [],
    TimelineStatus.PROGRAMS_CONNECTED: [
        TileStatesCombination.MARKET_TOOLS_RU.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        TileStatesCombination.MARKET_TOOLS_RU.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        TileStatesCombination.MARKET_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TileStatesCombination.MARKET_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        TileStatesCombination.MARKET_TOOLS_RU.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TileStatesCombination.MARKET_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.FIRST_PAYMENT: [
        TileStatesCombination.MARKET_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_RU.value,
    ],
    TimelineStatus.COMPLETE_REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_RU.value,
    ],
}

MARKET_OTHER_TILE_STATES_EN = {
    TimelineStatus.PLACE_ADDED: [],
    TimelineStatus.PLACE_CONFIRMED: [],
    TimelineStatus.PROGRAMS_CONNECTED: [
        TileStatesCombination.MARKET_TOOLS_EN.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        TileStatesCombination.MARKET_TOOLS_EN.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        TileStatesCombination.MARKET_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TileStatesCombination.MARKET_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        TileStatesCombination.MARKET_TOOLS_EN.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TileStatesCombination.MARKET_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.FIRST_PAYMENT: [
        TileStatesCombination.MARKET_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_EN.value,
    ],
    TimelineStatus.COMPLETE_REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_EN.value,
    ],
}
