import random

from enum import Enum

from common.common.utills import (
    generate_random_digits,
    generate_random_string,
)
from common.registration.models import TypePlace
from common.registration.utils import get_random_place_link
from partner_bloggers.backend.posts.constants import (
    LinkType,
    PostCreationErrors,
    PostUrlErrors,
    ScenarioType,
)
from partner_bloggers.backend.posts.models import (
    PostCreationValidationModel,
    PostModerationValidationModel,
    PostUrlsModel,
    RejectReasons,
    ScenarioModel,
)


class Scenarios(Enum):
    GOODS = ScenarioModel(
        scenario_type=ScenarioType.ST_GOOD, link_type=LinkType.LT_DEFAULT
    )
    SHOPS = ScenarioModel(
        scenario_type=ScenarioType.ST_SHOP, link_type=LinkType.LT_DEFAULT
    )
    SHOPS_WITH_URLS = ScenarioModel(
        scenario_type=ScenarioType.ST_SHOP,
        link_type=LinkType.LT_PARTNER_LINK,
    )

    @classmethod
    def get_scenarios(cls):
        return [(data.value.scenario_type, data.value.link_type) for data in cls]


class PostCreationValidation(Enum):
    CHECK_MODEL_ID = PostCreationValidationModel(
        validation_field="model_id",
        error_message=PostCreationErrors.NO_MODEL_ID,
        scenario_type=ScenarioType.ST_GOOD,
    )
    CHECK_DOMAIN = PostCreationValidationModel(
        validation_field="domain",
        error_message=PostCreationErrors.NO_LINK_TYPE_AND_DOMAIN,
        scenario_type=ScenarioType.ST_SHOP,
    )
    CHECK_LINK_TYPE = PostCreationValidationModel(
        validation_field="link_type",
        error_message=PostCreationErrors.NO_LINK_TYPE_AND_DOMAIN,
        scenario_type=ScenarioType.ST_SHOP,
    )

    @classmethod
    def get_validation_data(cls):
        return [data.value for data in cls]


class PostUrls(Enum):
    TELEGRAM = PostUrlsModel(
        type_place=TypePlace.TELEGRAM,
        place_name="Telegram",
        domain="t.me",
        path="{random_string}/{random_digits}",
    )
    VK = PostUrlsModel(
        type_place=TypePlace.VK_GROUP,
        place_name="ВКонтакте",
        domain="vk.com",
        path="wall-{random_digits}_{random_digits}",
    )
    YOUTUBE = PostUrlsModel(
        type_place=TypePlace.YOUTUBE,
        place_name="YouTube",
        domain="www.youtube.com",
        path="post/{random_string}",
    )
    RUTUBE = PostUrlsModel(
        type_place=TypePlace.RUTUBE_CHANNEL,
        place_name="Rutube",
        domain="rutube.ru",
        path="video/{random_string}",
    )

    @classmethod
    def get_url_data(cls, type_place: TypePlace) -> PostUrlsModel:
        return next(url.value for url in cls if url.value.type_place == type_place)

    @classmethod
    def get_type_places(cls) -> list[TypePlace]:
        return [place.value.type_place for place in cls]

    @classmethod
    def get_post_url(cls, type_place: TypePlace) -> str:
        if type_place in cls.get_type_places():
            random_values = {
                "random_string": generate_random_string(),
                "random_digits": generate_random_digits(),
            }
            url_data = cls.get_url_data(type_place)
            return f"https://{url_data.domain.removeprefix('www.')}/{url_data.path.format(**random_values)}"
        return get_random_place_link(type_place)

    @classmethod
    def get_type_place_and_domain(cls) -> list[tuple[TypePlace, str]]:
        return [
            (url.value.type_place, url.value.domain.removeprefix("www.")) for url in cls
        ]


class PostModerationValidation:
    WRONG_URL = PostModerationValidationModel(
        post_url=generate_random_string(),
        error=PostUrlErrors.WRONG_URL,
    )
    EMPTY_URL = PostModerationValidationModel(
        post_url=" ",
        error=PostUrlErrors.EMPTY_URL,
    )
    VALID_URL = PostModerationValidationModel(
        post_url="https://t.me/pb_channel_bot/6",
        type_place=TypePlace.TELEGRAM,
        link="t.me/pb_channel_bot",
        short_link="https://ya.cc/75NrCj",
    )


class PostRejectReasons(Enum):
    FRAUD = RejectReasons(
        id=1,
        caption="Призывы к искусственному увеличению целевых действий",
        description="В посте найдены призывы к искусственному увеличению целевых действий",
    )
    VIOLATION_OF_LAW = RejectReasons(
        id=2,
        caption="Нарушение законодательства",
        description="В посте обнаружены запрещённые товары или услуги. "
        "Отредактируйте пост и отправьте на модерацию повторно",
    )
    NO_POST_LINK = RejectReasons(
        id=3,
        caption="Нет ссылок на товар или магазин",
        description="Добавьте ссылки, которые сгенерированы и привязаны к посту "
        "в личном кабинете. Затем отправьте пост на повторную модерацию",
    )
    NO_ADVERTISING_PHRASE = RejectReasons(
        id=4,
        caption="Нет обязательной фразы о рекламе",
        description="Чтобы публикация соответствовала требованиям закона «О рекламе», "
        "добавьте фразу: «Реклама. Информация о рекламодателе по ссылке» и "
        "отправьте пост на повторную модерацию. Фраза не должна быть скрыта "
        "в комментарии, цитате или сопровождаться ссылкой. Разместите фразу "
        "в публикации именно в такой формулировке без изменений",
    )
    TEXT_TYPOS = RejectReasons(
        id=5,
        caption="В тексте есть грамматические и лексические ошибки",
        description="Исправьте их и отправьте пост на повторную модерацию",
    )
    PROHIBITED_PHRASES = RejectReasons(
        id=6,
        caption="Запрещённые формулировки в тексте",
        description="В посте есть слова или формулировки, которые запрещены правилами "
        "Яндекса. Измените текст и отправьте пост на повторную модерацию",
    )
    NO_POST = RejectReasons(
        id=7,
        caption="Не удалось найти пост по ссылке",
        description="Пост отсутствует или ссылка указана неверно. "
        "Поменяйте ссылку и убедитесь, что она ведёт на нужную страницу",
    )
    INVALID_LINK = RejectReasons(
        id=8,
        caption="Ссылка недействительна",
        description="Указанная ссылка недействительна или не ведёт к посту. "
        "Исправьте её и отправьте пост на повторную модерацию",
    )
    LINK_TO_ANOTHER_CHANNEL = RejectReasons(
        id=9,
        caption="Ссылка ведёт на пост в другом канале",
        description="Добавьте ссылку на пост в нужном канале и "
        "отправьте его на повторную модерацию",
    )
    END_TRIAL_PERIOD = RejectReasons(
        id=10,
        caption="Закончился тестовый период",
        description="Закончился тестовый период",
    )
    EXPIRED_TIME_TO_ATTACH_LINK = RejectReasons(
        id=999,
        caption="Время на добавление ссылки истекло",
        description="Создайте новый пост",
    )

    @classmethod
    def get_total_reject_reasons(cls):
        return [
            cls.EXPIRED_TIME_TO_ATTACH_LINK,
            cls.FRAUD,
            cls.END_TRIAL_PERIOD,
        ]

    @classmethod
    def get_reject_reasons(cls, *, with_total: bool | None = True):
        return (
            list(cls)
            if with_total
            else list(
                filter(lambda reason: reason not in cls.get_total_reject_reasons(), cls)
            )
        )

    @classmethod
    def get_multiple_reject_reasons(cls, count: int):
        return random.sample(cls.get_reject_reasons(), k=count)

    @classmethod
    def get_reject_reasons_captions(cls):
        return [reason.value.caption for reason in cls]
