import pytest

from common.registration.models import TypePlace
from common.services.test_data import Service
from common.users.db_actions import PartnerBloggersUser
from partner_bloggers.backend.posts.constants import (
    PostStatus,
    ScenarioType,
)
from partner_bloggers.backend.posts.helpers import Posts
from partner_bloggers.backend.posts.test_data import PostRejectReasons


@pytest.fixture
def get_pb_user_with_approved_place(get_admin_client, type_place: TypePlace):
    user_with_approved_place = PartnerBloggersUser.get_pb_user_with_approved_place(
        type_place=type_place, service=Service.CPA
    )
    if not user_with_approved_place:
        pytest.skip("Не найден подходящий пользователь")
    return get_admin_client, *user_with_approved_place


@pytest.fixture
def get_user_with_rejected_post(
    get_dev_client,
    reject_reason: PostRejectReasons,
    scenario_type: ScenarioType,
    type_place: TypePlace,
):
    user_with_rejected_post = PartnerBloggersUser.get_user_with_rejected_post(
        reject_reason=reject_reason,
        scenario_type=scenario_type,
        type_place=type_place,
        service=Service.CPA,
    )
    if not user_with_rejected_post:
        pytest.skip("Не найден подходящий пользователь")
    return get_dev_client, *user_with_rejected_post


@pytest.fixture
def get_user_to_check_auto_approve_of_post(
    get_user_with_approved_place, scenario_type: ScenarioType
):
    api_client, user = get_user_with_approved_place
    posts = Posts(
        api_client=api_client, fake_login=user.login, scenario_type=scenario_type
    )
    place_info = posts.wait_for_pb_approved_places()[0]
    links_info = posts.get_links_by_scenario_type(page_id=place_info.page_id)
    post_id = (
        posts.create_new_post(place_info=place_info, links_info=links_info)
        .place_info[0]
        .links_info[0]
        .post_id
    )
    yield api_client, user, post_id
    posts.moderate_post(post_id=post_id, status=PostStatus.REJECTED)
    posts.delete_post_link(post_id=post_id)
    posts.delete_post(post_id=post_id)
