import allure
import pytest

from common.registration.models import TypePlace
from partner_bloggers.frontend.pages.onboarding_page import PartnerBloggersOnboardingPage


@pytest.mark.parametrize(
    "additional_params",
    [
        dict(type_place=TypePlace.TELEGRAM),
        dict(type_place=TypePlace.RUTUBE_CHANNEL),
        dict(type_place=TypePlace.YOUTUBE),
        dict(type_place=TypePlace.VK_GROUP),
    ],
)
@allure.id(854031)
@allure.title(
    "[Онбординг] Проверка подтверждения площадки с типом {additional_params[type_place]}"
)
def test_check_onboarding_ui_confirm_place(
    get_authorize_user_with_added_place, page, additional_params
):
    place, _, _ = get_authorize_user_with_added_place
    PartnerBloggersOnboardingPage(page=page) \
        .open_page() \
        .check_confirm_place_module(place)


@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.TELEGRAM)])
@allure.id(854033)
@allure.title("[Онбординг] Проверка площадки на модерации")
def test_check_onboarding_ui_place_on_moderation(
    get_authorize_user_with_confirmed_place, page, additional_params
):
    place, _, _ = get_authorize_user_with_confirmed_place
    PartnerBloggersOnboardingPage(page=page) \
        .open_page() \
        .check_place_on_moderation_form(place)


@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.TELEGRAM)])
@allure.id(854032)
@allure.title("[Онбординг] Проверка отсутствия площадки")
def test_check_onboarding_ui_no_place(
    get_authorized_user_without_place, page, additional_params
):
    PartnerBloggersOnboardingPage(page=page) \
        .open_page() \
        .check_no_place_form()


@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.VK_GROUP)])
@allure.id(854034)
@allure.title("[Онбординг] Проверка выбора сценария поста")
def test_check_onboarding_ui_select_scenario(
    get_authorize_user_with_approved_place, page, additional_params
):
    place, _, _ = get_authorize_user_with_approved_place
    PartnerBloggersOnboardingPage(page=page) \
        .open_page() \
        .check_select_post_scenario_module(place)
