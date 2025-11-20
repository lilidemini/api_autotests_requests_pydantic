import json

from copy import copy
from enum import Enum
from http import HTTPStatus

import allure
import pytest

from common.assessor.helpers import Assessor
from common.common.api_client import ApiClient
from common.common.base_enums import Condition
from common.common.db_client import DbClient
from common.common.waiters import wait_for
from common.pg_queries.queries import PostsQueries
from common.registration.models import TypePlace
from config import conf
from partner_bloggers.backend.posts.constants import (
    CATEGORY,
    LinkType,
    PostErrors,
    PostStatus,
    ScenarioPath,
    ScenarioType,
)
from partner_bloggers.backend.posts.models import (
    ApprovedPlace,
    ApprovedPlacesResponse,
    CategoriesInfoResponse,
    CategoryInfo,
    ExistenceInfo,
    ExistenceResponse,
    GoodsItem,
    LinkInfoRequest,
    Post,
    PostCreationData,
    PostCreationResponse,
    PostError,
    PostInfoResponse,
    PostLink,
    PostsDataRequest,
    PostsResponse,
    ScenarioResponse,
    ShopsItem,
    build_create_post_request_body,
    build_links_structure_for_goods,
    build_links_structure_for_shops,
)
from partner_bloggers.backend.posts.test_data import (
    PostRejectReasons,
    PostUrls,
    RejectReasons,
)
from partner_bloggers.backend.posts.utils import salted_hex


class PostsEndpoints(Enum):
    GET_POSTS = "/cpa/cpa_posts/posts_list/"
    POST_INFO = "/cpa/cpa_posts/{post_id}"
    CREATE_POST = "/cpa/cpa_posts/generate_posts/"
    PLACES_WITH_PAGE_ID = "/cpa/cpa_posts/get_place_and_page/"
    GET_CATEGORIES = "/v2/cpa/gen/cpa-categories/?login={login}&scenario={scenario}"
    SCENARIO_DATA = "/v2/cpa/gen/{path}/"
    CHECK_EXISTENCE = "/v2/cpa/gen/check-objects/"
    SET_POST_URL = "/cpa/cpa_posts/{post_id}/set_post_url/"
    RESEND_TO_MODERATION = "/cpa/cpa_posts/{post_id}/resend_post_to_moderation/"
    DELETE_POST = "/cpa/cpa_posts/{post_id}/"
    DELETE_POST_LINK = "/cpa/cpa_posts/{post_id}/clear_post_link/"


class PostsFrontend:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str,
        scenario_type: ScenarioType,
        link_type: LinkType | None = None,
        lang: str | None = None,
    ) -> None:
        self.api = copy(api_client)
        self.api.base_url = conf.base_url
        self.fake_login = fake_login
        self.scenario_type = scenario_type
        self.link_type = link_type or LinkType.LT_DEFAULT
        self.lang = lang or "ru"
        self.additional_params = (
            dict(link_type=self.link_type)
            if self.scenario_type == ScenarioType.ST_SHOP
            else None
        )

    @property
    def get_headers(self) -> dict[str, str]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение рекламных категорий")
    def get_market_categories(self) -> list[CategoryInfo]:
        return CategoriesInfoResponse(
            **self.api.get(
                path=PostsEndpoints.GET_CATEGORIES.value.format(
                    login=self.fake_login, scenario=self.scenario_type
                ),
                additional_params=self.additional_params,
                headers=self.get_headers,
            ).json()
        ).market_categories_info

    @allure.step("Получение данных по категории при создании поста")
    def get_data_by_category(self, page_id: int) -> list[GoodsItem] | list[ShopsItem]:
        query = self.get_market_categories()[0].saas_query
        response = ScenarioResponse(
            **self.api.post(
                path=PostsEndpoints.SCENARIO_DATA.value.format(
                    path=ScenarioPath[self.scenario_type.name]
                ),
                json={
                    "q": query,
                    "page": page_id,
                    "object_type": CATEGORY,
                    "link_type": self.link_type,
                    "pageNumber": 1
                },
                additional_params=self.additional_params,
                headers=self.get_headers,
            ).json()
        )
        return getattr(response, self.scenario_type.name)

    @allure.step("Проверка доступности ссылок в посте")
    def check_links_existence(self, links: list[PostLink]) -> list[ExistenceInfo]:
        urls = [link.url for link in links]
        return ExistenceResponse(
            **self.api.post(
                path=PostsEndpoints.CHECK_EXISTENCE.value,
                json={"scenario": self.scenario_type, "urls": urls},
                headers=self.get_headers,
            ).json()
        ).objects

    @allure.step("Получение доступных ссылок")
    def get_existing_links(self, links: list[PostLink]) -> list[PostLink]:
        existing_urls = [
            link.url for link in self.check_links_existence(links=links) if link.exists
        ]
        if not existing_urls:
            pytest.skip("Нет доступных ссылок в посте")
        return list(filter(lambda link: link.url in existing_urls, links))


class Posts:
    def __init__(
        self,
        api_client: ApiClient,
        fake_login: str,
        scenario_type: ScenarioType,
        lang: str | None = None,
    ) -> None:
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.fake_login = fake_login
        self.scenario_type = scenario_type
        self.lang = lang or "RU"
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @property
    def get_headers(self) -> dict[str, str]:
        return {"Content-Type": "application/json"}

    @allure.step("Получение информации о постах")
    def get_posts_info(self, **kwargs) -> list[Post]:
        data = json.dumps(PostsDataRequest(**kwargs).dict(exclude_none=True))
        return PostsResponse(
            **self.api.get(
                path=PostsEndpoints.GET_POSTS.value,
                headers=self.get_headers,
                additional_params=self.additional_params | {"data": data},
            ).json()
        ).data.results

    @allure.step("Получение информации о посте")
    def get_post_info(
        self, post_id: int, *, with_errors: bool = False
    ) -> Post | PostError:
        salted_post_id = salted_hex(post_id=post_id)
        return PostInfoResponse(
            **self.api.get(
                path=PostsEndpoints.POST_INFO.value.format(post_id=salted_post_id),
                headers=self.get_headers,
                additional_params=self.additional_params,
                status_code=HTTPStatus.OK if not with_errors else HTTPStatus.NOT_FOUND,
            ).json()
        ).data

    @allure.step("Получение информации о посте по id поста")
    def get_post_by_post_id(
        self,
        post_id: int,
        data: dict | None = None,
    ) -> Post:
        posts_info = self.get_posts_info(data=data)
        post_info = next(filter(lambda post: post.id == post_id, posts_info), None)
        assert post_info, f"Пост c id={post_id} не найден"
        return post_info

    @allure.step("Получение информации об одобренных площадках в РСЯдБ")
    def get_pb_approved_places(self) -> list[ApprovedPlace]:
        return ApprovedPlacesResponse(
            **self.api.get(
                path=PostsEndpoints.PLACES_WITH_PAGE_ID.value,
                headers=self.get_headers,
                additional_params=self.additional_params,
            ).json()
        ).data

    @allure.step("Ожидание одобренных площадок в РСЯдБ")
    def wait_for_pb_approved_places(self) -> list[ApprovedPlace]:
        return wait_for(lambda: self.get_pb_approved_places(), step=5)

    @allure.step("Получение одобренной площадки в РСЯдБ по id площадки")
    def get_pb_approved_place_by_place_id(self, place_id: int) -> ApprovedPlace:
        approved_places = self.get_pb_approved_places()
        approved_place = next(
            filter(lambda place: place.place_id == place_id, approved_places), None
        )
        assert approved_place, f"Одобренная площадка c id={place_id} не найдена"
        return approved_place

    def get_existing_links_from_post(
        self, links: list[PostLink]
    ) -> list[LinkInfoRequest]:
        existing_links = PostsFrontend(
            api_client=self.api,
            fake_login=self.fake_login,
            scenario_type=self.scenario_type,
        ).get_existing_links(links=links)
        match self.scenario_type:
            case ScenarioType.ST_GOOD:
                return [
                    LinkInfoRequest(
                        model_id=link.url.rstrip("_model"),
                        **link.dict(exclude={"description"}),
                    )
                    for link in existing_links
                ]
            case ScenarioType.ST_SHOP:
                return [
                    LinkInfoRequest(
                        description=None if not link.description else link.description,
                        **link.dict(exclude={"description"}),
                    )
                    for link in existing_links
                ]

    def get_links_by_scenario_type(
        self, page_id: int, links_count: int = 1, **kwargs
    ) -> list[LinkInfoRequest]:
        link_type = kwargs.pop("link_type", LinkType.LT_DEFAULT)
        links = PostsFrontend(
            api_client=self.api,
            fake_login=self.fake_login,
            scenario_type=self.scenario_type,
            link_type=link_type,
        ).get_data_by_category(page_id=page_id)[:links_count]
        match self.scenario_type:
            case ScenarioType.ST_GOOD:
                return build_links_structure_for_goods(links=links, **kwargs)
            case ScenarioType.ST_SHOP:
                return build_links_structure_for_shops(
                    links=links, link_type=link_type, **kwargs
                )

    @allure.step("Создание нового поста")
    def create_new_post(
        self,
        place_info: ApprovedPlace,
        links_info: list[LinkInfoRequest],
        *,
        with_errors: bool = False,
    ) -> PostCreationData:
        return PostCreationResponse(
            **self.api.post(
                path=PostsEndpoints.CREATE_POST.value,
                json=build_create_post_request_body(
                    scenario_type=self.scenario_type,
                    place_info=place_info,
                    links_info=links_info,
                ),
                headers=self.get_headers,
                additional_params=self.additional_params,
                status_code=HTTPStatus.CREATED
                if not with_errors
                else HTTPStatus.INTERNAL_SERVER_ERROR,
            ).json()
        ).data

    @staticmethod
    def _verify_specific_links_info_for_shops(
        act_link: PostLink,
        exp_link: LinkInfoRequest,
    ):
        assert (
            act_link.link_type == exp_link.link_type
        ), f"Link_type не совпадает: {act_link.link_type} != {exp_link.link_type}"
        assert (
            act_link.domain == exp_link.domain
        ), f"Domain не совпадает: {act_link.domain} != {exp_link.domain}"
        assert (
            act_link.description == exp_link.description
        ), f"Description не совпадает: {act_link.description} != {exp_link.description}"
        assert (
            act_link.promo_data == exp_link.promo_data
        ), f"Promo_data не совпадает: {act_link.promo_data} != {exp_link.promo_data}"

    @allure.step("Проверка линков в посте")
    def verify_links_info(
        self,
        act_links: list[PostLink],
        exp_links: list[LinkInfoRequest],
    ):
        act_links.sort(key=lambda link: link.id)
        assert len(act_links) == len(
            exp_links
        ), f"Количество линков {len(act_links)} != ожидаемому {len(exp_links)}"

        for act_link, exp_link in zip(act_links, exp_links, strict=False):
            assert (
                act_link.prompt == exp_link.prompt
            ), f"Prompt не совпадает: {act_link.prompt} != {exp_link.prompt}"
            assert (
                act_link.color == exp_link.color
            ), f"Color не совпадает: {act_link.color} != {exp_link.color}"
            assert (
                act_link.url == exp_link.url
            ), f"URL не совпадает: {act_link.url} != {exp_link.url}"
            if self.scenario_type == ScenarioType.ST_SHOP:
                self._verify_specific_links_info_for_shops(act_link, exp_link)

    @staticmethod
    @allure.step("Проверка площадки в посте")
    def verify_place_info(act_place: Post, exp_place: ApprovedPlace):
        assert (
            act_place.place_id == exp_place.place_id
        ), "Пост создан для неверной площадки"
        assert (
            act_place.place_name == exp_place.place_name
        ), f"Название площадки в посте {act_place.place_name} != ожидаемому {exp_place.place_name}"
        assert (
            act_place.place_url == exp_place.place_url
        ), f"Ссылка площадки в посте {act_place.place_url} != ожидаемой {exp_place.place_url}"

    @allure.step("Проверка созданного поста")
    def verify_created_post(
        self, post_id: int, place_info: ApprovedPlace, links_info: list[LinkInfoRequest]
    ) -> None:
        act_post = self.get_post_by_post_id(
            post_id=post_id,
            data={
                "status": PostStatus.CREATED,
                "place_id": place_info.place_id,
                "search_query": links_info[0].prompt,
            },
        )
        assert (
            act_post.scenario_type == self.scenario_type
        ), f"Сценарий поста {act_post.scenario_type} != ожидаемому {self.scenario_type}"
        assert (
            act_post.status_slug == PostStatus.CREATED.name
        ), f"Статус поста {act_post.status_slug} != ожидаемому {PostStatus.CREATED.name}"
        self.verify_place_info(act_place=act_post, exp_place=place_info)
        self.verify_links_info(act_links=act_post.links, exp_links=links_info)

    @allure.step("Отправка поста на модерацию")
    def send_post_to_moderation(
        self,
        post_id: int,
        post_url: str | None = None,
        type_place: TypePlace | None = None,
        *,
        with_errors: bool = False,
    ) -> Post | list[PostError]:
        post_url = post_url or PostUrls.get_post_url(type_place=type_place)
        response = PostInfoResponse(
            **self.api.put(
                path=PostsEndpoints.SET_POST_URL.value.format(post_id=post_id),
                json={"post_url": post_url},
                headers=self.get_headers,
                additional_params=self.additional_params,
                status_code=HTTPStatus.OK
                if not with_errors
                else HTTPStatus.BAD_REQUEST,
            ).json()
        ).data
        if not with_errors:
            assert (
                response.post_link == post_url
            ), f"Приложенная ссылка на пост {response.post_link} != ожидаемой {post_url}"
        return response

    @allure.step("Отправка поста на перемодерацию")
    def resend_post_to_moderation(
        self, post_id: int, *, with_errors: bool = False
    ) -> Post:
        return PostInfoResponse(
            **self.api.post(
                path=PostsEndpoints.RESEND_TO_MODERATION.value.format(post_id=post_id),
                json={},
                headers=self.get_headers,
                additional_params=self.additional_params,
                status_code=HTTPStatus.OK
                if not with_errors
                else HTTPStatus.BAD_REQUEST,
            ).json()
        ).data

    @allure.step("Проверка статуса поста")
    def check_post_status(
        self,
        post_id: int,
        expected_status: PostStatus,
        *,
        with_wait: bool | None = False,
    ):
        wait_params = {"timeout": 500, "step": 10} if with_wait else {}
        result = wait_for(
            lambda: self.get_post_info(post_id=post_id).status_slug
            == expected_status.name,
            **wait_params,
        )
        assert result, f"Статус поста не стал ожидаемым {expected_status.name}"

    @allure.step("Проверка причин отклонения поста")
    def check_post_reject_reason(
        self, post_id: int, expected_reasons: list[PostRejectReasons]
    ):
        post_info = self.get_post_info(post_id=post_id)
        expected_reasons.sort(key=lambda x: x.value.id)
        expected_total_reasons = list(
            filter(
                lambda reason: reason in PostRejectReasons.get_total_reject_reasons(),
                expected_reasons,
            )
        )
        if expected_total_reasons:
            expected_reasons = expected_total_reasons[:1]
            assert (
                post_info.is_total
            ), f"Пост с id={post_id} не стал тотально отклоненным"
        assert len(post_info.reject_reasons) == len(
            expected_reasons
        ), f"Количество причин отклонения {len(post_info.reject_reasons)} != ожидаемому {len(expected_reasons)}"
        assert all(
            act.description == exp.value.description
            and act.caption == exp.value.caption
            for act, exp, in zip(
                post_info.reject_reasons, expected_reasons, strict=False
            )
        ), f"Причины отклонения поста {post_info.reject_reasons} != ожидаемым {expected_reasons}"

    @allure.step("Модерация поста в статус {status}")
    def moderate_post(
        self,
        post_id: int,
        status: PostStatus,
        reject_reasons: list[RejectReasons] | None = None,
    ):
        Assessor(api_client=self.api).moderate_post(
            salted_post_id=salted_hex(post_id=post_id),
            status=status,
            reject_reasons=reject_reasons,
        )
        self.check_post_status(post_id=post_id, expected_status=status)

    @allure.step("Дублирование поста")
    def duplicate_post(self, post_info: Post) -> PostCreationData:
        place_info = self.get_pb_approved_place_by_place_id(place_id=post_info.place_id)
        links_info = self.get_existing_links_from_post(links=post_info.links)
        return self.create_new_post(place_info=place_info, links_info=links_info)

    @staticmethod
    @allure.step("Сделать истекшим срок прикладывания ссылки на пост")
    def expire_to_set_post_link(post_id: int):
        with DbClient() as db:
            db.cursor.execute(
                query=PostsQueries.UPDATE_CREATION_DATE_OF_POST_LINK.get_query(
                    post_id=post_id
                )
            )

    @staticmethod
    @allure.step("Получить ссылку на пост у другого пользователя")
    def get_post_link_from_another_user(login: str, type_place: TypePlace) -> str:
        with DbClient() as db:
            return db.get_first_value(
                query=PostsQueries.GET_POST_LINK.get_query(
                    login=login,
                    type_place_id=type_place.id,
                    condition=Condition.NOT_EQUAL,
                )
            )

    @staticmethod
    @allure.step("Изменить рекламную ссылку на пост")
    def change_short_link(post_id: int, short_link: str):
        with DbClient() as db:
            db.cursor.execute(
                query=PostsQueries.UPDATE_SHORT_LINK.get_query(
                    post_id=post_id, short_link=short_link
                )
            )

    @allure.step("Удаление ссылки на пост")
    def delete_post_link(self, post_id: int):
        response = PostInfoResponse(
            **self.api.put(
                path=PostsEndpoints.DELETE_POST_LINK.value.format(post_id=post_id),
                headers=self.get_headers,
                additional_params=self.additional_params,
            ).json()
        ).data
        assert not response.post_link, "Ссылка на пост с id={post_id} не удалилась"

    @allure.step("Удаление поста")
    def delete_post(self, post_id: int, *, with_errors: bool = False):
        self.api.delete(
            path=PostsEndpoints.DELETE_POST.value.format(
                post_id=salted_hex(post_id=post_id)
            ),
            headers=self.get_headers,
            additional_params=self.additional_params,
            status_code=HTTPStatus.OK if not with_errors else HTTPStatus.BAD_REQUEST,
        ).json()

    @allure.step("Проверка существования поста с post_id={post_id}")
    def verify_post_existence(self, post_id: int, *, is_deleted: bool = False):
        post_info = self.get_post_info(post_id=post_id, with_errors=is_deleted)
        if is_deleted:
            assert (
                post_info.description == PostErrors.NO_POST
            ), "Некорректное сообщение об ошибке"
        else:
            assert (
                post_info.id == post_id
            ), "Не совпадает post_id: {post_info.id} != {post_id}"

    @allure.step("Проверка площадки у постов")
    def check_posts_place_id(self, posts_info: list[Post], place_id: int):
        assert all(
            post.place_id == place_id for post in posts_info
        ), f"Не все посты с площадкой с id={place_id}"

    @allure.step("Проверка статуса у постов")
    def check_posts_status(self, posts_info: list[Post], post_status: PostStatus):
        assert all(
            post.status_slug == post_status.name for post in posts_info
        ), f"Не все посты в статусе {post_status.name}"

    @allure.step("Проверка ссылки на пост")
    def check_posts_link(
        self, posts_info: list[Post], post_link: str, post_id: int | None = None
    ):
        if post_id:
            assert len(posts_info) == 1, f"Несколько постов с post_link={post_link}"
            assert (
                posts_info[0].id == post_id
            ), f"Пост с id={posts_info[0].id} != ожидаемому {post_id}"
        assert all(
            post_link in post.post_link for post in posts_info
        ), f"Не все посты с post_link={post_link}"

    @allure.step("Проверка prompt у постов")
    def check_posts_prompt(self, posts_info: list[Post], prompt: str):
        for post in posts_info:
            assert any(
                prompt in link.prompt for link in post.links
            ), f"Не найден prompt={prompt} в посте {post}"
