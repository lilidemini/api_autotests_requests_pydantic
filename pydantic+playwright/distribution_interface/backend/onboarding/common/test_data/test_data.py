from common.onboarding.common.models import TestData
from common.services.test_data import Service

from distribution_interface.backend.onboarding.common.test_data.corp_browser_test_data import (
    CORP_BROWSER_OTHER_TILE_STATES_EN,
    CORP_BROWSER_OTHER_TILE_STATES_RU,
    CORP_BROWSER_TILE_STATES_EN,
    CORP_BROWSER_TILE_STATES_RU,
)
from distribution_interface.backend.onboarding.common.test_data.eda_test_data import (
    EDA_OTHER_TILE_STATES_EN,
    EDA_OTHER_TILE_STATES_RU,
    EDA_TILE_STATES_EN,
    EDA_TILE_STATES_RU,
)
from distribution_interface.backend.onboarding.common.test_data.games_test_data import (
    GAMES_OTHER_TILE_STATES_EN,
    GAMES_OTHER_TILE_STATES_RU,
    GAMES_TILE_STATES_EN,
    GAMES_TILE_STATES_RU,
)
from distribution_interface.backend.onboarding.common.test_data.market_test_data import (
    MARKET_OTHER_TILE_STATES_EN,
    MARKET_OTHER_TILE_STATES_RU,
    MARKET_TILE_STATES_EN,
    MARKET_TILE_STATES_RU,
)
from distribution_interface.backend.onboarding.common.test_data.taxi_test_data import (
    TAXI_OTHER_TILE_STATES_EN,
    TAXI_OTHER_TILE_STATES_RU,
    TAXI_TILE_STATES_EN,
    TAXI_TILE_STATES_RU,
)
from distribution_interface.backend.onboarding.common.test_data.travel_test_data import (
    TRAVEL_OTHER_TILE_STATES_EN,
    TRAVEL_OTHER_TILE_STATES_RU,
    TRAVEL_TILE_STATES_EN,
    TRAVEL_TILE_STATES_RU,
)

TEST_DATA_MAPPING = {
    "RU": {
        Service.MARKET: TestData(
            tile_states=MARKET_TILE_STATES_RU,
            other_tile_states=MARKET_OTHER_TILE_STATES_RU,
        ),
        Service.TRAVEL: TestData(
            tile_states=TRAVEL_TILE_STATES_RU,
            other_tile_states=TRAVEL_OTHER_TILE_STATES_RU,
        ),
        Service.TAXI: TestData(
            tile_states=TAXI_TILE_STATES_RU, other_tile_states=TAXI_OTHER_TILE_STATES_RU
        ),
        Service.GAMES: TestData(
            tile_states=GAMES_TILE_STATES_RU,
            other_tile_states=GAMES_OTHER_TILE_STATES_RU,
        ),
        Service.CORP_BROWSER: TestData(
            tile_states=CORP_BROWSER_TILE_STATES_RU,
            other_tile_states=CORP_BROWSER_OTHER_TILE_STATES_RU,
        ),
        Service.EDA: TestData(
            tile_states=EDA_TILE_STATES_RU, other_tile_states=EDA_OTHER_TILE_STATES_RU
        ),
    },
    "EN": {
        Service.MARKET: TestData(
            tile_states=MARKET_TILE_STATES_EN,
            other_tile_states=MARKET_OTHER_TILE_STATES_EN,
        ),
        Service.TRAVEL: TestData(
            tile_states=TRAVEL_TILE_STATES_EN,
            other_tile_states=TRAVEL_OTHER_TILE_STATES_EN,
        ),
        Service.TAXI: TestData(
            tile_states=TAXI_TILE_STATES_EN, other_tile_states=TAXI_OTHER_TILE_STATES_EN
        ),
        Service.GAMES: TestData(
            tile_states=GAMES_TILE_STATES_EN,
            other_tile_states=GAMES_OTHER_TILE_STATES_EN,
        ),
        Service.CORP_BROWSER: TestData(
            tile_states=CORP_BROWSER_TILE_STATES_EN,
            other_tile_states=CORP_BROWSER_OTHER_TILE_STATES_EN,
        ),
        Service.EDA: TestData(
            tile_states=EDA_TILE_STATES_EN, other_tile_states=EDA_OTHER_TILE_STATES_EN
        ),
    },
}
