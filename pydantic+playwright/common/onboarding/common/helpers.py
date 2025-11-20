from enum import Enum

import allure

from common.common.api_client import ApiClient
from common.common.base_enums import ClidType
from common.onboarding.common.constants import TimelineStatus
from common.onboarding.common.models import (
    BoardModel,
    BoardResponse,
    BoardResponseWithActionParams,
    SelectModel,
    TileStatesStates,
    TimelinesModel,
    TimelineState,
    ToolsModel,
    UserSpecificParamModel,
)
from common.places.models import (
    EmptyPlaceStructure,
    PlacesStructure,
)
from common.registration.models import TypePlace
from common.services.test_data import (
    Service,
    ServiceTitle,
)
from common.users.db_actions import User
from config import conf

from distribution_interface.backend.onboarding.common.test_data.test_data import TEST_DATA_MAPPING
from distribution_interface.backend.onboarding.common.test_data.timeline import Timelines


class OnboardingEndpoints(Enum):
    GET_BOARD = "/onboarding/board/get_board/"


class Onboarding:
    def __init__(self, api_client: ApiClient, fake_login: str, lang: str | None = None):
        self.api = api_client
        self.api.base_url = conf.backend_url
        self.fake_login = fake_login
        self.lang = lang or "RU"
        self.additional_params = dict(
            session_id=f"fakesession:{fake_login}", lang=self.lang
        )

    @allure.step("Получение панели онбординга")
    def get_board(self, *, with_params: bool = False) -> BoardResponse:
        response = self.api.get(
            path=OnboardingEndpoints.GET_BOARD.value,
            headers=self.api.get_headers,
            additional_params=self.additional_params,
        ).json()
        return (
            BoardResponseWithActionParams(**response)
            if with_params
            else BoardResponse(**response)
        )

    @allure.step("Получение select по place_id")
    def get_select_by_place_id(
        self,
        board: BoardModel,
        place_info: PlacesStructure | EmptyPlaceStructure,
    ) -> SelectModel:
        select = next(
            filter(lambda s: s.place_id == place_info.id, board.selects),
            None,
        )
        assert select, f"Не найден select для площадки c id={place_info.id}"
        return select

    @allure.step("Проверка данных панели онбординга")
    def verify_onboarding_board(
        self,
        step: TimelineStatus,
        place_info: PlacesStructure | EmptyPlaceStructure,
        service: Service = None,
    ):
        board = self.get_board().data
        test_data = TEST_DATA_MAPPING.get(self.lang.upper()).get(service)
        if step not in TimelineStatus.statuses_wo_timeline():
            select = self.get_select_by_place_id(board=board, place_info=place_info)
            self.verify_place_info(select=select, place_info=place_info)
            self.verify_service_info(select=select, service=service, step=step)
            timeline = board.timelines.get(str(select.id))
            self.verify_timeline(
                timeline=timeline,
                place_info=place_info,
                timeline_id=select.id,
            )
            self.verify_timeline_states(
                timeline_states=timeline.timeline_states,
                expected_data=Timelines.get_timeline_states(service, self.lang).get(
                    step
                ),
            )
            self.verify_tile_states(
                tile_states=timeline.tile_states,
                expected_data=test_data.tile_states.get(step),
                step=step,
                place_info=place_info,
                service=service,
            )
        self.verify_other_tile_states(
            other_tile_states=board.other_tile_states,
            expected_data=test_data.other_tile_states.get(step),
        )

    @staticmethod
    @allure.step("Проверка информации о площадке")
    def verify_place_info(
        select: SelectModel, place_info: PlacesStructure | EmptyPlaceStructure
    ):
        assert select.place_id == place_info.id, "Неверный id площадки"
        assert select.place_name == place_info.name, "Неверное имя площадки"
        assert (
            select.place_url == place_info.link
        ), f"Неверная ссылка на площадку: {select.place_name} !+ {place_info.link}"

    @staticmethod
    @allure.step("Проверка информации о таймлайне")
    def verify_timeline(
        timeline: TimelinesModel,
        place_info: PlacesStructure | EmptyPlaceStructure,
        timeline_id: int,
    ):
        assert (
            timeline.id == timeline_id
        ), f"Не совпадает id таймлайна: {timeline.id} != {timeline_id}"
        assert timeline.place_id == place_info.id, "Неверный id площадки в таймлайне"
        assert (
            timeline.place_name == place_info.name
        ), "Неверное имя площадки в таймлайне"

    @allure.step("Проверка информации о подключенном сервисе")
    def verify_service_info(
        self, select: SelectModel, service: Service, step: TimelineStatus
    ):
        if step not in TimelineStatus.statuses_wo_service_info():
            assert (
                select.service
                == ServiceTitle.get_service_title(service=service, lang=self.lang).title
            ), "Неправильное название сервиса"
            assert (
                select.service_slug == service.name.lower()
            ), "Неправильное имя сервиса"

    @staticmethod
    @allure.step("Проверка параметров специфичных для пользователя")
    def verify_user_specific_param_for_added_place(
        user_specific_param: UserSpecificParamModel,
        place_info: EmptyPlaceStructure,
    ) -> None:
        type_place = TypePlace.get_type_info_by_label(label=place_info.type_place)
        match type_place:
            case TypePlace.YOUTUBE:
                assert (
                    user_specific_param.oauth_provider == "youtube"
                ), "Неверный oauth provider"
                assert user_specific_param.type == "oauth", "Неверный тип авторизации"
            case TypePlace.VK_GROUP:
                assert (
                    user_specific_param.oauth_provider == "vk"
                ), "Неверный oauth provider"
                assert user_specific_param.type == "oauth", "Неверный тип авторизации"
            case TypePlace.TELEGRAM:
                assert user_specific_param.show_bot, "Телеграм бот не показывается"
                assert (
                    user_specific_param.verification_code
                ), "Не указан код подтверждения"
            case _:
                assert user_specific_param.type == "site", "Неверный тип площадки"
                assert (
                    user_specific_param.place_link == place_info.link
                ), "Неверная ссылка на площадку в tile_states"
                assert (
                    user_specific_param.place_name == place_info.name
                ), "Неверное имя площадки в tile_states"
                assert (
                    user_specific_param.verification_code
                ), "Не указан код подтверждения"

    @allure.step("Проверка timeline_states онбординга")
    def verify_timeline_states(
        self,
        timeline_states: list[TimelineState],
        expected_data: list[TimelineState],
    ) -> None:
        timeline_states.sort(key=lambda x: x.slug)
        expected_data.sort(key=lambda x: x.slug)
        assert (
            timeline_states == expected_data
        ), f"TimelineStates не совпадают: {timeline_states} != {expected_data}"

    @allure.step("Проверка карточек онбординга")
    def verify_tile_states(
        self,
        tile_states: list[TileStatesStates],
        expected_data: list[TileStatesStates],
        step: TimelineStatus,
        place_info: PlacesStructure | EmptyPlaceStructure,
        service: Service,
    ):
        for act_tile_state in tile_states:
            if step == TimelineStatus.PLACE_ADDED:
                self.verify_user_specific_param_for_added_place(
                    act_tile_state.user_specific_param, place_info
                )
                act_tile_state.user_specific_param = {}
            exp_tile_states = next(
                filter(lambda tile: tile.slug == act_tile_state.slug, expected_data),
                None,
            )
            assert (
                exp_tile_states
            ), f"Не найдено ожидаемое значение для {act_tile_state.slug}"
            assert (
                act_tile_state == exp_tile_states
            ), f"TileStates не совпадают {tile_states} != {exp_tile_states}"

    @staticmethod
    @allure.step("Проверка дополнительных карточек онбординга")
    def verify_other_tile_states(
        other_tile_states: list[TileStatesStates], expected_data: list[TileStatesStates]
    ):
        if other_tile_states and other_tile_states[0].user_specific_param:
            other_tile_states[0].user_specific_param = ToolsModel(
                **other_tile_states[0].user_specific_param
            )
            expected_data[0].user_specific_param["tools"][0].actions.sort(
                key=lambda x: x.slug
            )
            other_tile_states[0].user_specific_param.tools[0].actions.sort(
                key=lambda x: x.slug
            )
        assert (
            other_tile_states == expected_data
        ), f"OtherTileStates не равно ожидаемому: {other_tile_states} != {expected_data}"

    @allure.step("Проверка клидов в карточках десктопа")
    def verify_desktop_clids(self):
        tiles = next(
            iter(self.get_board(with_params=True).data.timelines.values())
        ).tile_states
        search_tile = self._get_tile_by_slug(tiles, slug="search_form_desktop")
        assert (
            User.get_clid_by_type(
                login=self.fake_login, type_id=ClidType.DESKTOP_SEARCH_FORM
            )
            in search_tile.action.params.copy_value
        ), "Ссылка для поиска не содержит нужный клид"
        partner_link_tile = self._get_tile_by_slug(tiles, slug="partner_links_desktop")
        assert (
            User.get_clid_by_type(login=self.fake_login, type_id=ClidType.DESKTOP_LINKS)
            in partner_link_tile.action.params.copy_value
        ), "Ссылка для партнерских ссылок не содержит нужный клид"
        mobile_app_tile = self._get_tile_by_slug(
            tiles, slug="mobile_app_partner_links_desktop"
        )
        assert (
            User.get_clid_by_type(
                login=self.fake_login, type_id=ClidType.DESKTOP_MOBILE_APP_LINKS
            )
            in mobile_app_tile.action.params.copy_value
        ), "Ссылка для установки приложения не содержит нужный клид"

    @staticmethod
    def _get_tile_by_slug(tiles: list[TileStatesStates], slug: str) -> TileStatesStates:
        return next(iter(tile for tile in tiles if tile.slug == slug))
