from common.onboarding.common.constants import TimelineStatus

from distribution_interface.backend.onboarding.common.test_data.tile_states import (
    CommonTileStates,
    CorpBrowserTileStates,
    TileStatesCombination,
)

CORP_BROWSER_TILE_STATES_RU = {
    TimelineStatus.PLACE_ADDED: [
        CommonTileStates.CONFIRMING_CHECK_RU.value,
    ],
    TimelineStatus.PLACE_CONFIRMED: [
        CommonTileStates.PARTNER_PROGRAMS_RU.value,
        CommonTileStates.ADD_PLACE_INFO_RU.value,
    ],
    TimelineStatus.PROGRAMS_CONNECTED: [
        CommonTileStates.PLACE_ON_MODERATION_RU.value,
        CorpBrowserTileStates.PARTNER_LINKS_WITH_SERVICE_DISABLED_RU.value,
        CorpBrowserTileStates.BANNERS_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        CommonTileStates.TOOL_PLACE_RU.value,
        CorpBrowserTileStates.PARTNER_LINKS_WITH_SERVICE_DISABLED_RU.value,
        CorpBrowserTileStates.PLACE_MODERATED_RU.value,
        CorpBrowserTileStates.BANNERS_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        CorpBrowserTileStates.PARTNER_LINKS_WITH_SERVICE_DISABLED_RU.value,
        CorpBrowserTileStates.AUDI_ACTIONS_RU.value,
        CorpBrowserTileStates.BANNERS_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        CommonTileStates.FILLING_ANKETA_TRIAL_RU.value,
        CorpBrowserTileStates.PARTNER_LINKS_WITH_SERVICE_DISABLED_RU.value,
        CorpBrowserTileStates.BANNERS_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        CommonTileStates.DOCS_CHECKING_RU.value,
        CorpBrowserTileStates.PARTNER_LINKS_WITH_SERVICE_DISABLED_RU.value,
        CorpBrowserTileStates.BANNERS_WITH_SERVICE_RU.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        CommonTileStates.AUDI_ACTIONS_INFO_RU.value,
        CorpBrowserTileStates.PARTNER_LINKS_WITH_SERVICE_DISABLED_RU.value,
        CorpBrowserTileStates.BANNERS_WITH_SERVICE_RU.value,
    ],
}
CORP_BROWSER_TILE_STATES_EN = {
    TimelineStatus.PLACE_ADDED: [
        CommonTileStates.CONFIRMING_CHECK_EN.value,
    ],
    TimelineStatus.PLACE_CONFIRMED: [
        CommonTileStates.PARTNER_PROGRAMS_EN.value,
        CommonTileStates.ADD_PLACE_INFO_EN.value,
    ],
    TimelineStatus.PROGRAMS_CONNECTED: [
        CommonTileStates.PLACE_ON_MODERATION_EN.value,
        CorpBrowserTileStates.PARTNER_LINKS_WITH_SERVICE_DISABLED_EN.value,
        CorpBrowserTileStates.BANNERS_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        CommonTileStates.TOOL_PLACE_EN.value,
        CorpBrowserTileStates.PARTNER_LINKS_WITH_SERVICE_DISABLED_EN.value,
        CorpBrowserTileStates.PLACE_MODERATED_EN.value,
        CorpBrowserTileStates.BANNERS_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        CorpBrowserTileStates.PARTNER_LINKS_WITH_SERVICE_DISABLED_EN.value,
        CorpBrowserTileStates.AUDI_ACTIONS_EN.value,
        CorpBrowserTileStates.BANNERS_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        CommonTileStates.FILLING_ANKETA_TRIAL_EN.value,
        CorpBrowserTileStates.PARTNER_LINKS_WITH_SERVICE_DISABLED_EN.value,
        CorpBrowserTileStates.BANNERS_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        CommonTileStates.DOCS_CHECKING_EN.value,
        CorpBrowserTileStates.PARTNER_LINKS_WITH_SERVICE_DISABLED_EN.value,
        CorpBrowserTileStates.BANNERS_WITH_SERVICE_EN.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        CommonTileStates.AUDI_ACTIONS_INFO_EN.value,
        CorpBrowserTileStates.PARTNER_LINKS_WITH_SERVICE_DISABLED_EN.value,
        CorpBrowserTileStates.BANNERS_WITH_SERVICE_EN.value,
    ],
}

CORP_BROWSER_OTHER_TILE_STATES_RU = {
    TimelineStatus.PLACE_ADDED: [],
    TimelineStatus.PLACE_CONFIRMED: [],
    TimelineStatus.PROGRAMS_CONNECTED: [
        TileStatesCombination.CORP_BROWSER_TOOLS_RU.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        TileStatesCombination.CORP_BROWSER_TOOLS_RU.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        TileStatesCombination.CORP_BROWSER_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TileStatesCombination.CORP_BROWSER_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        TileStatesCombination.CORP_BROWSER_TOOLS_RU.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TileStatesCombination.CORP_BROWSER_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.FIRST_PAYMENT: [
        TileStatesCombination.CORP_BROWSER_TOOLS_RU.value,
        CommonTileStates.AUDI_ACTION_RU.value,
    ],
    TimelineStatus.REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_RU.value,
    ],
    TimelineStatus.COMPLETE_REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_RU.value,
    ],
}
CORP_BROWSER_OTHER_TILE_STATES_EN = {
    TimelineStatus.PLACE_ADDED: [],
    TimelineStatus.PLACE_CONFIRMED: [],
    TimelineStatus.PROGRAMS_CONNECTED: [
        TileStatesCombination.CORP_BROWSER_TOOLS_EN.value,
    ],
    TimelineStatus.PLACE_CHECKED: [
        TileStatesCombination.CORP_BROWSER_TOOLS_EN.value,
    ],
    TimelineStatus.TOOL_PLACED: [
        TileStatesCombination.CORP_BROWSER_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.AUDI_ACTIONS: [
        TileStatesCombination.CORP_BROWSER_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.SIGNUP_FORM_FILLED: [
        TileStatesCombination.CORP_BROWSER_TOOLS_EN.value,
    ],
    TimelineStatus.CONTRACT_CONCLUDED: [
        TileStatesCombination.CORP_BROWSER_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.FIRST_PAYMENT: [
        TileStatesCombination.CORP_BROWSER_TOOLS_EN.value,
        CommonTileStates.AUDI_ACTION_EN.value,
    ],
    TimelineStatus.REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_EN.value,
    ],
    TimelineStatus.COMPLETE_REJECTED: [
        CommonTileStates.CHOOSE_SERVICE_EN.value,
    ],
}
