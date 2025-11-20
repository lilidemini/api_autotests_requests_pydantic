from http import HTTPStatus

import allure
import pytest

from common.core.redirects.helpers import Redirects
from common.services.test_data import Service


@allure.id(17594)
@allure.title("Редирект на промо при переходе без УЗ на - {endpoint}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("endpoint", "status_code"),
    [
        ("/v2/", HTTPStatus.OK),
        ("/", HTTPStatus.OK),
        ("/testUnknown", HTTPStatus.NOT_FOUND),
        ("/create/partner/travel", HTTPStatus.NOT_FOUND),
    ],
)
def test_check_redirect_to_promo_for_user_without_id(
    get_pure_api_client, endpoint, status_code
):
    api_client = get_pure_api_client
    redirects = Redirects(api_client=api_client)
    redirects.open_page(endpoint=endpoint, status_code=status_code)
    redirects.check_redirect_to_promo()


@allure.id(17589)
@allure.title("Редирект на Я.ID при переходе без УЗ на - {endpoint}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "endpoint",
    [
        "/v2/dashboard2/?clid=12345",
        "/v2/onboarding/",
        "/v2/create/partner/new/",
        "/v2/create/partner/travel/",
    ],
)
def test_check_redirect_to_ya_id_for_user_without_id(get_pure_api_client, endpoint):
    api_client = get_pure_api_client
    redirects = Redirects(api_client=api_client)
    redirects.open_page(endpoint=endpoint)
    redirects.check_redirect_to_ya_id(endpoint=endpoint)


@allure.id(17593)
@allure.title("Редирект на промо при переходе с УЗ not_in_di на - {endpoint}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("endpoint", "status_code"),
    [
        ("/v2/dashboard", HTTPStatus.OK),
        ("/v2/onboarding", HTTPStatus.OK),
        ("/asdfsadgsadgdsag", HTTPStatus.NOT_FOUND),
        ("/v2/registration", HTTPStatus.OK),
        ("/", HTTPStatus.OK),
        ("/v2", HTTPStatus.OK),
        ("/create/partner/new", HTTPStatus.NOT_FOUND),
    ],
)
def test_check_redirect_to_promo_for_user_not_in_di(
    get_client_with_new_user, endpoint, status_code
):
    api_client, _ = get_client_with_new_user
    redirects = Redirects(api_client=api_client)
    redirects.open_page(endpoint=endpoint, status_code=status_code)
    redirects.check_redirect_to_promo()


@allure.id(17591)
@allure.title(
    "Редирект на страницу регистрации при переходе с УЗ not_in_di на - {endpoint}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    "endpoint",
    [
        "/v2/create/partner/new",
        "/v2/create/partner/travel",
        "/v2/create/partner/market",
    ],
)
def test_check_redirect_to_register_page_for_user_not_in_di(
    get_client_with_new_user, endpoint
):
    api_client, _ = get_client_with_new_user
    redirects = Redirects(api_client=api_client)
    redirects.open_page(endpoint=endpoint)
    redirects.check_redirect_to_register_page()


@allure.id(17592)
@allure.title(
    "Редирект на страницу регистрации при переходе с УЗ с multistate = 4 на - {endpoint}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    "endpoint",
    [
        "/",
        "/v2/",
        "/v2/create/partner/new",
        "/v2/create/partner/travel?clid=12345",
        "/v2/dashboard2?ref=yandex-all",
    ],
)
def test_check_redirect_to_register_page_for_user_with_m_4(
    get_client_with_new_user, endpoint
):
    api_client, _ = get_client_with_new_user
    redirects = Redirects(api_client=api_client)
    redirects.open_page(endpoint="/v2/create/partner/market")
    redirects.open_page(endpoint=endpoint)
    redirects.check_redirect_to_register_page()


@allure.id(17595)
@allure.title(
    "Редирект на страницу регистрации при переходе с УЗ с multistate = 16 на - {endpoint}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    "endpoint",
    [
        "/",
        "/v2/",
        "/v2/create/partner/new",
        "/v2/create/partner/travel?clid=12345",
        "/v2/dashboard2?ref=yandex-all",
    ],
)
def test_check_redirect_to_register_page_for_user_with_m_16(
    get_client_with_new_user, endpoint
):
    api_client, _ = get_client_with_new_user
    redirects = Redirects(api_client=api_client)
    redirects.open_page(endpoint="/v2/create/partner/games/", allow_redirects=False)
    redirects.open_page(endpoint=endpoint)
    redirects.check_redirect_to_register_page()


@allure.id(17598)
@allure.title("Редирект на страницу поддержки при переходе ПДД юзером на - {endpoint}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "endpoint",
    ["/v2/", "/?ref=hello", "/", "/v2/create/partner/travel", "/v2/onboarding"],
)
@pytest.mark.parametrize("secret_user", ["pdd"])
def test_check_redirect_to_support_page_for_pdd_user(
    get_client_with_secret_user, endpoint, secret_user
):
    api_client, _ = get_client_with_secret_user
    redirects = Redirects(api_client=api_client)
    redirects.open_page(endpoint=endpoint)
    redirects.check_redirect_to_support_page()


@allure.id(17596)
@allure.title("Редирект на страницу онбординга при переходе на дашборд - {endpoint}")
@pytest.mark.smoke
@pytest.mark.parametrize("endpoint", ["/v2/dashboard2/?ref=1324", "/v2/dashboard2/"])
@pytest.mark.parametrize("additional_params", [dict()])
def test_check_redirect_from_dashboards_to_onboarding(
    get_registered_user, endpoint, additional_params
):
    api_client, _ = get_registered_user
    redirects = Redirects(api_client=api_client)
    redirects.open_page(endpoint=endpoint, allow_redirects=False)
    redirects.check_redirect_to_onboarding_page()


@allure.id(17599)
@allure.title(
    "Редирект на страницу приглашалочного пути not_in_di user на - {endpoint}"
)
@pytest.mark.smoke
@pytest.mark.parametrize("endpoint", ["/v2/open/31KLL6gldZLGptPYrTuE7bq7pvBfl6Wl/"])
def test_check_redirect_from_dashboards_to_referral_path(
    get_client_with_new_user, endpoint
):
    api_client, _ = get_client_with_new_user
    redirects = Redirects(api_client=api_client)
    redirects.open_page(endpoint=endpoint)
    redirects.check_redirect_to_referral_page()


@allure.id(17597)
@allure.title("Получение ошибки 403 при переходе к запрещенному ресурсу - {endpoint}")
@pytest.mark.smoke
@pytest.mark.parametrize("endpoint", ["/v2/dashboard", "/v2/users/", "/v2/assessors"])
@pytest.mark.parametrize("additional_params", [dict()])
def test_check_error_redirect(get_registered_user, endpoint, additional_params):
    api_client, _ = get_registered_user
    redirects = Redirects(api_client=api_client)
    redirects.open_page(endpoint=endpoint, status_code=HTTPStatus.FORBIDDEN)


@allure.id(17590)
@allure.title(
    "Получение ошибки 404 при переходе к несуществующему ресурсу - {endpoint}"
)
@pytest.mark.smoke
@pytest.mark.parametrize("endpoint", ["/v2/dashboar", "/v2/userok/", "/v3/future_time"])
@pytest.mark.parametrize("additional_params", [dict()])
def test_check_not_found_redirect(get_registered_user, endpoint, additional_params):
    api_client, _ = get_registered_user
    redirects = Redirects(api_client=api_client)
    redirects.open_page(endpoint=endpoint, status_code=HTTPStatus.NOT_FOUND)


@allure.id(861833)
@allure.title("Проверка редиректа с контрактов на финансы для партнера оффертника")
@pytest.mark.smoke
@pytest.mark.parametrize("endpoint", ["/v2/service-contracts"])
@pytest.mark.parametrize(
    "services", [[Service.MARKET, Service.TRAVEL, Service.GAMES]], scope="session"
)
def test_check_finance_redirect_for_offer_partner(
    get_partner_with_active_contracts, services, endpoint
):
    api_client = get_partner_with_active_contracts
    redirects = Redirects(api_client=api_client)
    redirects.open_page(endpoint=endpoint)
    redirects.check_redirect_to_finance_page()
