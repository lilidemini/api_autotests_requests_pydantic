import allure
import pytest

from common.frontend.pages.places_page import PlacesPage
from common.registration.models import TypePlace
from partner_bloggers.frontend.pages.places_page import PartnerBloggersPlacesPage


@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.TELEGRAM)])
@allure.id(850254)
@allure.title("[Площадки] Проверка cтраницы площадок")
def test_places_page_ui(
    get_authorize_user_with_added_place, page, additional_params
):
    place, _, _ = get_authorize_user_with_added_place
    PlacesPage(page=page, place=place) \
        .open_page() \
        .check_elements_with_added_place()


@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.TELEGRAM)])
@allure.id(850256)
@allure.title("[Площадки] Добавление новой площадки")
def test_place_adding(
    get_authorize_user_with_added_place, page, additional_params
):
    place, _, _ = get_authorize_user_with_added_place
    PartnerBloggersPlacesPage(page=page, place=place, **additional_params) \
        .open_page() \
        .add_new_place() \
        .add_new_place(default_name=True)


@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.VK_GROUP)])
@allure.id(850253)
@allure.title("[Площадки] Удаление площадки")
def test_place_deleting(
    get_authorize_user_with_added_place, page, additional_params
):
    place, _, _ = get_authorize_user_with_added_place
    PlacesPage(page=page, place=place) \
        .open_page() \
        .remove_init_place()


@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.VK_GROUP)])
@allure.id(850255)
@allure.title("[Площадки] Редактирование названия площадки")
def test_place_editing(
    get_authorize_user_with_added_place, page, additional_params
):
    place, _, _ = get_authorize_user_with_added_place
    PlacesPage(page=page, place=place) \
        .open_page() \
        .check_edit_place_name() \
        .check_edit_place_name_cancel()


@pytest.mark.parametrize("additional_params", [dict(type_place=TypePlace.VK_GROUP)])
@allure.id(850252)
@allure.title("[Площадки] Скрытие площадки")
def test_places_hidden(
    get_pb_user_with_di_confirmed_place, page, additional_params
):
    place, _, _ = get_pb_user_with_di_confirmed_place
    PlacesPage(page=page, place=place) \
        .open_page() \
        .check_place_hiding()
