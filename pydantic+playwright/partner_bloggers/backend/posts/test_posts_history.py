import allure
import pytest

from common.common.utills import (
    generate_random_string_with_symbols,
    get_random_substring,
)
from common.registration.models import TypePlace
from partner_bloggers.backend.posts.constants import (
    PostStatus,
    ScenarioType,
)
from partner_bloggers.backend.posts.helpers import Posts
from partner_bloggers.backend.posts.test_data import PostUrls


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", [ScenarioType.ST_GOOD])
@pytest.mark.parametrize("post_status", PostStatus.get_statuses())
@allure.id(834312)
@allure.title("Фильтрация постов по статусу {post_status.name}")
def test_posts_filter_by_post_status(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, _ = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts_info = posts.get_posts_info(status=post_status)
    posts.check_posts_status(posts_info=posts_info, post_status=post_status)


@pytest.mark.parametrize(
    "type_place",
    [
        TypePlace.TELEGRAM,
        TypePlace.YOUTUBE,
        TypePlace.RUTUBE_CHANNEL,
        TypePlace.VK_GROUP,
    ],
)
@pytest.mark.parametrize("scenario_type", [ScenarioType.ST_GOOD])
@allure.id(837908)
@allure.title("Фильтрация постов по площадке {type_place}")
def test_posts_filter_by_place_id(
    get_pb_user_with_approved_place, type_place, scenario_type
):
    api_client, login, place_id = get_pb_user_with_approved_place
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts_info = posts.get_posts_info(place_id=place_id)
    posts.check_posts_place_id(posts_info=posts_info, place_id=place_id)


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
@pytest.mark.parametrize("post_status", [PostStatus.APPROVED])
@allure.id(837907)
@allure.title(
    "Поиск поста по ссылке на пост на площадке {type_place} со сценарием {scenario_type.name}"
)
def test_posts_search_by_post_link(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    post_link = posts.get_post_info(post_id=post_id).post_link
    posts_info = posts.get_posts_info(search_query=post_link)
    posts.check_posts_link(posts_info=posts_info, post_link=post_link, post_id=post_id)


@pytest.mark.parametrize(
    ("type_place", "post_link"), PostUrls.get_type_place_and_domain()
)
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.APPROVED])
@allure.id(837906)
@allure.title(
    "Поиск постов по неполной ссылке на пост на площадке {type_place} со сценарием {scenario_type.name}"
)
def test_posts_search_by_part_of_post_link(
    get_user_with_post, type_place, scenario_type, post_status, post_link
):
    api_client, login, _ = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts_info = posts.get_posts_info(search_query=post_link)
    posts.check_posts_link(posts_info=posts_info, post_link=post_link)


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.APPROVED])
@allure.id(837912)
@allure.title("Поиск постов по prompt со сценарием {scenario_type.name}")
def test_posts_search_by_prompt(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    prompt = posts.get_post_info(post_id=post_id).links[0].prompt
    posts_info = posts.get_posts_info(search_query=prompt)
    posts.check_posts_prompt(posts_info=posts_info, prompt=prompt)


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.APPROVED])
@allure.id(837911)
@allure.title("Поиск постов по части prompt со сценарием {scenario_type.name}")
def test_posts_search_by_part_of_prompt(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    prompt = get_random_substring(posts.get_post_info(post_id=post_id).links[0].prompt)
    posts_info = posts.get_posts_info(search_query=prompt)
    posts.check_posts_prompt(posts_info=posts_info, prompt=prompt)


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.APPROVED])
@pytest.mark.parametrize(
    "case_transform", [str.lower, str.upper, str.title, str.capitalize]
)
@allure.id(837910)
@allure.title(
    "Регистронезависимость при поиске постов по prompt с {case_transform.__name__}"
)
def test_posts_case_insensitive_search_by_prompt(
    get_user_with_post, type_place, scenario_type, post_status, case_transform
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    prompt = posts.get_post_info(post_id=post_id).links[0].prompt
    posts_info = posts.get_posts_info(search_query=case_transform(prompt))
    posts.check_posts_prompt(posts_info=posts_info, prompt=prompt)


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
@pytest.mark.parametrize("post_status", PostStatus.get_statuses())
@allure.id(837905)
@allure.title(
    "Мультипоиск постов по prompt, площадке {type_place} и статусу {post_status.name}"
)
def test_posts_multi_search_with_filters(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    post_info = posts.get_post_info(post_id=post_id)
    posts_info = posts.get_posts_info(
        search_query=post_info.links[0].prompt,
        place_id=post_info.place_id,
        status=post_status,
    )
    posts.check_posts_prompt(posts_info=posts_info, prompt=post_info.links[0].prompt)
    posts.check_posts_place_id(posts_info=posts_info, place_id=post_info.place_id)
    posts.check_posts_status(posts_info=posts_info, post_status=post_status)


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", [ScenarioType.ST_SHOP])
@pytest.mark.parametrize("post_status", [PostStatus.APPROVED])
@allure.id(837909)
@allure.title("Пустой результат поиска постов")
def test_posts_empty_search(get_user_with_post, type_place, scenario_type, post_status):
    api_client, login, _ = get_user_with_post
    posts_info = Posts(
        api_client=api_client, fake_login=login, scenario_type=scenario_type
    ).get_posts_info(search_query=generate_random_string_with_symbols())
    assert len(posts_info) == 0, "Найдены посты"
