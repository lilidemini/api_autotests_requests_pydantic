from common.places.constants import TelegramConfirmation
from common.places.models import CheckOwnershipModel
from common.registration.models import TypePlace


class CheckOwnershipData:
    TELEGRAM = [
        CheckOwnershipModel(
            type_place=TypePlace.TELEGRAM,
            conf_type=TelegramConfirmation.BOT,
            link="t.me/pb_channel_bot",
        ).dict(),
        CheckOwnershipModel(
            type_place=TypePlace.TELEGRAM,
            conf_type=TelegramConfirmation.CODE,
            link="t.me/pb_channel_code",
            code="kxnq6dsn2bv67es0",
        ).dict(),
    ]
    RUTUBE = [
        CheckOwnershipModel(
            type_place=TypePlace.RUTUBE_CHANNEL,
            link="rutube.ru/channel/57142730",
            check_url="rutube.ru/channel/57142730",
            code="e6c6b04rn9ljxhzy",
        ).dict(),
        CheckOwnershipModel(
            type_place=TypePlace.RUTUBE_CHANNEL,
            link="https://rutube.ru/channel/59076277",
            check_url="www.rutube.ru/channel/59076277/about",
            code="an78mm1ae2w7qg83",
        ).dict(),
    ]
    TELEGRAM_WITH_WRONG_BOT = [
        CheckOwnershipModel(
            type_place=TypePlace.TELEGRAM,
            conf_type=TelegramConfirmation.BOT,
            link="t.me/pb_channel_wrong_bot",
        ).dict(),
    ]
