from enum import Enum


class PlaceStatus(Enum):
    MODERATION = 2
    APPROVED = 3
    REJECTED = 4
    UNLINKED = 5

    @classmethod
    def all_statuses(cls) -> list:
        return list(cls)


class TelegramConfirmation(Enum):
    BOT = "bot"
    CODE = "code"


class ConfirmationMessages:
    SUCCESS = "Права доступа подтверждены"
    FAILED = "Специальный код не найден на странице"
    UNAVAILABLE = "Страница недоступна"
    OWNERSHIP_ERROR = "Ownership check is not required"


class TelegramMessages:
    BOT = "Права доступа подтверждены. Вы можете удалить бота из списка администраторов канала"
    CODE = "Права доступа подтверждены. Вы можете убрать код подтверждения из описания канала"
    NO_BOT = "Бот «{bot}» не найден в списке администраторов канала\nДобавьте бота и повторите попытку"
    NO_CODE = "Специальный код не найден в описании канала\nПроверьте правильность размещения кода и повторите попытку"


class TelegramBots:
    DISTRIBUTION_BOT = "Yandex Distribution Bot"
    ADVERTISING_NETWORK_BOT = "Yandex Advertising Network Bot"
