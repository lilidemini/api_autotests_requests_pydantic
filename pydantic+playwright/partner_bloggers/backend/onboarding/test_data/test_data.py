from enum import Enum

from common.onboarding.common.constants import TimelineStatus
from common.onboarding.common.models import FilterModel
from partner_bloggers.backend.onboarding.test_data.tile_states import CPATileStates

COMMON_TILE_STATES = [
    CPATileStates.MONTH_STAT.value,
    CPATileStates.POST_HISTORY.value,
    CPATileStates.USEFUL_LINKS.value,
]


class TileStates(Enum):
    PLACE_ADDED = [
        CPATileStates.USEFUL_LINKS.value,
        CPATileStates.CONFIRMING_CHECK.value,
    ]
    PLACE_CONFIRMED = [
        CPATileStates.USEFUL_LINKS.value,
        CPATileStates.PLACE_ON_MODERATION.value,
    ]
    PLACE_CHECKED = [CPATileStates.EMPTY_ADS_CONTENT.value]
    SIGNUP_FORM_FILLED = [
        *COMMON_TILE_STATES,
        CPATileStates.REFERRAL_PROGRAM.value,
        CPATileStates.DOCS_CHECKING.value,
    ]
    TOOL_PLACED = [
        *COMMON_TILE_STATES,
        CPATileStates.REFERRAL_PROGRAM.value,
    ]
    AUDI_ACTIONS = [
        *COMMON_TILE_STATES,
        CPATileStates.REFERRAL_PROGRAM.value,
        CPATileStates.FILLING_ANKETA_TRIAL.value,
    ]
    TARGET_ACTIONS = [
        *COMMON_TILE_STATES,
        CPATileStates.ACT_CONCLUDED.value,
    ]
    CONTRACT_CONCLUDED = [*COMMON_TILE_STATES]
    FIRST_PAYMENT = [*COMMON_TILE_STATES]

    @classmethod
    def get_tile_state(cls, step: TimelineStatus) -> list:
        return cls[step.name].value


class OtherTileStates(Enum):
    PLACE_ADDED = []
    PLACE_CONFIRMED = []
    PLACE_CHECKED = []
    SIGNUP_FORM_FILLED = [CPATileStates.AUDI_ACTION.value]
    TOOL_PLACED = [CPATileStates.AUDI_ACTION.value]
    AUDI_ACTIONS = [CPATileStates.AUDI_ACTION.value]
    TARGET_ACTIONS = [CPATileStates.AUDI_ACTION.value]
    CONTRACT_CONCLUDED = [CPATileStates.AUDI_ACTION.value]
    FIRST_PAYMENT = [CPATileStates.AUDI_ACTION.value]
    REJECTED = [
        CPATileStates.NO_MODERATED_PLACE.value,
    ]
    COMPLETE_REJECTED = [
        CPATileStates.NO_MODERATED_PLACE.value,
    ]

    @classmethod
    def get_other_tile_state(cls, step: TimelineStatus) -> list:
        return cls[step.name].value


FIXED_PERIOD = [
    FilterModel(title="этот месяц", value=5),
    FilterModel(title="90 дней", value=13),
    FilterModel(title="этот год", value=6),
]

PACK_DOMAIN = FilterModel(title="по всем блогам", value=[])
