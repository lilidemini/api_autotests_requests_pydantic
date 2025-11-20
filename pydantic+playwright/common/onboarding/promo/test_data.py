from enum import (
    Enum,
    unique,
)
from typing import Any

from common.onboarding.promo.models import (
    AdditionalParamsData,
    ButtonsData,
    PromoData,
    PromoInfoResponse,
    TextParams,
)
from common.services.test_data import Service


@unique
class LegalText(Enum):
    TRIAL_TEXT_RU = (
        'Нажимая "{button}", Вы соглашаетесь с {trial_agreement_instrumental} и подтверждаете '
        "создание для вас уникальных идентификаторов пакета дистрибуции {services}"
    )
    TRIAL_TEXT_EN = (
        'By clicking "{button}", you accept the {trial_agreement_instrumental} and is confirmed to '
        "provide you with the unique identifiers of the distribution package {services}"
    )


@unique
class TrialAgreementStructure(Enum):
    AGREEMENT_RU = (
        "link",
        "https://yandex.ru/legal/distribution_test_agreement/",
        "Соглашением о порядке распространения продуктов Яндекса в тестовом режиме",
    )
    AGREEMENT_EN = (
        "link",
        "https://yandex.com/legal/distribution_test_agreement/",
        "Yandex Services Distribution Agreement in the trial mode",
    )

    def __init__(self, tr_type: str, href: str, text: str) -> None:
        self.tr_type = tr_type
        self.href = href
        self.text = text


@unique
class FullPromoInfo(Enum):
    MARKET_FOR_STORES_RU = dict(
        id=147,
        title="Приглашайте продавцов на Маркет",
        text="Получите до 15 000 ₽ за каждого продавца, который зарегистрируется на Маркете "
        "по вашей ссылке или промокоду и доставит свои первые заказы.",
        label="Выбрать программу",
        service_id=Service.MARKET_FOR_STORES.value,
        legal_text=None,
        trial_agreement_instrumental=None,
        service_name=Service.MARKET_FOR_STORES.name.lower(),
        service_title="Яндекс Маркет для продавцов",
    )
    MARKET_FOR_STORES_EN = dict(
        id=147,
        title="Invite merchants on the Market",
        text="Get up to 15 000 ₽ for each merchant who registers on the Market using your link "
        "or promo code and delivers their first orders.",
        label="Select program",
        service_id=Service.MARKET_FOR_STORES.value,
        legal_text=None,
        trial_agreement_instrumental=None,
        service_name=Service.MARKET_FOR_STORES.name.lower(),
        service_title="Yandex Market for retailers",
    )

    MARKET_RU = dict(
        id=148,
        title="Зарабатывайте, используя инструменты Яндекс Маркета",
        text="Размещайте инструменты монетизации и получайте вознаграждение за подтвержденные заказы на самом Маркете.",
        label="Выбрать программу",
        service_id=Service.MARKET.value,
        legal_text=None,
        trial_agreement_instrumental=None,
        service_name=Service.MARKET.name.lower(),
        service_title="Яндекс Маркет",
    )
    MARKET_EN = dict(
        id=148,
        title="Earn money using Yandex Market tools",
        text="Place monetization tools and get rewarded for confirmed orders on the Market itself.",
        label="Select program",
        service_id=Service.MARKET.value,
        legal_text=None,
        trial_agreement_instrumental=None,
        service_name=Service.MARKET.name.lower(),
        service_title="Yandex Market",
    )

    TRAVEL_RU = dict(
        id=149,
        title="Присоединяйтесь к партнерской программе Яндекс.Путешествий",
        text="Получайте до 12% с каждого отжитого бронирования, которое было сделано "
        "по вашей ссылке или с помощью вашего промокода.",
        label="Выбрать программу",
        service_id=Service.TRAVEL.value,
        legal_text=None,
        trial_agreement_instrumental=None,
        service_name=Service.TRAVEL.name.lower(),
        service_title="Яндекс.Путешествия",
    )
    TRAVEL_EN = dict(
        id=149,
        title="Join the Yandex Travel affiliate program",
        text="Get up to 12% from each cancelled booking that was made using your "
        "link or using your promo code.",
        label="Select program",
        service_id=Service.TRAVEL.value,
        legal_text=None,
        trial_agreement_instrumental=None,
        service_name=Service.TRAVEL.name.lower(),
        service_title="Yandex Travel",
    )

    TAXI_RU = dict(
        id=150,
        title="Получайте доход с партнерской программой Яндекс Go",
        text="Привлекайте установки приложения Яндекс Go и получайте дополнительно до 230 рублей "
        "за первые заказы пользователей.",
        label="Выбрать программу",
        service_id=Service.TAXI.value,
        legal_text=None,
        trial_agreement_instrumental=None,
        service_name=Service.TAXI.name.lower(),
        service_title="Яндекс Go",
    )
    TAXI_EN = dict(
        id=150,
        title="Earn income with the Yandex Go partner program",
        text="Attract the installation of the Yandex Go application and receive an additional 230 "
        "rubles for the first orders of users.",
        label="Select program",
        service_id=Service.TAXI.value,
        legal_text=None,
        trial_agreement_instrumental=None,
        service_name=Service.TAXI.name.lower(),
        service_title="Yandex Go",
    )
    CORP_BROWSER_RU = dict(
        id=151,
        title="Получайте доход с партнерской программой Яндекс Браузера для организаций",
        text="Зарабатывайте 500 рублей с каждой квалифицированной установки Яндекс Браузера для организаций "
        "на компьютеры юрлиц и ИП.",
        label="Выбрать программу",
        service_id=Service.CORP_BROWSER.value,
        legal_text=None,
        trial_agreement_instrumental=None,
        service_name=Service.CORP_BROWSER.name.lower(),
        service_title="Яндекс Браузер для организаций",
    )
    CORP_BROWSER_EN = dict(
        id=151,
        title="Earn income with the Yandex Browser partner program for organizations",
        text="Earn 500 rubles from each qualified installation of Yandex Browser for organizations on "
        "computers of legal entities and sole proprietors.",
        label="Select program",
        service_id=Service.CORP_BROWSER.value,
        legal_text=None,
        trial_agreement_instrumental=None,
        service_name=Service.CORP_BROWSER.name.lower(),
        service_title="Yandex Browser for organizations",
    )


def get_promo_info(
    temp_id: int, service: Service, lang: str | None = "ru"
) -> PromoData:
    return generate_promo_info(
        **FullPromoInfo[f"{service.name}_{lang.upper()}"].value | {"temp_id": temp_id}
    )


def get_empty_structure() -> PromoInfoResponse:
    return PromoInfoResponse(
        data=[],
        result="ok",
    )


def generate_promo_info(**kwargs: dict[str, Any]) -> PromoData:
    return PromoData(
        id=kwargs["temp_id"],
        title=kwargs["title"],
        text=kwargs["text"],
        additional_text=None,
        legal_text=kwargs["legal_text"],
        is_read=False,
        is_promo=True,
        view="default",
        place="under_header",
        content_type="select_service_promo_block",
        image=None,
        text_params=TextParams(
            service=kwargs["service_title"],
            services=kwargs["service_title"],
            trial_agreement_instrumental=kwargs["trial_agreement_instrumental"],
        ),
        buttons=[
            ButtonsData(
                index=0,
                label=kwargs.get("label", "Начать тестовый период"),
                link="",
                full_close=True,
                once_close=False,
                new_window=False,
            )
        ],
        options=AdditionalParamsData(
            locations=["onboarding"],
            service_id=kwargs["service_id"],
            service_name=kwargs["service_name"],
        ),
    )
