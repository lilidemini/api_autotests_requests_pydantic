from enum import Enum

from common.onboarding.common.constants import TimelineStatus

from distribution_interface.backend.onboarding.common.test_data.tile_states import (
    CommonTileStates,
    GamesTileStates,
    MarketTileStates,
    TaxiTileStates,
    TileStatesCombination,
)


class OnboardingData(Enum):
    TAXI_RU = dict(
        cards_info=[
            TaxiTileStates.LINK_TO_APP_RU,
            TaxiTileStates.WIDGET_RU,
            TaxiTileStates.CALC_TAXI_WITH_SERVICE_RU,
            TaxiTileStates.LINK_TO_APP_PRO_RU,
        ],
        additional_card=None,
        header_info={
            TimelineStatus.PLACE_CONFIRMED: CommonTileStates.ADD_PLACE_INFO_RU,
            TimelineStatus.PROGRAMS_CONNECTED: CommonTileStates.PLACE_ON_MODERATION_RU,
            TimelineStatus.PLACE_CHECKED: CommonTileStates.TOOL_PLACE_RU,
            TimelineStatus.TOOL_PLACED: CommonTileStates.FILLING_ANKETA_TRIAL_RU,
            TimelineStatus.AUDI_ACTIONS: CommonTileStates.FILLING_ANKETA_TRIAL_RU,
            TimelineStatus.SIGNUP_FORM_FILLED: CommonTileStates.DOCS_CHECKING_RU,
            TimelineStatus.CONTRACT_CONCLUDED: CommonTileStates.AUDI_ACTIONS_INFO_RU,
        },
        tool_placed=CommonTileStates.TOOL_PLACE_RU,
        monetization_tools=TileStatesCombination.TAXI_TOOLS_RU,
        how_to_description="Если вы считаете креатив, где используется этот инструмент, рекламой, вы можете его "
        "зарегистрировать в ОРД Яндекса.\nДля этого нужно:\n1. Зайти в раздел «Маркировка», нажать "
        "на кнопку «Получить токен в ОРД Яндекса» и заполнить все необходимые поля.\n2. В рекламном"
        " креативе указать пометку «Реклама», наименование и ИНН: ИНН рекламодателя, токен "
        "«erid: ХХХХХХ».\n3. Ежемесячно заполнять данные о количестве показов каждого креатива в "
        "разделе «Маркировка».",
        target_actions=dict(
            title="Сводка",
            table_values=["Яндекс Go", "Поездки", "Первые поездки"],
        ),
    )
    TAXI_EN = dict(
        cards_info=[
            TaxiTileStates.LINK_TO_APP_EN,
            TaxiTileStates.WIDGET_EN,
            TaxiTileStates.CALC_TAXI_WITH_SERVICE_EN,
            TaxiTileStates.LINK_TO_APP_PRO_EN,
        ],
        additional_card=None,
        header_info={
            TimelineStatus.PLACE_CONFIRMED: CommonTileStates.ADD_PLACE_INFO_EN,
            TimelineStatus.PROGRAMS_CONNECTED: CommonTileStates.PLACE_ON_MODERATION_EN,
            TimelineStatus.PLACE_CHECKED: CommonTileStates.TOOL_PLACE_EN_UI,
            TimelineStatus.TOOL_PLACED: CommonTileStates.FILLING_ANKETA_TRIAL_EN_UI,
            TimelineStatus.AUDI_ACTIONS: CommonTileStates.FILLING_ANKETA_TRIAL_EN_UI,
            TimelineStatus.SIGNUP_FORM_FILLED: CommonTileStates.DOCS_CHECKING_EN,
            TimelineStatus.CONTRACT_CONCLUDED: CommonTileStates.AUDI_ACTIONS_INFO_EN,
        },
        tool_placed=CommonTileStates.TOOL_PLACE_EN_UI,
        monetization_tools=TileStatesCombination.TAXI_TOOLS_EN,
        how_to_description="If you consider the creative where this tool is used to be advertising, you can register "
        "it in the Yandex ORD.\nTo do this:\n1. Go to the «Labeling» section, click on the «Get a "
        "token in the Yandex ORD» button and fill in all the necessary fields.\n2. In the "
        "advertising creative, specify the mark «Advertising», the name and TIN of the advertiser,"
        " the token «erid: XXXXXX».\n3. Fill in monthly data on the number of impressions of each"
        " creative in the «Advertising labeling» section.",
        target_actions=dict(
            title="Summary", table_values=["Yandex Go", "Rides", "First rides"]
        ),
    )
    MARKET_RU = dict(
        cards_info=[
            MarketTileStates.PARTNER_LINKS_MARKET_RU,
            MarketTileStates.WIDGETS_MARKET_RU,
            MarketTileStates.ARTICLE_NUMBER_MARKET_RU,
        ],
        additional_card=MarketTileStates.MARKET_REFERRAL_PROGRAM_RU,
        header_info={
            TimelineStatus.PLACE_CONFIRMED: CommonTileStates.ADD_PLACE_INFO_RU,
            TimelineStatus.PROGRAMS_CONNECTED: CommonTileStates.PLACE_ON_MODERATION_RU,
            TimelineStatus.PLACE_CHECKED: CommonTileStates.TOOL_PLACE_RU,
            TimelineStatus.TOOL_PLACED: CommonTileStates.TOOL_PLACE_RU,
            TimelineStatus.AUDI_ACTIONS: CommonTileStates.FILLING_ANKETA_TRIAL_RU,
            TimelineStatus.SIGNUP_FORM_FILLED: CommonTileStates.DOCS_CHECKING_RU,
            TimelineStatus.CONTRACT_CONCLUDED: CommonTileStates.AUDI_ACTIONS_INFO_RU,
            TimelineStatus.REJECTED: CommonTileStates.CHOOSE_SERVICE_RU,
        },
        tool_placed=CommonTileStates.TOOL_PLACE_RU,
        monetization_tools=TileStatesCombination.MARKET_TOOLS_RU,
        how_to_description="Если вы считаете креатив, где используется этот инструмент, рекламой, вы можете его "
        "зарегистрировать в ОРД Яндекса.\nДля этого нужно:\n1. Зайти в раздел «Маркировка», нажать"
        " на кнопку «Получить токен в ОРД Яндекса» и заполнить все необходимые поля.\n2. "
        "В рекламном креативе указать пометку «Реклама», наименование и ИНН: ИНН рекламодателя, "
        "токен «erid: ХХХХХХ».\n3. Ежемесячно заполнять данные о количестве показов "
        "каждого креатива в разделе «Маркировка».",
        target_actions=dict(
            title="Сводка",
            table_values=[
                "Яндекс Маркет",
                "Визиты на Маркет",
                "Созданные заказы",
                "Подтвержденные заказы",
            ],
        ),
    )
    MARKET_EN = dict(
        cards_info=[
            MarketTileStates.PARTNER_LINKS_MARKET_EN,
            MarketTileStates.WIDGETS_MARKET_EN,
            MarketTileStates.ARTICLE_NUMBER_MARKET_EN,
        ],
        additional_card=MarketTileStates.MARKET_REFERRAL_PROGRAM_EN,
        header_info={
            TimelineStatus.PLACE_CONFIRMED: CommonTileStates.ADD_PLACE_INFO_EN,
            TimelineStatus.PROGRAMS_CONNECTED: CommonTileStates.PLACE_ON_MODERATION_EN,
            TimelineStatus.PLACE_CHECKED: CommonTileStates.TOOL_PLACE_EN_UI,
            TimelineStatus.TOOL_PLACED: CommonTileStates.TOOL_PLACE_EN_UI,
            TimelineStatus.AUDI_ACTIONS: CommonTileStates.FILLING_ANKETA_TRIAL_EN_UI,
            TimelineStatus.SIGNUP_FORM_FILLED: CommonTileStates.DOCS_CHECKING_EN,
            TimelineStatus.CONTRACT_CONCLUDED: CommonTileStates.AUDI_ACTIONS_INFO_EN,
            TimelineStatus.REJECTED: CommonTileStates.CHOOSE_SERVICE_EN,
        },
        tool_placed=CommonTileStates.TOOL_PLACE_EN_UI,
        monetization_tools=TileStatesCombination.MARKET_TOOLS_EN,
        how_to_description="If you consider the creative where this tool is used to be advertising, you can register "
        "it in the Yandex ORD.\nTo do this:\n1. Go to the «Labeling» section, click on the «Get a "
        "token in the Yandex ORD» button and fill in all the necessary fields.\n2. In the "
        "advertising creative, specify the mark «Advertising», the name and TIN of the advertiser, "
        "the token «erid: XXXXXX».\n3. Fill in monthly data on the number of impressions of each "
        "creative in the «Advertising labeling» section.",
        target_actions=dict(
            title="Summary",
            table_values=[
                "Yandex Market",
                "Visits to the Market",
                "Created orders",
                "Approved orders",
            ],
        ),
    )
    GAMES_RU = dict(
        cards_info=[GamesTileStates.BANNERS_RU],
        additional_card=None,
        header_info={
            TimelineStatus.PLACE_CONFIRMED: CommonTileStates.ADD_PLACE_INFO_RU,
            TimelineStatus.PROGRAMS_CONNECTED: CommonTileStates.PLACE_ON_MODERATION_RU,
            TimelineStatus.PLACE_CHECKED: CommonTileStates.FILLING_ANKETA_RU,
            TimelineStatus.TOOL_PLACED: CommonTileStates.TOOL_PLACE_RU,
            TimelineStatus.AUDI_ACTIONS: CommonTileStates.AUDI_ACTIONS_INFO_RU,
            TimelineStatus.SIGNUP_FORM_FILLED: CommonTileStates.DOCS_CHECKING_RU,
            TimelineStatus.CONTRACT_CONCLUDED: CommonTileStates.TOOL_PLACE_RU,
            TimelineStatus.REJECTED: CommonTileStates.CHOOSE_SERVICE_RU,
        },
        tool_placed=CommonTileStates.TOOL_PLACE_RU,
        monetization_tools=TileStatesCombination.GAMES_TOOLS_RU,
        how_to_description="Если вы считаете креатив, где используется этот инструмент, рекламой, вы можете его "
        "зарегистрировать в ОРД Яндекса.\nДля этого нужно:\n1. Зайти в раздел «Маркировка», нажать "
        "на кнопку «Получить токен в ОРД Яндекса» и заполнить все необходимые поля.\n2. В рекламном"
        " креативе указать пометку «Реклама», наименование и ИНН: ИНН рекламодателя, токен "
        "«erid: ХХХХХХ».\n3. Ежемесячно заполнять данные о количестве показов каждого креатива "
        "в разделе «Маркировка».",
        target_actions=dict(
            title="Сводка",
            table_values=[],
        ),
    )
    GAMES_EN = dict(
        cards_info=[GamesTileStates.BANNERS_EN],
        additional_card=None,
        header_info={
            TimelineStatus.PLACE_CONFIRMED: CommonTileStates.ADD_PLACE_INFO_EN,
            TimelineStatus.PROGRAMS_CONNECTED: CommonTileStates.PLACE_ON_MODERATION_EN,
            TimelineStatus.PLACE_CHECKED: CommonTileStates.FILLING_ANKETA_EN_UI,
            TimelineStatus.TOOL_PLACED: CommonTileStates.TOOL_PLACE_EN_UI,
            TimelineStatus.AUDI_ACTIONS: CommonTileStates.AUDI_ACTIONS_INFO_EN,
            TimelineStatus.SIGNUP_FORM_FILLED: CommonTileStates.DOCS_CHECKING_EN,
            TimelineStatus.CONTRACT_CONCLUDED: CommonTileStates.TOOL_PLACE_EN_UI,
            TimelineStatus.REJECTED: CommonTileStates.CHOOSE_SERVICE_EN,
        },
        tool_placed=CommonTileStates.TOOL_PLACE_EN_UI,
        monetization_tools=TileStatesCombination.GAMES_TOOLS_EN,
        how_to_description="If you consider the creative where this tool is used to be advertising, you can register "
        "it in the Yandex ORD.\nTo do this:\n1. Go to the «Labeling» section, click on the «Get a "
        "token in the Yandex ORD» button and fill in all the necessary fields.\n2. In the "
        "advertising creative, specify the mark «Advertising», the name and TIN of the advertiser, "
        "the token «erid: XXXXXX».\n3. Fill in monthly data on the number of impressions "
        "of each creative in the «Advertising labeling» section.",
        target_actions=dict(
            title="Summary",
            table_values=[],
        ),
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.cards_info = self.result["cards_info"]
        self.additional_card = self.result["additional_card"]
        self.header_info = self.result["header_info"]
        self.tool_placed = self.result["tool_placed"]
        self.monetization_tools = self.result["monetization_tools"]
        self.how_to_description = self.result["how_to_description"]
        self.target_actions = self.result["target_actions"]


class OnboardingTestData:
    def __init__(self, service: str, lang: str) -> None:
        self.service = service
        self.lang = lang
        self.add_place_data = OnboardingData[f"{self.service}_{self.lang.upper()}"]
