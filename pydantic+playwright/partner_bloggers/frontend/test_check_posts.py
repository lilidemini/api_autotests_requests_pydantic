import allure
import pytest

from common.registration.models import TypePlace
from flaky import flaky
from partner_bloggers.backend.posts.constants import (
    PostStatus,
    ScenarioType,
)
from partner_bloggers.backend.posts.test_data import Scenarios
from partner_bloggers.frontend.pages.posts_page import PostsPage


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize(
    "post_status", [PostStatus.CREATED, PostStatus.APPROVED, PostStatus.IN_PROGRESS]
)
@allure.id(857383)
@allure.title(
    "[Посты] Проверка отображения страницы истории постов в статусе {post_status.name}"
)
def test_posts_history_page_ui(
    get_authorize_user_without_rejected_posts, page, type_place, post_status
):
    PostsPage(page=page, post_status=post_status) \
        .open_page() \
        .check_posts_history_elements()


@flaky(max_runs=2)
@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", [ScenarioType.ST_SHOP])
@pytest.mark.parametrize("post_status", [PostStatus.REJECTED])
@allure.id(857730)
@allure.title(
    "[Посты] Проверка отображения страницы истории постов в статусе {post_status.name}"
)
def test_rejected_posts_history_page_ui(
    get_authorize_user_with_posts, page, type_place, scenario_type, post_status
):
    PostsPage(page=page, post_status=post_status) \
        .open_page() \
        .check_posts_history_elements()


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize(
    "post_status", [PostStatus.CREATED, PostStatus.APPROVED, PostStatus.IN_PROGRESS]
)
@allure.id(857384)
@allure.title(
    "[Посты] Проверка отображения детальной страницы поста в статусе {post_status.name}"
)
def test_post_details_page_ui(
    get_authorize_user_without_rejected_posts,
    page,
    type_place,
    post_status,
):
    PostsPage(page=page, post_status=post_status) \
        .open_page() \
        .check_post_details_elements()


@flaky(max_runs=2)
@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", [ScenarioType.ST_GOOD])
@pytest.mark.parametrize("post_status", [PostStatus.REJECTED])
@allure.id(857731)
@allure.title(
    "[Посты] Проверка отображения детальной страницы поста в статусе {post_status.name}"
)
def test_rejected_post_details_page_ui(
    get_authorize_user_with_posts, page, type_place, scenario_type, post_status
):
    PostsPage(
        page=page,
        scenario_type=scenario_type,
        post_status=post_status,
    ) \
        .open_page() \
        .check_post_details_elements()


@pytest.mark.parametrize("type_place", [TypePlace.TELEGRAM])
@pytest.mark.parametrize("post_status", [PostStatus.CREATED])
@allure.id(857382)
@allure.title("[Посты] Проверка удаления поста")
def test_post_deleting(
    get_authorize_user_without_rejected_posts, page, type_place, post_status
):
    PostsPage(page=page, post_status=post_status) \
        .open_page() \
        .check_post_deleting()


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("post_status", [PostStatus.CREATED])
@allure.id(857387)
@allure.title("[Посты] Проверка дублирования поста")
def test_post_duplication(
    get_authorize_user_without_rejected_posts, page, type_place, post_status
):
    PostsPage(page=page, post_status=post_status) \
        .open_page() \
        .check_post_duplication()


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize(("scenario_type", "link_type"), Scenarios.get_scenarios())
@pytest.mark.parametrize("post_status", [PostStatus.CREATED])
@allure.id(857386)
@allure.title("[Посты] Проверка создания поста")
def test_post_creation(
    get_authorize_user_with_posts,
    page,
    type_place,
    scenario_type,
    link_type,
    post_status,
):
    PostsPage(
        page=page,
        scenario_type=scenario_type,
        link_type=link_type,
        post_status=post_status,
    ) \
        .open_page() \
        .check_post_creation()


@allure.id(857385)
@allure.title("[Посты] Проверка заглушки об отсутствии постов")
def test_check_no_posts_form(get_authorize_user_without_posts, page):
    PostsPage(page=page) \
        .open_page() \
        .check_no_posts_form()
