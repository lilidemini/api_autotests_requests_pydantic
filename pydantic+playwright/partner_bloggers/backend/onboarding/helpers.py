import allure

from common.common.api_client import ApiClient
from common.onboarding.common.constants import TimelineStatus
from common.onboarding.common.helpers import Onboarding
from common.onboarding.common.models import (
    TileStatesStates,
    UserSpecificParamWithActions,
)
from common.places.models import (
    EmptyPlaceStructure,
    PlacesStructure,
)
from common.services.test_data import Service
from partner_bloggers.backend.onboarding.test_data.test_data import (
    FIXED_PERIOD,
    PACK_DOMAIN,
    OtherTileStates,
    TileStates,
)
from partner_bloggers.backend.onboarding.test_data.tile_states import CPATileStates
from partner_bloggers.backend.onboarding.test_data.timeline import Timelines


class PartnerBloggersOnboarding(Onboarding):
    def __init__(self, api_client: ApiClient, fake_login: str):
        self.lang = "ru"
        self.service = Service.CPA
        super().__init__(api_client=api_client, fake_login=fake_login, lang=self.lang)

    @allure.step("Подготовка ожидаемых tile_states онбординга")
    def prepare_expected_tile_states(
        self, step: TimelineStatus, place_info: PlacesStructure
    ) -> list[TileStatesStates]:
        exp_tile_states = TileStates.get_tile_state(step=step).copy()
        if step in TimelineStatus.pb_statuses_with_contract():
            referral_program = CPATileStates.get_referral_program_with_link(
                place_id=place_info.id
            )
            exp_tile_states.append(referral_program)
        exp_tile_states.sort(key=lambda x: x.slug)
        return exp_tile_states

    @allure.step("Проверка данных панели онбординга")
    def verify_onboarding_board(
        self,
        step: TimelineStatus,
        place_info: PlacesStructure | EmptyPlaceStructure,
        *,
        is_trial: bool | None = None,
    ) -> None:
        board = self.get_board().data
        if step not in TimelineStatus.statuses_wo_timeline():
            select = self.get_select_by_place_id(board=board, place_info=place_info)
            self.verify_place_info(select=select, place_info=place_info)
            self.verify_service_info(select=select, service=self.service, step=step)
            timeline = board.timelines.get(str(select.id))
            self.verify_timeline(
                timeline=timeline, place_info=place_info, timeline_id=select.id
            )
            self.verify_timeline_states(
                timeline_states=timeline.timeline_states,
                expected_data=Timelines.get_timeline_state(
                    step=step, is_trial=is_trial
                ),
            )
            self.verify_tile_states(
                tile_states=timeline.tile_states, step=step, place_info=place_info
            )
        self.verify_other_tile_states(
            other_tile_states=board.other_tile_states,
            expected_data=OtherTileStates.get_other_tile_state(step=step),
        )

    @allure.step("Проверка tile_states онбординга")
    def verify_tile_states(
        self,
        tile_states: list[TileStatesStates],
        step: TimelineStatus,
        place_info: PlacesStructure,
    ) -> None:
        tile_states.sort(key=lambda x: x.slug)
        for act_tile_state in tile_states:
            self.verify_user_specific_param(
                act_tile_state=act_tile_state, place_info=place_info
            )
            act_tile_state.user_specific_param = {}
        exp_tile_states = self.prepare_expected_tile_states(
            step=step, place_info=place_info
        )
        assert (
            tile_states == exp_tile_states
        ), f"TileStates не совпадают {tile_states} != {exp_tile_states}"

    @allure.step("Проверка параметров специфичных для пользователя")
    def verify_user_specific_param(
        self,
        act_tile_state: TileStatesStates,
        place_info: PlacesStructure | EmptyPlaceStructure,
    ) -> None:
        match act_tile_state.slug:
            case CPATileStates.CONFIRMING_CHECK.value.slug:
                self.verify_user_specific_param_for_added_place(
                    user_specific_param=act_tile_state.user_specific_param,
                    place_info=place_info,
                )
            case CPATileStates.EMPTY_ADS_CONTENT.value.slug:
                assert (
                    not act_tile_state.user_specific_param.has_posts
                ), "У пользователя есть посты"
            case CPATileStates.MONTH_STAT.value.slug:
                self.verify_user_specific_param_for_stat(
                    user_specific_param=act_tile_state.user_specific_param,
                    place_info=place_info,
                    service=self.service,
                )

    @staticmethod
    @allure.step("Проверка параметров специфичных для пользователя в статистике")
    def verify_user_specific_param_for_stat(
        user_specific_param: UserSpecificParamWithActions,
        place_info: PlacesStructure,
        service: Service,
    ) -> None:
        assert (
            user_specific_param.fixed_period == FIXED_PERIOD
        ), "Не совпадают фильтры периода в user_specific_param"
        act_places = user_specific_param.default_field_pack_domain
        assert place_info.name in [
            place.title for place in act_places
        ], f"Отсутствует название площадки {place_info.name} в фильтре онбординга"
        assert place_info.id in [
            int(place.value[0]) for place in act_places[1:]
        ], f"Отсутствует id площадки {place_info.id} в фильтре онбординга"
        assert (
            user_specific_param.default_field_pack_service_id == service
        ), "Неверный id сервиса в user_specific_param"
        assert (
            act_places[0] == PACK_DOMAIN
        ), "Отсутствует фильтр по всем блогам в онбординге"
