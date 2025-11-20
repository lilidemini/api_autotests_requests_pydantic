from http import HTTPStatus

import allure
import pytest

from common.assessor.helpers import Assessor
from common.onboarding.common.helpers import Onboarding
from common.places.constants import (
    ConfirmationMessages,
    TelegramBots,
    TelegramConfirmation,
    TelegramMessages,
)
from common.places.helpers import Places
from common.places.models import PlaceStatusEnum
from common.programs.helpers import Programs
from common.registration.models import TypePlace
from common.services.test_data import Service
from partner_bloggers.backend.places.test_data import CheckOwnershipData


@pytest.mark.parametrize(
    "additional_params",
    [
        dict(type_place=TypePlace.TELEGRAM),
        dict(type_place=TypePlace.VK_GROUP),
        dict(type_place=TypePlace.YOUTUBE),
        dict(type_place=TypePlace.RUTUBE_CHANNEL),
    ],
)
@allure.id(784361)
@allure.title("Проверка данных для подтверждения площадки")
def test_places_board(get_registered_user, additional_params):
    api_client, user = get_registered_user
    place_info = Places(
        api_client=api_client, fake_login=user.login
    ).get_empty_places_info()[0]
    onboarding = Onboarding(api_client=api_client, fake_login=user.login)
    board = onboarding.get_board()
    onboarding.verify_place_info(select=board.data.selects[0], place_info=place_info)
    timeline = board.data.timelines.get(str(place_info.timeline_id))
    onboarding.verify_timeline(
        timeline=timeline, place_info=place_info, timeline_id=place_info.timeline_id
    )
    onboarding.verify_user_specific_param_for_added_place(
        user_specific_param=timeline.tile_states[0].user_specific_param,
        place_info=place_info,
    )


@pytest.mark.parametrize("additional_params", CheckOwnershipData.TELEGRAM)
@allure.id(784354)
@allure.title("Проверка возможности подтвердить доступ к telegram каналу")
def test_confirm_telegram_place_bot(
    remove_user_with_place, get_registered_user, additional_params
):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    conf_type = additional_params.get("conf_type")
    ownership_check = places.check_telegram_ownership(
        conf_type=conf_type, code=additional_params.get("code")
    )
    assert ownership_check.message == (
        TelegramMessages.BOT
        if conf_type == TelegramConfirmation.BOT
        else TelegramMessages.CODE
    ), "Некорректное сообщение о подтверждении прав"
    assert (
        not ownership_check.enabled_manual
    ), "Включена возможность написать модератору"


@pytest.mark.parametrize("additional_params", CheckOwnershipData.RUTUBE)
@allure.id(784353)
@allure.title("Проверка возможности подтвердить доступ к rutube каналу")
def test_confirm_rutube_channel(
    remove_user_with_place, get_registered_user, additional_params
):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    ownership_check = places.check_site_ownership(
        check_url=additional_params.get("check_url"), code=additional_params.get("code")
    )
    assert (
        ownership_check.message == ConfirmationMessages.SUCCESS
    ), "Некорректное сообщение о подтверждении прав"
    assert (
        not ownership_check.enabled_manual
    ), "Включена возможность написать модератору"


@pytest.mark.parametrize(
    "additional_params", [dict(type_place=TypePlace.RUTUBE_CHANNEL)]
)
@allure.id(784359)
@allure.title(
    "Проверка возможности написать модератору, если код на странице не найден"
)
def test_confirm_place_manual_pre_moderation(get_registered_user, additional_params):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    ownership_check = places.check_site_ownership(status_code=HTTPStatus.BAD_REQUEST)
    assert ownership_check.message in [
        ConfirmationMessages.FAILED,
        ConfirmationMessages.UNAVAILABLE,
    ], "Некорректное сообщение об отсутствии кода"
    assert ownership_check.enabled_manual, "Не включена возможность написать модератору"

    place_info = places.get_empty_places_info()[0]
    places.request_manual_check(place_info.timeline_id)
    ticket_id = Assessor(api_client=api_client).wait_ticket_ids(
        places_links=[place_info.link]
    )
    assert ticket_id, "Тикет на премодерацию не был создан"


@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.TELEGRAM)])
@allure.id(784360)
@allure.title(
    "Проверка возможности написать модератору, если код в описании telegram канала не найден"
)
def test_confirm_place_manual_pre_moderation_telegram(
    get_registered_user, additional_params
):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    ownership_check = places.check_telegram_ownership(
        conf_type=TelegramConfirmation.CODE, status_code=HTTPStatus.BAD_REQUEST
    )
    assert (
        ownership_check.message == TelegramMessages.NO_CODE
    ), "Некорректное сообщение об отсутствии кода"
    assert ownership_check.enabled_manual, "Не включена возможность написать модератору"

    place_info = places.get_empty_places_info()[0]
    places.request_manual_check(place_info.timeline_id)
    ticket_id = Assessor(api_client=api_client).wait_ticket_ids(
        places_links=[place_info.link]
    )
    assert ticket_id, "Тикет на премодерацию не был создан"


@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.TELEGRAM)])
@allure.id(784357)
@allure.title("Проверка сообщения, что бот в telegram канале не найден")
def test_confirm_place_telegram_no_bot(get_registered_user, additional_params):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    ownership_check = places.check_telegram_ownership(
        conf_type=TelegramConfirmation.BOT, status_code=HTTPStatus.BAD_REQUEST
    )
    assert ownership_check.message == TelegramMessages.NO_BOT.format(
        bot=TelegramBots.ADVERTISING_NETWORK_BOT
    ), "Некорректное сообщение об отсутствии бота"


@pytest.mark.parametrize(
    "additional_params", CheckOwnershipData.TELEGRAM_WITH_WRONG_BOT
)
@allure.id(796874)
@allure.title(
    "Проверка сообщения, что бот в telegram канале не найден, если добавлен бот Дистрибуции"
)
def test_confirm_place_telegram_wrong_bot(
    remove_user_with_place, get_registered_user, additional_params
):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    conf_type = additional_params.get("conf_type")
    ownership_check = places.check_telegram_ownership(
        conf_type=conf_type, status_code=HTTPStatus.BAD_REQUEST
    )
    assert ownership_check.message == TelegramMessages.NO_BOT.format(
        bot=TelegramBots.ADVERTISING_NETWORK_BOT
    ), "Некорректное сообщение об отсутствии бота"


@pytest.mark.parametrize(
    ("service", "program"), [(Service.CPA, Service.CPA.get_program_name())]
)
@pytest.mark.parametrize(
    "type_place",
    [
        TypePlace.TELEGRAM,
        TypePlace.YOUTUBE,
        TypePlace.RUTUBE_CHANNEL,
        TypePlace.VK_GROUP,
    ],
)
@allure.id(796875)
@allure.title(
    "Проверка отправки на модерацию площадки с типом {type_place}, подтвержденную в Дистрибуции"
)
def test_send_di_confirmed_place_on_moderation(
    get_pb_user_with_not_moderated_place, type_place, service, program
):
    api_client, login, place_id = get_pb_user_with_not_moderated_place
    places = Places(api_client=api_client, fake_login=login)
    places.check_place_status(
        place_id=place_id, expected_status=PlaceStatusEnum.CHECKED
    )
    Programs(api_client=api_client, fake_login=login).connect_to_programs(
        services=[service], place_id=place_id
    )
    places.check_place_status(
        place_id=place_id, expected_status=PlaceStatusEnum.IN_PROGRESS, program=program
    )
    Assessor(api_client=api_client).wait_ticket_on_place_moderation(
        user_login=login, service=service, place_id=place_id
    )
