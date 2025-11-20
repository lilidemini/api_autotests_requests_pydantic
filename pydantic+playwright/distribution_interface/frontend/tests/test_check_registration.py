import allure
import pytest

from common.frontend.pages.onboarding_page import RegistrationOnboardingPage
from common.services.test_data import Service
from flaky import flaky


@pytest.mark.registration
@pytest.mark.di_core
@pytest.mark.ui_test
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    "service",
    [
        Service.NEW,
        Service.MARKET,
        Service.GAMES,
    ],
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.title(
    "[UI] Проверка формы регистрации для сервиса {service.name} на {lang} языке"
)
@flaky(max_runs=3)
def test_check_registration_ui_form(
    get_empty_user,
    page,
    service,
    lang,
):
    RegistrationOnboardingPage(page=page, lang=lang) \
        .open_page() \
        .check_all_elements()


@pytest.mark.registration
@pytest.mark.di_core
@pytest.mark.ui_test
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    "service",
    [
        Service.NEW,
        Service.MARKET,
        Service.GAMES,
    ],
)
@flaky(max_runs=3)
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("[UI] Проверка регистрации для сервиса {service.name} на {lang} языке")
def test_check_ui_registration(
    get_empty_user,
    page,
    service,
    lang,
):
    RegistrationOnboardingPage(page=page, lang=lang) \
        .open_page(). \
        register_place()
