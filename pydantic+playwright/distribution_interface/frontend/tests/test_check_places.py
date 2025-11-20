import allure
import pytest

from common.frontend.pages.places_page import PlacesPage
from flaky import flaky


@pytest.mark.places
@pytest.mark.di_core
@pytest.mark.ui_test
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("[UI] Проверка cтраницы площадок на {lang} языке")
@flaky(max_runs=3)
def test_places_page_ui(
    get_authorize_user_with_confirm_place, page, additional_params, lang
):
    place, _, _ = get_authorize_user_with_confirm_place
    PlacesPage(page=page, lang=lang, place=place) \
        .open_page() \
        .check_elements_with_confirmed_place()


@pytest.mark.places
@pytest.mark.di_core
@pytest.mark.ui_test
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@allure.severity(allure.severity_level.CRITICAL)
@allure.title(
    "[UI] Проверка добавления новой площадки на странице площадок на {lang} языке"
)
@flaky(max_runs=3)
def test_places_page_adding(
    get_authorize_user_with_added_place, page, additional_params, lang
):
    place, _, _ = get_authorize_user_with_added_place
    PlacesPage(page=page, lang=lang, place=place) \
        .open_page() \
        .remove_init_place() \
        .add_new_place() \
        .check_last_added_place() \
        .check_edit_place_name() \
        .check_edit_place_name_cancel()
