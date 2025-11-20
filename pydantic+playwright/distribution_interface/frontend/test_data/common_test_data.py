from enum import Enum

PLACE_TYPES_VALUES_RU = [
    "Группа в соцсети",
    "Агрегатор отзывов",
    "Контентный сайт",
    "Купонный или промокодный агрегатор",
    "Кэшбэк-сервис",
    "Партнерская сеть",
    "Разработчик ПО или Мобильное приложение",
    "Сайты, предлагающие платные услуги",
    "Сервисы бронирований",
    "Сервисные центры и магазины цифровой техники и электроники",
    "Товарная витрина",
    "Банки и банковские продукты",
    "Другое",
    "Программа лояльности",
]
PLACE_TYPES_VALUES_EN = [
    "Public page in social network",
    "Review aggregator",
    "Content site",
    "Coupon (promotion code) aggregator",
    "Cashback service",
    "Affiliate network",
    "Software developer or Mobile app",
    "Websites with paid services",
    "Booking services",
    "Service centers and stores of digital equipment and electronics",
    "Showcase",
    "Banks and banking products",
    "Other",
    "Loyalty program",
]


class CommonData(Enum):
    RU = dict(
        place_types_values=PLACE_TYPES_VALUES_RU,
    )
    EN = dict(
        place_types_values=PLACE_TYPES_VALUES_EN,
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.place_types_values = self.result["place_types_values"]


class CommonTestData:
    def __init__(self, lang: str) -> None:
        self.lang = lang
        self.common_test_data = CommonData[self.lang.upper()]
