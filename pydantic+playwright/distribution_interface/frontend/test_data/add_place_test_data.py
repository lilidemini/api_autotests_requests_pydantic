from enum import Enum

DROPDOWN_VALUES_RU = [
    "Группа в соцсети",
    "Агрегатор отзывов",
    "Контентный сайт",
    "Купонный или промокодный агрегатор",
    "Кэшбэк-сервис",
    "Партнерская сеть",
    "Разработчик ПО или Мобильное приложение",
    "Сайты, предлагающие платные услуги",
    "Сервисы бронирований",
    "Товарная витрина",
    "Банки и банковские продукты",
    "Другое",
    "Программа лояльности",
]

DROPDOWN_VALUES_EN = [
    "Public page in social network",
    "Review aggregator",
    "Content site",
    "Coupon (promotion code) aggregator",
    "Cashback service",
    "Affiliate network",
    "Software developer or Mobile app",
    "Websites with paid services",
    "Booking services",
    "Showcase",
    "Banks and banking products",
    "Other",
    "Loyalty program",
]

PROMO_TEXT_RU = [
    "Чтобы заработать вознаграждение\xa0— добавьте площадку и\xa0подключите к\xa0ней сервисы Яндекса."
]

PROMO_TEXT_EN = [
    "To\xa0earn a\xa0reward, add a\xa0platform and connect Yandex services to\xa0it."
]

LINK_USER_AGREEMENTS_RU = [
    (
        "Подробнее о площадках",
        "https://yandex.ru/support/distr/ru/joining-offer#places",
    ),
    (
        "Пользовательское соглашение",
        "https://yandex.ru/legal/distribution_interface/?utm_source=yandex&utm_medium=di_reg",
    ),
]

LINK_USER_AGREEMENTS_EN = [
    (
        "Learn more about places",
        "https://yandex.ru/support/distr/en/joining-offer#place",
    ),
    (
        "User Agreement",
        "https://yandex.ru/legal/distribution_interface/?utm_source=yandex&utm_medium=di_reg",
    ),
]

RU_BASE_DATA = dict(
    promo_header="Ваша площадка для размещения рекламных инструментов",
    promo_text=PROMO_TEXT_RU,
    input_placeholder="Адрес вашего сайта, канала и т. п.",
    dropdown_placeholder="Выберите тип вашей площадки",
    dropdown_values=DROPDOWN_VALUES_RU,
    button_email_dropdown="Почта для уведомлений",
    button_add_place="Добавить площадку",
    text_error="Обязательное поле",
)

EN_BASE_DATA = dict(
    promo_header="Your platform for placing advertising tools",
    promo_text=PROMO_TEXT_EN,
    input_placeholder="The address of your website, channel, etc.",
    dropdown_placeholder="Select the type of your place",
    dropdown_values=DROPDOWN_VALUES_EN,
    button_email_dropdown="Email for notifications",
    button_add_place="Add place",
    text_error="The field is required",
)


class AddPlaceData(Enum):
    NEW_RU = (
        dict(
            agreement_text="Продолжая, вы принимаете наше Пользовательское соглашение",
            link_user_agreements_texts=LINK_USER_AGREEMENTS_RU,
        )
        | RU_BASE_DATA
    )
    NEW_EN = (
        dict(
            agreement_text="By continuing, you are accepting our User Agreement",
            link_user_agreements_texts=LINK_USER_AGREEMENTS_EN,
        )
        | EN_BASE_DATA
    )
    MARKET_RU = (
        dict(
            agreement_text="Продолжая, вы принимаете наше Пользовательское соглашение и Соглашение о порядке "
            "распространения продуктов Яндекса в тестовом режиме и подтверждаете создание для вас "
            "уникальных идентификаторов пакета дистрибуции «Яндекс Маркет»",
            link_user_agreements_texts=[
                *LINK_USER_AGREEMENTS_RU,
                (
                    "Соглашение о порядке распространения продуктов Яндекса в тестовом режиме",
                    "https://yandex.ru/legal/distribution_test_agreement/",
                ),
            ],
        )
        | RU_BASE_DATA
    )
    MARKET_EN = (
        dict(
            agreement_text="By continuing, you accept our the User Agreement and the Agreement on the Distribution of "
            "Yandex products in test mode and confirm the creation of unique identifiers of the"
            " «Yandex Market» distribution package for you",
            link_user_agreements_texts=LINK_USER_AGREEMENTS_EN,
        )
        | EN_BASE_DATA
    )
    GAMES_RU = (
        dict(
            agreement_text="Продолжая, вы принимаете наше Пользовательское соглашение",
            link_user_agreements_texts=LINK_USER_AGREEMENTS_RU,
        )
        | RU_BASE_DATA
    )
    GAMES_EN = (
        dict(
            agreement_text="By continuing, you are accepting our User Agreement",
            link_user_agreements_texts=LINK_USER_AGREEMENTS_EN,
        )
        | EN_BASE_DATA
    )

    def __init__(self, *dct):
        self.result = dct[0]
        self.agreement_text = self.result["agreement_text"]
        self.link_user_agreements_texts = self.result["link_user_agreements_texts"]
        self.promo_header = self.result["promo_header"]
        self.promo_text = self.result["promo_text"]
        self.input_placeholder = self.result["input_placeholder"]
        self.dropdown_placeholder = self.result["dropdown_placeholder"]
        self.dropdown_values = self.result["dropdown_values"]
        self.button_email_dropdown = self.result["button_email_dropdown"]
        self.button_add_place = self.result["button_add_place"]
        self.text_error = self.result["text_error"]


class AddPlaceTestData:
    def __init__(self, service: str, lang: str) -> None:
        self.service = service
        self.lang = lang
        self.add_place_data = AddPlaceData[f"{self.service}_{self.lang.upper()}"]
