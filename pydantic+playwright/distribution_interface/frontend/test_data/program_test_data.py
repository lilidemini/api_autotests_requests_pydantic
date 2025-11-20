from enum import Enum

from common.services.test_data import Service

from distribution_interface.backend.onboarding.common.test_data.tile_states import (
    MarketTileStates,
    TaxiTileStates,
)

RU_BASE_DATA = dict(
    page_heading="Программы для площадки",
    connect_to_program="Подключение к партнёрской программе «{service_title}»",
    agreement="Продолжая, вы принимаете Соглашение о порядке работы в тестовом режиме и "
    "подтверждаете создание для вас уникальных идентификаторов пакета дистрибуции «{service_title}».",
    trial_period_started="Начат тестовый период",
    place_checking="Площадка на проверке",
    connect_to_program_button="Подключиться к программе",
    no_connected_programs_title="Подключённых программ пока нет",
    no_connected_programs_description="Здесь будут программы, с которыми вы начали работать. "
    "Выберите программу из каталога и нажмите «Подключиться к программе»",
    select_program="Выбрать программу",
    disclaimer="Информация не является публичной офертой, частью договора или заверениями об обстоятельствах."
    "\nПолные условия сотрудничества вы можете найти в договоре, который заключили с Яндексом.",
    all_programs="Все программы",
    my_programs="Мои программы",
)
EN_BASE_DATA = dict(
    page_heading="Programs for place",
    connect_to_program="Connect to the affiliate program «{service_title}»",
    agreement="By continuing, you accept the Trial Distribution Agreement and is confirmed to provide "
    "you with the unique identifiers of the distribution package «{service_title}»",
    trial_period_started="Trial period started",
    place_checking="Place on moderation",
    connect_to_program_button="Connect program",
    no_connected_programs_title="There are no connected programs yet",
    no_connected_programs_description="Here will be the programs you are working with. "
    "Select a program from the catalog and click «Connect to program»",
    select_program="Select program",
    disclaimer="The information is not a public offer, part of a contract or representations about "
    "circumstances.\nYou can find the full terms of cooperation in the agreement you entered into with Yandex.",
    all_programs="All programs",
    my_programs="My programs",
)


class ProgramsData(Enum):
    MARKET_RU = (
        dict(create_link=MarketTileStates.PARTNER_LINKS_MARKET_RU.value.action.caption)
        | RU_BASE_DATA
    )
    MARKET_EN = (
        dict(create_link=MarketTileStates.PARTNER_LINKS_MARKET_EN.value.action.caption)
        | EN_BASE_DATA
    )
    TAXI_RU = (
        dict(create_link=TaxiTileStates.LINK_TO_APP_RU.value.action.caption)
        | RU_BASE_DATA
    )
    TAXI_EN = (
        dict(create_link=TaxiTileStates.LINK_TO_APP_EN.value.action.caption)
        | EN_BASE_DATA
    )
    GAMES_RU = dict(create_link="") | RU_BASE_DATA
    GAMES_EN = dict(create_link="") | EN_BASE_DATA

    def __init__(self, *dct):
        self.result = dct[0]
        self.page_heading = self.result["page_heading"]
        self.connect_to_program = self.result["connect_to_program"]
        self.agreement = self.result["agreement"]
        self.trial_period_started = self.result["trial_period_started"]
        self.place_checking = self.result["place_checking"]
        self.create_link = self.result["create_link"]
        self.connect_to_program_button = self.result["connect_to_program_button"]
        self.select_program = self.result["select_program"]
        self.no_connected_programs_title = self.result["no_connected_programs_title"]
        self.no_connected_programs_description = self.result[
            "no_connected_programs_description"
        ]
        self.select_program = self.result["select_program"]
        self.disclaimer = self.result["disclaimer"]
        self.all_programs = self.result["all_programs"]
        self.my_programs = self.result["my_programs"]


class ProgramsTestData:
    def __init__(self, lang: str, service: Service = Service.MARKET) -> None:
        self.programs_data = ProgramsData[f"{service.name}_{lang.upper()}"]


class ProgramsStatus(Enum):
    APPROVED = {
        "ru": "Площадка одобрена",
        "en": "Place approved",
    }
    EXCLUDED = {
        "ru": "Площадка исключена из договора",
        "en": "Place excluded from contract",
    }
    NOT_ALLOWED = {
        "ru": "Подключение недоступно",
        "en": "Offer is not allowed",
    }


class ProgramsTooltip(Enum):
    NOT_ALLOWED = {
        "ru": "Тип вашей площадки не подходит для работы с программой",
        "en": "The type of your site is not suitable for working with the program",
    }
    CONFIRM_PLACE = {
        "ru": "Площадка не подтверждена. Подтвердите свои права на нее в разделе «Дашборд»",
        "en": "The place has not been confirmed. Confirm your rights to it in the Dashboard",
    }
