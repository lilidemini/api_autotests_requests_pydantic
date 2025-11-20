import allure
import pytest

from common.registration.models import TypePlace
from partner_bloggers.backend.posts.constants import (
    PostStatus,
    ScenarioType,
)
from partner_bloggers.backend.posts.helpers import Posts


@pytest.mark.parametrize(
    "type_place",
    [
        TypePlace.TELEGRAM,
        TypePlace.YOUTUBE,
        TypePlace.RUTUBE_CHANNEL,
        TypePlace.VK_GROUP,
    ],
)
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.CREATED])
@allure.id(834305)
@allure.title("Удаление поста в статусе {post_status.name}")
def test_delete_created_post(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts.delete_post(post_id=post_id)
    posts.verify_post_existence(post_id=post_id, is_deleted=True)


@pytest.mark.parametrize("type_place", [TypePlace.YOUTUBE])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.REJECTED])
@allure.id(834321)
@allure.title("Удаление не тотально отклоненного поста после удаления ссылки на пост")
def test_delete_rejected_post(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts.delete_post_link(post_id=post_id)
    posts.delete_post(post_id=post_id)
    posts.verify_post_existence(post_id=post_id, is_deleted=True)


@pytest.mark.parametrize("type_place", [TypePlace.TELEGRAM])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.IN_PROGRESS, PostStatus.APPROVED])
@allure.id(834313)
@allure.title("Ошибка при удалении поста в статусе {post_status.name}")
def test_impossibility_to_delete_post(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts.delete_post(post_id=post_id, with_errors=True)
    posts.verify_post_existence(post_id=post_id)


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.REJECTED])
@allure.id(834316)
@allure.title("Ошибка при удалении отклоненного поста со ссылкой на пост")
def test_impossibility_to_delete_rejected_post(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts.delete_post(post_id=post_id, with_errors=True)
    posts.verify_post_existence(post_id=post_id)
