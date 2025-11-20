import allure
import pytest

from common.assessor.enums import StTransition
from common.contract.test_data import ContractsStatus
from common.places.helpers import Places
from common.registration.models import TypePlace
from common.services.test_data import Service
from flaky import flaky

from distribution_interface.backend.onboarding.common.test_data.tile_states import MarketTileStates
from distribution_interface.frontend.pages.program_page import ProgramsPage
from distribution_interface.frontend.test_data.program_test_data import (
    ProgramsStatus,
    ProgramsTooltip,
)


@allure.id(779157)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [{"type_place": TypePlace.CONTENT_SITE}])
@allure.title("[UI] Проверка страницы программ на {lang} языке")
@flaky(max_runs=3)
def test_programs_page(
    get_authorize_user_with_confirm_place, page, additional_params, lang
):
    place, _, _ = get_authorize_user_with_confirm_place
    ProgramsPage(page=page, lang=lang, places=[place]) \
        .open_page() \
        .check_all_elements()


@allure.id(838467)
@allure.title("[UI] Проверка подключения программы с тестовым периодом со страницы программ на {lang} языке")
@pytest.mark.parametrize("additional_params", [{"type_place": TypePlace.CONTENT_SITE}])
@pytest.mark.parametrize(
    ("lang", "main_instrument", "instruments"),
    [
        (
            "ru",
            MarketTileStates.PARTNER_LINKS_MARKET_RU,
            [MarketTileStates.WIDGETS_MARKET_RU, MarketTileStates.ARTICLE_NUMBER_MARKET_RU]
        ),
        (
            "en",
            MarketTileStates.PARTNER_LINKS_MARKET_EN,
            [MarketTileStates.WIDGETS_MARKET_EN, MarketTileStates.ARTICLE_NUMBER_MARKET_EN]
        ),
    ]
)
@flaky(max_runs=3)
def test_connect_trial_program(
    get_authorize_user_with_confirm_place, page, additional_params, lang, main_instrument, instruments
):
    place, _, _ = get_authorize_user_with_confirm_place
    ProgramsPage(page=page, lang=lang, places=[place], service=Service.MARKET) \
        .open_page() \
        .connect_to_program() \
        .check_trial_program_connected(main_instrument=main_instrument, instruments=instruments)


@allure.id(838465)
@allure.title("[UI] Проверка подключения программы без тестового периода со страницы программ на {lang} языке")
@pytest.mark.parametrize("additional_params", [{"type_place": TypePlace.CONTENT_SITE}])
@pytest.mark.parametrize("lang", ["ru", "en"])
@flaky(max_runs=3)
def test_connect_not_trial_program(
    get_authorize_user_with_confirm_place, page, additional_params, lang
):
    place, _, _ = get_authorize_user_with_confirm_place
    ProgramsPage(page=page, lang=lang, places=[place], service=Service.GAMES) \
        .open_page() \
        .connect_to_program() \
        .check_place_on_moderation()


@allure.id(838466)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [{"type_place": TypePlace.CONTENT_SITE}])
@allure.title("[UI] Проверка страницы программ с несколькими площадками на {lang} языке")
@flaky(max_runs=3)
def test_programs_page_with_several_places(
    get_authorize_user_with_confirm_place, page, additional_params, lang
):
    place, user, api_client = get_authorize_user_with_confirm_place
    places = Places(api_client=api_client, fake_login=user.login)
    new_place = places.add_new_place(type_place=TypePlace.CONTENT_SITE)
    places.confirm_place(place_link=new_place.link)
    ProgramsPage(page=page, lang=lang, places=[place, new_place], service=Service.GAMES) \
        .open_page() \
        .check_all_elements() \
        .select_place(place=new_place) \
        .connect_to_program() \
        .check_place_on_moderation() \
        .select_place(place=place) \
        .check_my_programs_empty_form()


@allure.title("[UI] Проверка сообщения, что нельзя подключить программу до подтверждения площадки на {lang} языке")
@pytest.mark.parametrize("additional_params", [{"type_place": TypePlace.COUPON_AGGREGATOR}])
@pytest.mark.parametrize("lang", ["ru", "en"])
@flaky(max_runs=3)
def test_not_possible_to_connect_before_place_confirmation(
    get_authorize_user_with_added_place, page, additional_params, lang
):
    place, _, _ = get_authorize_user_with_added_place
    ProgramsPage(page=page, lang=lang, places=[place], service=Service.GAMES) \
        .open_page() \
        .check_programs_status(
        status=ProgramsStatus.NOT_ALLOWED,
        tooltip=ProgramsTooltip.CONFIRM_PLACE,
    )


@allure.title("[UI] Проверка сообщения, что нельзя подключить программу на {lang} языке")
@pytest.mark.parametrize("additional_params", [{"type_place": TypePlace.CASH_BACK_SERVICE}])
@pytest.mark.parametrize("lang", ["ru", "en"])
@flaky(max_runs=3)
def test_not_possible_to_connect_program(
    get_authorize_user_with_confirm_place, page, additional_params, lang
):
    place, _, _ = get_authorize_user_with_confirm_place
    ProgramsPage(page=page, lang=lang, places=[place], service=Service.GAMES) \
        .open_page() \
        .check_programs_status(
        status=ProgramsStatus.NOT_ALLOWED,
        tooltip=ProgramsTooltip.NOT_ALLOWED,
        services=[Service.MARKET, Service.BUSINESS, Service.MARKET_B2B, Service.CORP_BROWSER, Service.DIRECT]
    )


@allure.title("[UI] Проверка сообщения, что нельзя подключить программу до подтверждения площадки на {lang} языке")
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("service", "status", "program_status_title", "program_status"),
    [
        (Service.MARKET, ContractsStatus.ACTIVE, ProgramsStatus.APPROVED, StTransition.AGREEMENT_CONCLUDED),
        (Service.TRAVEL, ContractsStatus.TERMINATED, ProgramsStatus.EXCLUDED, StTransition.EXCLUDED),
    ],
)
@flaky(max_runs=3)
def test_programs_statuses_with_contracts(
    get_user_with_contract, page, lang, service, status, program_status_title, program_status
):
    user, api_client = get_user_with_contract
    place = Places(api_client=api_client, fake_login=user).get_place_by_program(
        program=service.get_program_name(), status_slug=program_status
    )
    ProgramsPage(page=page, lang=lang) \
        .open_page() \
        .select_place(place=place) \
        .check_programs_status(status=program_status_title, services=[service])
