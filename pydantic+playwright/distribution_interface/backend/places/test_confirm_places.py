import json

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
from common.registration.models import TypePlace
from flaky import flaky

from distribution_interface.backend.places.test_data import CheckOwnershipData


@allure.id(694567)
@allure.title("Проверка данных для подтверждении площадки")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "additional_params",
    [
        dict(type_place=TypePlace.CONTENT_SITE),
        dict(type_place=TypePlace.SOCIAL_NETWORK),
        dict(type_place=TypePlace.TELEGRAM),
        dict(type_place=TypePlace.VK_GROUP),
        dict(type_place=TypePlace.YOUTUBE),
    ],
)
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


@allure.id(694568)
@allure.title("Проверка возможности подтвердить площадку типа сайт")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", CheckOwnershipData.SITE)
@flaky(max_runs=2)
def test_confirm_site_place(delete_place, get_registered_user, additional_params):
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


@allure.id(694570)
@allure.title("Проверка возможности подтвердить доступ к telegram каналу")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", CheckOwnershipData.TELEGRAM)
def test_confirm_telegram_place_bot(
    delete_place, get_registered_user, additional_params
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


@allure.id(694569)
@allure.title("Проверка возможности подтвердить доступ к rutube каналу")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", CheckOwnershipData.RUTUBE)
def test_confirm_rutube_channel(delete_place, get_registered_user, additional_params):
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


@allure.id(694571)
@allure.title(
    "Проверка возможности написать модератору, если код на странице не найден"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    "additional_params",
    [
        dict(type_place=TypePlace.CONTENT_SITE),
        dict(type_place=TypePlace.SOCIAL_NETWORK),
    ],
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


@allure.id(694572)
@allure.title(
    "Проверка возможности написать модератору, если код в описании telegram канала не найден"
)
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.TELEGRAM)])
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


@allure.id(694573)
@allure.title("Проверка сообщения, что бот в telegram канале не найден")
@pytest.mark.smoke
@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.TELEGRAM)])
def test_confirm_place_telegram_no_bot(get_registered_user, additional_params):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    ownership_check = places.check_telegram_ownership(
        conf_type=TelegramConfirmation.BOT, status_code=HTTPStatus.BAD_REQUEST
    )
    assert ownership_check.message == TelegramMessages.NO_BOT.format(
        bot=TelegramBots.DISTRIBUTION_BOT
    ), "Некорректное сообщение об отсутствии бота"


@allure.id(723246)
@allure.title(
    "Проверка сообщения, что бот в telegram канале не найден, если добавлен РСЯ бот"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    "additional_params", CheckOwnershipData.TELEGRAM_WITH_WRONG_BOT
)
def test_confirm_place_telegram_wrong_bot(
    delete_place, get_registered_user, additional_params
):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    conf_type = additional_params.get("conf_type")
    ownership_check = places.check_telegram_ownership(
        conf_type=conf_type, status_code=HTTPStatus.BAD_REQUEST
    )
    assert ownership_check.message == TelegramMessages.NO_BOT.format(
        bot=TelegramBots.DISTRIBUTION_BOT
    ), "Некорректное сообщение об отсутствии бота"


@allure.id(835918)
@allure.title("Проверка ошибки при попытке подтверждения площадки с сервисом услуг")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "additional_params", [dict(type_place=TypePlace.SERVICE_SERVICES)]
)
def test_check_error_service_cervices_confirm(get_registered_user, additional_params):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    response = places.confirm_place(status_code=HTTPStatus.BAD_REQUEST)
    assert (
        json.loads(response.text)["data"] == ConfirmationMessages.OWNERSHIP_ERROR
    ), "Некорректное сообщение об ошибке"
