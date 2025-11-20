import allure
import pytest

from common.registration.models import TypePlace
from partner_bloggers.backend.posts.constants import (
    PostStatus,
    PostUrlErrors,
    ScenarioType,
)
from partner_bloggers.backend.posts.helpers import Posts
from partner_bloggers.backend.posts.test_data import (
    PostModerationValidation,
    PostRejectReasons,
    PostUrls,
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
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.CREATED])
@allure.id(834310)
@allure.title(
    "Отправка на модерацию поста в статусе {post_status.name} со сценарием {scenario_type.name}"
)
def test_send_post_on_moderation(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts.send_post_to_moderation(post_id=post_id, type_place=type_place)
    posts.check_post_status(post_id=post_id, expected_status=PostStatus.IN_PROGRESS)


@pytest.mark.parametrize("type_place", [TypePlace.TELEGRAM])
@pytest.mark.parametrize("scenario_type", [ScenarioType.ST_SHOP])
@pytest.mark.parametrize("post_status", [PostStatus.CREATED])
@allure.id(834320)
@allure.title("Автоотклонение поста со сценарием {scenario_type.name}")
def test_auto_reject_of_post(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts.send_post_to_moderation(post_id=post_id, type_place=type_place)
    posts.check_post_status(
        post_id=post_id, expected_status=PostStatus.REJECTED, with_wait=True
    )


@pytest.mark.parametrize("scenario_type", [ScenarioType.ST_GOOD])
@pytest.mark.parametrize("post_status", [PostStatus.CREATED])
@pytest.mark.parametrize(
    "additional_params", [PostModerationValidation.VALID_URL.dict()]
)
@allure.id(834319)
@allure.title("Автоподтверждение поста со сценарием {scenario_type.name}")
def test_auto_approve_of_post(
    get_user_to_check_auto_approve_of_post,
    scenario_type,
    post_status,
    additional_params,
):
    api_client, user, post_id = get_user_to_check_auto_approve_of_post
    posts = Posts(
        api_client=api_client, fake_login=user.login, scenario_type=scenario_type
    )
    posts.change_short_link(
        post_id=post_id, short_link=additional_params.get("short_link")
    )
    posts.send_post_to_moderation(
        post_id=post_id, post_url=additional_params.get("post_url")
    )
    posts.check_post_status(
        post_id=post_id, expected_status=PostStatus.APPROVED, with_wait=True
    )


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.REJECTED])
@allure.id(834306)
@allure.title("Перемодерация не тотально отклоненного поста")
def test_resend_rejected_post_on_moderation(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts.resend_post_to_moderation(post_id=post_id)
    posts.check_post_status(post_id=post_id, expected_status=PostStatus.IN_PROGRESS)


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("reject_reason", PostRejectReasons.get_total_reject_reasons())
@allure.id(834307)
@allure.title("Отсутствие перемодерации тотально отклоненного поста")
def test_impossibility_to_resend_total_rejected_post_on_moderation(
    get_user_with_rejected_post, type_place, scenario_type, reject_reason
):
    api_client, login, post_id = get_user_with_rejected_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts.resend_post_to_moderation(post_id=post_id, with_errors=True)
    posts.check_post_status(post_id=post_id, expected_status=PostStatus.REJECTED)


@pytest.mark.parametrize("type_place", [TypePlace.TELEGRAM])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.REJECTED])
@allure.id(834314)
@allure.title("Модерация отклоненного поста с новой ссылкой на пост")
def test_send_on_moderation_rejected_post(
    get_user_with_post, scenario_type, type_place, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts.delete_post_link(post_id=post_id)
    posts.send_post_to_moderation(post_id=post_id, type_place=type_place)
    posts.check_post_status(post_id=post_id, expected_status=PostStatus.IN_PROGRESS)


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", [ScenarioType.ST_GOOD])
@pytest.mark.parametrize("post_status", [PostStatus.CREATED])
@pytest.mark.parametrize("reject_reason", PostRejectReasons.get_reject_reasons())
@allure.id(834309)
@allure.title("Проверка причины отклонения постов")
def test_reject_reasons_of_post_link(
    get_user_with_post, scenario_type, type_place, post_status, reject_reason
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts.send_post_to_moderation(post_id=post_id, type_place=type_place)
    posts.moderate_post(
        post_id=post_id,
        status=PostStatus.REJECTED,
        reject_reasons=[reject_reason],
    )
    posts.check_post_reject_reason(post_id=post_id, expected_reasons=[reject_reason])


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", [ScenarioType.ST_SHOP])
@pytest.mark.parametrize("post_status", [PostStatus.CREATED])
@allure.id(834317)
@allure.title("Проверка нескольких причин отклонения постов")
def test_multiple_reject_reasons_of_post_link(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    reject_reasons = PostRejectReasons.get_multiple_reject_reasons(count=3)
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts.send_post_to_moderation(post_id=post_id, type_place=type_place)
    posts.moderate_post(
        post_id=post_id,
        status=PostStatus.REJECTED,
        reject_reasons=reject_reasons,
    )
    posts.check_post_reject_reason(post_id=post_id, expected_reasons=reject_reasons)


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.CREATED])
@pytest.mark.parametrize(
    "validation",
    [PostModerationValidation.WRONG_URL, PostModerationValidation.EMPTY_URL],
)
@allure.id(834315)
@allure.title("Валидация некорректных ссылок на пост при отправке поста на модерацию")
def test_validation_of_incorrect_post_link(
    get_user_with_post, type_place, scenario_type, post_status, validation
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    response = posts.send_post_to_moderation(
        post_id=post_id, post_url=validation.post_url, with_errors=True
    )[0].description
    assert response == validation.error, "Некорректное сообщение об ошибке"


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
@allure.id(834308)
@allure.title(
    "Валидация ссылки на пост c другим типом площадки при отправке поста на модерацию"
)
def test_validation_of_post_link_with_wrong_type_place(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    response = posts.send_post_to_moderation(
        post_id=post_id,
        type_place=TypePlace.TIKTOK,
        with_errors=True,
    )[0].description
    assert response == PostUrlErrors.WRONG_TYPE_PLACE.format(
        **PostUrls.get_url_data(type_place=type_place).dict()
    ), "Некорректное сообщение об ошибке"


@pytest.mark.parametrize("type_place", [TypePlace.VK_GROUP])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.APPROVED])
@allure.id(834311)
@allure.title(
    "Валидация повторной ссылки на пост пользователя при отправке на модерацию"
)
def test_validation_of_existing_post_link(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    post_info = posts.get_post_info(post_id=post_id)
    post_id = (
        posts.duplicate_post(post_info=post_info).place_info[0].links_info[0].post_id
    )
    response = posts.send_post_to_moderation(
        post_id=post_id, post_url=post_info.post_link, with_errors=True
    )[0].description
    assert response == PostUrlErrors.EXISTING_USER_URL.format(
        salted_post_id=post_info.salted_post_id
    ), "Некорректное сообщение об ошибке"


@pytest.mark.parametrize("type_place", [TypePlace.RUTUBE_CHANNEL])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.CREATED])
@allure.id(834318)
@allure.title(
    "Валидация повторной ссылки на пост другого пользователя при отправке на модерацию"
)
def test_validation_of_existing_post_link_from_another_user(
    get_user_with_post, type_place, scenario_type, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    response = posts.send_post_to_moderation(
        post_id=post_id,
        post_url=posts.get_post_link_from_another_user(
            type_place=type_place, login=login
        ),
        with_errors=True,
    )[0].description
    assert (
        response == PostUrlErrors.EXISTING_ANOTHER_USER_URL
    ), "Некорректное сообщение об ошибке"


@pytest.mark.parametrize("type_place", [TypePlace.RUTUBE_CHANNEL])
@pytest.mark.parametrize("scenario_type", ScenarioType.get_scenario_types())
@pytest.mark.parametrize("post_status", [PostStatus.CREATED])
@allure.id(834322)
@allure.title(
    "Валидация истекшего срока прикладывания ссылки на пост при отправке на модерацию"
)
def test_validation_of_expired_period_to_set_post_link(
    get_user_with_post, scenario_type, type_place, post_status
):
    api_client, login, post_id = get_user_with_post
    posts = Posts(api_client=api_client, fake_login=login, scenario_type=scenario_type)
    posts.expire_to_set_post_link(post_id=post_id)
    response = posts.send_post_to_moderation(
        post_id=post_id,
        type_place=type_place,
        with_errors=True,
    )[0].description
    assert response == PostUrlErrors.EXPIRED_URL, "Некорректное сообщение об ошибке"
