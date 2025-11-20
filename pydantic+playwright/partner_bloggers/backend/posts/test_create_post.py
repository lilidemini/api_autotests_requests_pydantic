import allure
import pytest

from common.registration.models import TypePlace
from partner_bloggers.backend.posts.constants import (
    PostStatus,
    ScenarioType,
)
from partner_bloggers.backend.posts.helpers import Posts
from partner_bloggers.backend.posts.test_data import (
    PostCreationValidation,
    Scenarios,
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
@pytest.mark.parametrize(("scenario_type", "link_type"), Scenarios.get_scenarios())
@allure.id(817896)
@allure.title(
    "Создание поста по сценарию {scenario_type.name} с площадкой {type_place}"
)
def test_post_creation(
    get_pb_user_with_approved_place, type_place, scenario_type, link_type
):
    api_client, login, place_id = get_pb_user_with_approved_place
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    place_info = posts.get_pb_approved_place_by_place_id(place_id=place_id)
    links_info = posts.get_links_by_scenario_type(
        page_id=place_info.page_id, link_type=link_type
    )
    post_id = (
        posts.create_new_post(place_info=place_info, links_info=links_info)
        .place_info[0]
        .links_info[0]
        .post_id
    )
    posts.verify_created_post(
        post_id=post_id, place_info=place_info, links_info=links_info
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
@pytest.mark.parametrize(("scenario_type", "link_type"), Scenarios.get_scenarios())
@allure.id(817897)
@allure.title(
    "Cоздание поста с несколькими ссылками по сценарию {scenario_type.name} с площадкой {type_place}"
)
def test_post_creation_with_multiple_links(
    get_pb_user_with_approved_place, type_place, scenario_type, link_type
):
    api_client, login, place_id = get_pb_user_with_approved_place
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    place_info = posts.get_pb_approved_place_by_place_id(place_id=place_id)
    links_info = posts.get_links_by_scenario_type(
        page_id=place_info.page_id, link_type=link_type, links_count=4
    )
    post_id = (
        posts.create_new_post(place_info=place_info, links_info=links_info)
        .place_info[0]
        .links_info[0]
        .post_id
    )
    posts.verify_created_post(
        post_id=post_id, place_info=place_info, links_info=links_info
    )


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", PostStatus.get_statuses())
@allure.id(820788)
@allure.title(
    "Дублирование поста в статусе {post_status.name} со сценарием {scenario_type.name}"
)
def test_post_duplication(get_user_with_post, scenario_type, type_place, post_status):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    post_info = posts.get_post_info(post_id=post_id)
    place_info = posts.get_pb_approved_place_by_place_id(place_id=post_info.place_id)
    links_info = posts.get_existing_links_from_post(links=post_info.links)
    post_id = (
        posts.create_new_post(place_info=place_info, links_info=links_info)
        .place_info[0]
        .links_info[0]
        .post_id
    )
    posts.verify_created_post(
        post_id=post_id, place_info=place_info, links_info=links_info
    )


@pytest.mark.parametrize("type_place", [TypePlace.TELEGRAM])
@pytest.mark.parametrize(
    "validation",
    PostCreationValidation.get_validation_data(),
)
@allure.id(829626)
@allure.title(
    "Проверка валидации пустого поля {validation.validation_field} при создании поста"
)
def test_post_creation_validation(
    get_pb_user_with_approved_place, type_place, validation
):
    api_client, login, place_id = get_pb_user_with_approved_place
    posts = Posts(
        api_client=api_client, fake_login=login, scenario_type=validation.scenario_type
    )
    place_info = posts.get_pb_approved_place_by_place_id(place_id=place_id)
    validation_attr = {validation.validation_field: None}
    links_info = posts.get_links_by_scenario_type(
        page_id=place_info.page_id, **validation_attr
    )
    response = posts.create_new_post(
        place_info=place_info, links_info=links_info, with_errors=True
    )
    assert response == validation.error_message, "Некорректное сообщение об ошибке"
