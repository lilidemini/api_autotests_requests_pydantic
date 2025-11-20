from common.places.constants import TelegramConfirmation
from common.places.models import CheckOwnershipModel
from common.registration.models import TypePlace


class CheckOwnershipData:
    SITE = [
        CheckOwnershipModel(
            type_place=TypePlace.SOCIAL_NETWORK,
            link="www.pastes.io/test-di-at-page-2",
            check_url="www.pastes.io/test-di-at-page-2",
            code="1tj9mfjcgwz3a0ce",
        ).dict(),
        CheckOwnershipModel(
            type_place=TypePlace.SOCIAL_NETWORK,
            link="https://pastes.io/test-di-at-page-3",
            check_url="www.pastes.io/test-di-at-page-3",
            code="1tj9mfjcgwz3a0cl",
        ).dict(),
        CheckOwnershipModel(
            type_place=TypePlace.SOCIAL_NETWORK,
            link="https://pastes.io/test-di-at-page-1",
            check_url="pastes.io/test-di-at-page-1",
            code="1tj9mfjcgwz3a0cr",
        ).dict(),
        CheckOwnershipModel(
            type_place=TypePlace.SOCIAL_NETWORK,
            link="https://www.pastes.io/test-di-at-page-4",
            check_url="pastes.io/test-di-at-page-4",
            code="1tj9mfjcgwz3a0cu",
        ).dict(),
    ]
    TELEGRAM = [
        CheckOwnershipModel(
            type_place=TypePlace.TELEGRAM,
            conf_type=TelegramConfirmation.BOT,
            link="t.me/demo_distribution_group",
        ).dict(),
        CheckOwnershipModel(
            type_place=TypePlace.TELEGRAM,
            conf_type=TelegramConfirmation.CODE,
            link="t.me/autotest_distribution_group",
            code="spz6kfl5s24po6ll",
        ).dict(),
    ]
    RUTUBE = [
        CheckOwnershipModel(
            type_place=TypePlace.SOCIAL_NETWORK,
            link="rutube.ru/channel/47032279",
            check_url="rutube.ru/channel/47032279",
            code="5mwp7xvr3nnltor1",
        ).dict(),
        CheckOwnershipModel(
            type_place=TypePlace.SOCIAL_NETWORK,
            link="https://rutube.ru/channel/47032279",
            check_url="www.rutube.ru/channel/47032279/about",
            code="5mwp7xvr3nnltor1",
        ).dict(),
    ]
    TELEGRAM_WITH_WRONG_BOT = [
        CheckOwnershipModel(
            type_place=TypePlace.TELEGRAM,
            conf_type=TelegramConfirmation.BOT,
            link="t.me/autotest_distribution_channel",
        ).dict()
    ]
