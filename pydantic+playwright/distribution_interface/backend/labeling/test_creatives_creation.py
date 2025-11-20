import random

from http import HTTPStatus

import allure
import pytest

from common.assessor.test_data import FormTypeLabel
from common.services.test_data import Service

from distribution_interface.backend.labeling.constants import ErrorMessages
from distribution_interface.backend.labeling.helpers import Creatives
from distribution_interface.backend.labeling.test_data import CreativeTasks


@allure.id(690599)
@allure.title(
    "Проверка создания креатива для сервиса с триальным периодом (новый пользователь)"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("service", "creative_task"),
    [
        (Service.TAXI, CreativeTasks.PROMOCODE_TEXT_IP),
        (Service.BUSINESS, CreativeTasks.LINK_BANNER_PHYS),
        (Service.EDA, CreativeTasks.WIDGET_TEXT_GRAPH_OOO),
    ],
)
def test_creatives_creation_for_trial_period(
    get_user_with_trial, service, creative_task
):
    api_client, login = get_user_with_trial
    creatives = Creatives(
        api_client=api_client, fake_login=login, creative_task=creative_task
    )
    program, clids = creatives.get_places_for_creative(service=service)
    creatives.signup_fill(program=program)
    created_creative = creatives.create_creative(program, clids)
    creatives.validate_created_creative(program, created_creative)


@allure.id(690596)
@pytest.mark.xfail(reason="Баг [DI-8770]", strict=True)
@allure.title(
    "Проверка создания креатива для сервиса с триальным периодом (пользователь с заполненной анкетой)"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("service", "form_type", "creative_task"),
    [
        (
            Service.CORP_BROWSER,
            FormTypeLabel.OFFER_INDIVIDUAL,
            CreativeTasks.LINK_BANNER_PHYS,
        ),
        (
            Service.EDA,
            FormTypeLabel.CONTRACTOR_FORM_NONRESIDENT,
            CreativeTasks.WIDGET_TEXT_GRAPH_OOO,
        ),
    ],
)
def test_auth_creatives_creation_for_trial_period(
    get_user_with_trial_and_appform,
    service,
    form_type,
    creative_task,
):
    api_client, login = get_user_with_trial_and_appform
    creatives = Creatives(
        api_client=api_client, fake_login=login, creative_task=creative_task
    )
    program, clids = creatives.get_places_for_creative(service=service)
    created_creative = creatives.create_creative(program, clids)
    creatives.validate_created_creative(program, created_creative)


@allure.id(690594)
@allure.title("Проверка создания креатива для сервиса без триального периода")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("service", "creative_task"),
    [
        (Service.GAMES, CreativeTasks.PROMOCODE_TEXT_IP),
        (Service.PREMIUM_360, CreativeTasks.LINK_BANNER_PHYS),
    ],
)
def test_creatives_creation_for_user_with_contract(
    get_user_with_active_contract, service, creative_task
):
    api_client, login = get_user_with_active_contract
    creatives = Creatives(
        api_client=api_client, fake_login=login, creative_task=creative_task
    )
    program, clids = creatives.get_places_for_creative(service=service)
    created_creative = creatives.create_creative(program, clids)
    creatives.validate_created_creative(program, created_creative)


@allure.id(690600)
@allure.title("Проверка редактирования креатива")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "creative_task",
    [CreativeTasks.TASK_FOR_UPDATE],
)
def test_creatives_update(get_user_with_creatives, creative_task, get_dev_client):
    _, login = get_user_with_creatives
    creatives = Creatives(
        api_client=get_dev_client, fake_login=login, creative_task=creative_task
    )
    user_creatives = creatives.get_user_creatives()
    updated_creative = creatives.update_creative(
        creative_id=random.choice(user_creatives).id
    )
    with allure.step("Проверка отредактированных полей креатива"):
        assert all(
            updated_creative[field] == value
            for field, value in creative_task.result.items()
        ), f"Значения полей креатива не равны ожидаемым {updated_creative} != {creative_task.result}"


@allure.id(690598)
@allure.title(
    "Проверка ошибки при создании креатива с неподдерживаемой формой сотрудничества"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("service", "creative_task"),
    [(Service.TAXI, CreativeTasks.LINK_BANNER_PHYS)],
)
def test_validation_error_wrong_type(get_user_with_trial, service, creative_task):
    api_client, login = get_user_with_trial
    creatives = Creatives(
        api_client=api_client, fake_login=login, creative_task=creative_task
    )
    program, _ = creatives.get_places_for_creative(service=service)
    response = creatives.signup_fill(
        program=program, status_code=HTTPStatus.BAD_REQUEST
    )
    assert (
        response.data[0].description == ErrorMessages.WRONG_TYPE
    ), "Сообщение об ошибке"


@allure.id(690597)
@allure.title(
    "Проверка ошибки при создании креатива без заполнения персональных данных"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("service", "creative_task"),
    [(Service.TAXI, CreativeTasks.PROMOCODE_TEXT_IP)],
)
def test_validation_error_personal_data_empty(
    get_user_with_trial, service, creative_task
):
    api_client, login = get_user_with_trial
    creatives = Creatives(
        api_client=api_client, fake_login=login, creative_task=creative_task
    )
    program, clids = creatives.get_places_for_creative(service=service)
    response = creatives.create_creative(
        program, clids, status_code=HTTPStatus.BAD_REQUEST
    )
    assert all(
        creative_data.get("description") == ErrorMessages.PERSONAL_DATA_NOT_FILLED
        for creative_data in response
    ), "Сообщения об ошибке"


@allure.id(690595)
@allure.title("Проверка ошибки при повторном заполнении персональных данных")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("service", "creative_task"),
    [(Service.GAMES, CreativeTasks.PROMOCODE_TEXT_IP)],
)
def test_validation_error_personal_data_re_enter(
    get_user_with_active_contract, service, creative_task
):
    api_client, login = get_user_with_active_contract
    creatives = Creatives(
        api_client=api_client, fake_login=login, creative_task=creative_task
    )
    program, _ = creatives.get_places_for_creative(service=service)
    response = creatives.signup_fill(
        program=program, status_code=HTTPStatus.BAD_REQUEST
    )
    assert (
        response.data[0].description == ErrorMessages.PERSONAL_DATA_FILLED_BEFORE
    ), "Сообщение об ошибке"


@allure.id(690601)
@pytest.mark.xfail(reason="Баг [DI-8821]", strict=True)
@allure.title("Проверка ошибки при попытке создания креатива с расторгнутым договором")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("service", "creative_task"),
    [(Service.TAXI, CreativeTasks.PROMOCODE_TEXT_IP)],
)
def test_validation_error_with_terminated_contract(
    service, get_user_with_terminated_contract, get_dev_client, creative_task
):
    login = get_user_with_terminated_contract
    creatives = Creatives(
        api_client=get_dev_client, fake_login=login, creative_task=creative_task
    )
    program, clids = creatives.get_places_for_creative(service=service)
    response = creatives.create_creative(
        program, clids, status_code=HTTPStatus.FORBIDDEN
    )
    assert all(
        creative_data.description == ErrorMessages.CONTRACT_TERMINATED
        for creative_data in response
    ), "Сообщения об ошибке"
