import allure
import pytest

from common.services.test_data import Service
from partner_bloggers.frontend.pages.registration_page import PartnerBloggersRegistrationPage


@pytest.mark.parametrize("service", [Service.NEW, Service.CPA])
@allure.id(852163)
@allure.title("[Регистрация] Проверка формы регистрации для сервиса {service.name}")
def test_registration_page_ui(get_empty_user, page, service):
    PartnerBloggersRegistrationPage(page=page) \
        .open_page() \
        .check_all_elements()


@pytest.mark.parametrize("service", [Service.NEW, Service.CPA])
@allure.id(852164)
@allure.title("[Регистрация] Проверка регистрации для сервиса {service.name}")
def test_check_registration(get_empty_user, page, service):
    PartnerBloggersRegistrationPage(page=page) \
        .open_page() \
        .check_place_registration()
