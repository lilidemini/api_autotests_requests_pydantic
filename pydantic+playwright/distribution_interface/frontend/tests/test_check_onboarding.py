import allure
import pytest

from common.assessor.helpers import Assessor
from common.frontend.pages.onboarding_page import OnboardingPage
from common.onboarding.common.constants import TimelineStatus
from common.services.test_data import Service
from flaky import flaky

from distribution_interface.frontend.constants import Endpoints


@allure.id(752783)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@allure.title("[UI] [Онбординг] Проверка подтверждения прощадки на {lang} языке")
@flaky(max_runs=2)
def test_check_onboarding_ui_confirm_place(
    get_authorize_user_with_added_place,
    page,
    lang,
    additional_params,
):
    place, _, _ = get_authorize_user_with_added_place
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.PLACE_ADDED) \
        .open_page() \
        .check_timeline() \
        .check_confirm_place_module(place_info=place)


@allure.id(752786)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.MARKET, Service.GAMES, Service.TAXI])
@allure.title(
    "[UI] [Онбординг] Проверка подключения программы для сервиса {service.name} на {lang} языке"
)
@flaky(max_runs=2)
def test_check_onboarding_ui_connect_program(
    get_authorize_user_with_confirm_place, page, lang, additional_params, service
):
    page.service = service
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.PLACE_CONFIRMED) \
        .open_page() \
        .check_title() \
        .check_timeline() \
        .check_select_program_elements() \
        .connect_to_program()
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.PROGRAMS_CONNECTED) \
        .open_page() \
        .check_title()


@allure.id(752781)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.MARKET, Service.TAXI])
@allure.title(
    "[UI] [Онбординг] Проверка площадки для триального сервиса {service} на {lang} языке"
)
@flaky(max_runs=2)
def test_check_onboarding_ui_place_moderation_trial(
    get_authorize_user_with_program, page, lang, additional_params, service
):
    page.service = service
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.PROGRAMS_CONNECTED) \
        .open_page() \
        .check_title() \
        .check_status_message() \
        .check_program_cards() \
        .check_video_block() \
        .check_monetization_tools()


@allure.id(752791)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.GAMES])
@allure.title(
    "[UI] [Онбординг] Проверка площадки для сервиса {service} на {lang} языке"
)
@flaky(max_runs=2)
def test_check_onboarding_ui_place_moderation(
    get_authorize_user_with_program, page, lang, additional_params, service
):
    page.service = service
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.PROGRAMS_CONNECTED) \
        .open_page() \
        .check_title() \
        .check_status_message() \
        .check_program_cards()


@allure.id(752778)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.MARKET, Service.TAXI])
@allure.title(
    "[UI] [Онбординг] Проверка размещения инструмента для триального сервиса {service} на {lang} языке"
)
@flaky(max_runs=3)
def test_check_onboarding_ui_place_tools_trial(
    get_authorize_user_with_program, page, lang, additional_params, service
):
    page.service = service
    place, api_client = get_authorize_user_with_program
    Assessor(api_client=api_client).set_timeline_state(
        place_id=place.id,
        service_name=page.service.name.lower(),
        timeline_state=TimelineStatus.PLACE_CHECKED.value,
    )
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.PLACE_CHECKED) \
        .open_page() \
        .check_timeline() \
        .check_title() \
        .check_program_cards() \
        .check_video_block() \
        .check_monetization_tools() \
        .place_tools()
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.TOOL_PLACED) \
        .check_timeline() \
        .check_program_cards() \
        .check_video_block() \
        .check_monetization_tools()
    if page.service == Service.MARKET:
        OnboardingPage(page=page, lang=lang, status=TimelineStatus.TOOL_PLACED) \
            .check_target_actions()


@allure.id(752802)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.GAMES])
@allure.title(
    "[UI] [Онбординг] Проверка размещения инструмента для сервиса {service} на {lang} языке"
)
@flaky(max_runs=3)
def test_check_onboarding_ui_place_tools(
    get_authorize_user_with_program, page, lang, additional_params, service
):
    page.service = service
    place, api_client = get_authorize_user_with_program
    Assessor(api_client=api_client).set_timeline_state(
        place_id=place.id,
        service_name=page.service.name.lower(),
        timeline_state=TimelineStatus.CONTRACT_CONCLUDED.value,
    )
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.CONTRACT_CONCLUDED) \
        .open_page() \
        .check_timeline() \
        .check_title() \
        .check_program_cards() \
        .check_monetization_tools()
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.TOOL_PLACED) \
        .place_tools() \
        .check_timeline() \
        .check_program_cards() \
        .check_monetization_tools() \
        .check_target_actions()


@allure.id(752785)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.GAMES])
@allure.title(
    "[UI] [Онбординг] Проверка заполнения анкеты для сервиса {service} на {lang} языке"
)
@flaky(max_runs=2)
def test_check_onboarding_ui_signup_form(
    get_authorize_user_with_program, page, lang, additional_params, service
):
    page.service = service
    place, api_client = get_authorize_user_with_program
    Assessor(api_client=api_client).set_timeline_state(
        place_id=place.id,
        service_name=page.service.name.lower(),
        timeline_state=TimelineStatus.PLACE_CHECKED.value,
    )
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.PLACE_CHECKED) \
        .open_page() \
        .check_timeline() \
        .check_title() \
        .check_subtitle() \
        .check_header_button_text() \
        .check_program_cards() \
        .fill_signup_form(Endpoints.APP_FORM)


@allure.id(752779)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.MARKET])
@allure.title(
    "[UI] [Онбординг] Проверка заполнения анкеты для триального сервиса {service} на {lang} языке"
)
@flaky(max_runs=2)
def test_check_onboarding_ui_signup_form_trial(
    get_authorize_user_with_program, page, lang, additional_params, service
):
    page.service = service
    place, api_client = get_authorize_user_with_program
    Assessor(api_client=api_client).set_timeline_state(
        place_id=place.id,
        service_name=page.service.name.lower(),
        timeline_state=TimelineStatus.AUDI_ACTIONS.value,
    )
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.AUDI_ACTIONS) \
        .open_page() \
        .check_timeline() \
        .check_title() \
        .check_subtitle() \
        .check_header_button_text() \
        .check_video_block() \
        .check_monetization_tools() \
        .check_target_actions() \
        .check_program_cards() \
        .fill_signup_form(Endpoints.APP_FORM)


@allure.id(752790)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.TAXI])
@allure.title(
    "[UI] [Онбординг] Проверка заполнения анкеты для триального сервиса {service} на {lang} языке"
)
@flaky(max_runs=2)
def test_check_onboarding_ui_signup_form_trial_taxi(
    get_authorize_user_with_program, page, lang, additional_params, service
):
    page.service = service
    place, api_client = get_authorize_user_with_program
    Assessor(api_client=api_client).set_timeline_state(
        place_id=place.id,
        service_name=page.service.name.lower(),
        timeline_state=TimelineStatus.TOOL_PLACED.value,
    )
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.TOOL_PLACED) \
        .open_page() \
        .check_timeline() \
        .check_title() \
        .check_subtitle() \
        .check_header_button_text() \
        .check_program_cards() \
        .check_monetization_tools() \
        .fill_signup_form(Endpoints.APP_FORM)


@allure.id(752782)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.MARKET, Service.TAXI])
@allure.title(
    "[UI] [Онбординг] Проверка документов для триальных сервиса {service} на {lang} языке"
)
@flaky(max_runs=2)
def test_check_onboarding_ui_check_documents_trial(
    get_authorize_user_with_program, page, lang, additional_params, service
):
    page.service = service
    place, api_client = get_authorize_user_with_program
    Assessor(api_client=api_client).set_timeline_state(
        place_id=place.id,
        service_name=page.service.name.lower(),
        timeline_state=TimelineStatus.SIGNUP_FORM_FILLED.value,
    )
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.SIGNUP_FORM_FILLED) \
        .open_page() \
        .check_timeline() \
        .check_title() \
        .check_subtitle() \
        .check_program_cards() \
        .check_video_block() \
        .check_monetization_tools()


@allure.id(752788)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.GAMES])
@allure.title(
    "[UI] [Онбординг] Проверка документов для сервиса {service} на {lang} языке"
)
@flaky(max_runs=2)
def test_check_onboarding_ui_check_documents(
    get_authorize_user_with_program, page, lang, additional_params, service
):
    page.service = service
    place, api_client = get_authorize_user_with_program
    Assessor(api_client=api_client).set_timeline_state(
        place_id=place.id,
        service_name=page.service.name.lower(),
        timeline_state=TimelineStatus.SIGNUP_FORM_FILLED.value,
    )
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.SIGNUP_FORM_FILLED) \
        .open_page() \
        .check_timeline() \
        .check_title() \
        .check_subtitle() \
        .check_program_cards()


@allure.id(752784)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.MARKET, Service.TAXI])
@allure.title(
    "[UI] [Онбординг] Проверка заключенного договора триального для сервиса {service} на {lang} языке"
)
@flaky(max_runs=2)
def test_check_onboarding_ui_contract_concluded_trial(
    get_authorize_user_with_program, page, lang, additional_params, service
):
    page.service = service
    place, api_client = get_authorize_user_with_program
    Assessor(api_client=api_client).set_timeline_state(
        place_id=place.id,
        service_name=page.service.name.lower(),
        timeline_state=TimelineStatus.CONTRACT_CONCLUDED.value,
    )
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.CONTRACT_CONCLUDED) \
        .open_page() \
        .check_timeline() \
        .check_title() \
        .check_subtitle() \
        .check_video_block() \
        .check_monetization_tools() \
        .check_target_actions() \
        .check_program_cards()


@allure.id(752780)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.GAMES])
@allure.title(
    "[UI] [Онбординг] Проверка заключенного договора для сервиса {service} на {lang} языке"
)
@flaky(max_runs=2)
def test_check_onboarding_ui_contract_concluded(
    get_authorize_user_with_program, page, lang, additional_params, service
):
    page.service = service
    place, api_client = get_authorize_user_with_program
    Assessor(api_client=api_client).set_timeline_state(
        place_id=place.id,
        service_name=page.service.name.lower(),
        timeline_state=TimelineStatus.AUDI_ACTIONS.value,
    )
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.AUDI_ACTIONS) \
        .open_page() \
        .check_timeline() \
        .check_title() \
        .check_subtitle() \
        .check_program_cards() \
        .check_monetization_tools() \
        .check_target_actions()


@allure.id(752795)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("service", [Service.MARKET])
@allure.title("[UI] [Онбординг] Проверка инструментов Маркета на {lang} языке")
@flaky(max_runs=3)
def test_check_onboarding_market_tools(
    get_authorize_user_with_program, page, lang, additional_params, service
):
    page.service = service
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.PROGRAMS_CONNECTED) \
        .open_page() \
        .check_market_tools(expected_cards_len=3)


@allure.id(752787)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize(
    ("service", "timeline_state"),
    [
        (Service.MARKET, TimelineStatus.REJECTED),
        (Service.GAMES, TimelineStatus.COMPLETE_REJECTED),
    ],
)
@allure.title("[UI] [Онбординг] Проверка отклонения площадки на {lang} языке")
@flaky(max_runs=2)
def test_check_onboarding_rejected_trial(
    get_authorize_user_with_program,
    page,
    lang,
    additional_params,
    service,
    timeline_state,
):
    page.service = service
    place, api_client = get_authorize_user_with_program
    Assessor(api_client=api_client).set_timeline_state(
        place_id=place.id,
        service_name=page.service.name.lower(),
        timeline_state=timeline_state.value,
    )
    OnboardingPage(page=page, lang=lang, status=TimelineStatus.REJECTED) \
        .open_page() \
        .check_title()
