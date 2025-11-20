from enum import (
    IntEnum,
    StrEnum,
)

CATEGORY = 3
CPA_POST_SALT = 9598847245


class PostStatus(IntEnum):
    CREATED = 1
    IN_PROGRESS = 2
    APPROVED = 3
    REJECTED = 4

    @classmethod
    def get_statuses(cls):
        return list(cls)


class ScenarioType(IntEnum):
    ST_GOOD = 1
    ST_SHOP = 3

    @classmethod
    def get_scenario_types(cls):
        return list(cls)


class LinkType(IntEnum):
    LT_DEFAULT = 0
    LT_PARTNER_LINK = 1


class ScenarioPath(StrEnum):
    ST_GOOD = "auction"
    ST_SHOP = "domain"


class PostCreationErrors:
    NO_MODEL_ID = "In Good scenario model_id must be not None"
    NO_LINK_TYPE_AND_DOMAIN = "In Shop scenario domain and link_type must be not None"


class PostUrlErrors:
    WRONG_URL = "Введите правильный URL."
    EMPTY_URL = "Обязательное поле."
    WRONG_TYPE_PLACE = "Ожидается ссылка на {place_name} ({domain})"
    EXISTING_USER_URL = (
        "Такой [пост]({salted_post_id}) уже есть. Добавьте ссылку на новый"
    )
    EXISTING_ANOTHER_USER_URL = "Такой пост уже есть. Добавьте ссылку на новый"
    EXPIRED_URL = (
        "Вы можете приложить ссылку на пост в течение 10 дней после создания рекламных "
        "ссылок в генераторе или в течение суток после начала статистики по посту"
    )


class PostErrors:
    NO_POST = "Страница не найдена."
