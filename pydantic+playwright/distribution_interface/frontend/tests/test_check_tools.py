import allure
import pytest

from common.assessor.enums import StTransition
from common.places.helpers import Places
from common.services.test_data import Service
from flaky import flaky

from distribution_interface.frontend.pages.tools_page import ToolsPage


@allure.id(858053)
@allure.title("[UI] Проверка инструмента Ссылки от Яндекс Маркета на {lang} языке")
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize(("services", "program"), [(Service.MARKET, "market_program")])
@flaky(max_runs=2)
def test_market_link_widget_ui(
    get_user_with_empty_app_form, page, additional_params, lang, services, program
):
    user, api_client = get_user_with_empty_app_form
    place = Places(api_client=api_client, fake_login=user).get_place_by_program(
        program=program, status_slug=StTransition.ACCEPTED
    )
    ToolsPage(page=page, lang=lang) \
        .open_page() \
        .get_ord_token(place.link) \
        .fill_ord_widget() \
        .check_link_creation(place.link)


@allure.id(817923)
@allure.title("[UI] Проверка инструмента Генератор ссылки на установку приложения Яндекс Go на {lang} языке")
@pytest.mark.xfail(reason="Функционал временно отключен со стороны Яндекс GO", strict=True)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(("additional_params", "services"), [(dict(), Service.TAXI)])
@flaky(max_runs=2)
def test_check_taxi_tools(
    get_user_with_empty_app_form, additional_params, services, lang, page
):
    user, _ = get_user_with_empty_app_form
    ToolsPage(page=page, lang=lang, fake_login=user) \
        .open_page() \
        .check_taxi_links_widget()
