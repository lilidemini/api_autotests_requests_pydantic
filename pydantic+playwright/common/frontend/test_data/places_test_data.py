from enum import Enum


class PlacesData(Enum):
    RU = dict(
        place_page_heading="Площадки",
        status_button_confirm_place="Подтвердить права",
        status_button_select_program="Выбрать программу",
        no_places_title="Площадок пока нет",
        no_places_subtitle="Чтобы подключиться к партнёрской программе вам нужно "
        "добавить хотя бы одну площадку для размещения контента.",
        button_add_place="Добавить площадку",
        button_hide_hidden_places="Спрятать скрытые",
        button_show_hidden_places="Показать скрытые",
        button_hide_place="Скрыть площадку",
        button_show_place="Показать площадку",
    )
    EN = dict(
        place_page_heading="Places",
        status_button_confirm_place="Confirm rights",
        status_button_select_program="Select program",
        no_places_title="There are no places yet",
        no_places_subtitle="To connect to the affiliate program you need to add "
        "at least one place for posting content. More",
        button_add_place="Add place",
        button_hide_hidden_places="Don’t show hidden",
        button_show_hidden_places="Show hidden",
        button_hide_place="Hide place",
        button_show_place="Show place",
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.place_page_heading = self.result["place_page_heading"]
        self.status_button_confirm_place = self.result["status_button_confirm_place"]
        self.status_button_select_program = self.result["status_button_select_program"]
        self.no_places_title = self.result["no_places_title"]
        self.no_places_subtitle = self.result["no_places_subtitle"]
        self.button_add_place = self.result["button_add_place"]
        self.button_hide_hidden_places = self.result["button_hide_hidden_places"]
        self.button_show_hidden_places = self.result["button_show_hidden_places"]
        self.button_hide_place = self.result["button_hide_place"]
        self.button_show_place = self.result["button_show_place"]


class PlacesTestData:
    def __init__(self, lang: str) -> None:
        self.places_data = PlacesData[lang.upper()]
