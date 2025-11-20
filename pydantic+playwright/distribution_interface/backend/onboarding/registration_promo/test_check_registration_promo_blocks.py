import allure
import pytest

from common.common.base_enums import FormType
from common.onboarding.promo.helpers import PromoInfo
from common.onboarding.registration_promo.test_data import get_registration_promo_info
from common.registration.helpers import Registration
from common.registration.models import ServiceSelfBranch
from common.services.test_data import Service
from config import conf


@allure.id(163883)
@pytest.mark.skip(reason="Временно отключили функционал допродажи по веткам")
@allure.title("Проверка отсутствия баннера блока для ветки {branch} - {lang}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "branch",
    [
        ServiceSelfBranch.NEW,
        ServiceSelfBranch.MARKET_FOR_RETAILERS,
    ],
)
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_check_empty_registration_promo_block(
    get_registered_user, branch, lang, additional_params
):
    api_client, user = get_registered_user
    Registration(api_client=api_client).open_start_partner_form(referrer=branch.value)
    promo_info = PromoInfo(
        api_client=api_client,
        fake_login=user.login,
        lang=lang,
        get_promo_function=get_registration_promo_info,
    )
    promo_block = promo_info.get_promo_info()
    promo_info.check_empty_promo_block(structure=promo_block)


@allure.id(163885)
@pytest.mark.skip(reason="Временно отключили функционал допродажи по веткам")
@allure.title("Проверка присутствия баннера после прохода по ветке {branch} - {lang}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "branch",
    ServiceSelfBranch.get_services_with_self_branch(),
)
@pytest.mark.parametrize("additional_params", [dict()])
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_check_visible_registration_promo_block(
    get_registered_user, branch, lang, additional_params
):
    api_client, user = get_registered_user
    Registration(api_client=api_client).open_start_partner_form(referrer=branch.value)
    promo_info = PromoInfo(
        api_client=api_client,
        fake_login=user.login,
        lang=lang,
        get_promo_function=get_registration_promo_info,
    )
    promo_info.check_visible_promo_block(visible_service=Service[branch.name])


@allure.id(163881)
@pytest.mark.skip(reason="Временно отключили функционал допродажи по веткам")
@allure.title(
    "Проверка отсутствия баннера на ранее подключенный сервис по ветке {branch} - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    "branch",
    ServiceSelfBranch.get_services_with_self_branch(),
)
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_check_invisible_registration_promo_block_for_already_added_service(
    get_user_with_service, get_dev_client, branch, lang
):
    login, api_client = get_user_with_service, get_dev_client
    Registration(
        api_client=api_client, fake_login=login
    ).open_backend_start_partner_form(referrer=branch.value)
    promo_info = PromoInfo(
        api_client=api_client,
        fake_login=login,
        lang=lang,
        get_promo_function=get_registration_promo_info,
    )
    promo_block = promo_info.get_promo_info()
    promo_info.check_promo_block_not_displayed(
        promo_service=Service[branch.name], actual_structure=promo_block
    )


@allure.id(163892)
@pytest.mark.skip(reason="Временно отключили функционал допродажи по веткам")
@allure.title(
    "Проверка возможности повторного показа регистрационного баннера по ветке {branch} - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    "branch",
    [
        ServiceSelfBranch.GAMES,
        ServiceSelfBranch.TRAVEL,
    ],
)
@pytest.mark.parametrize(
    "additional_params", [dict(referrer=ServiceSelfBranch.MARKET.value)]
)
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_check_repeated_registration_promo_block(
    get_registered_user, branch, lang, additional_params
):
    api_client, user = get_registered_user
    Registration(api_client=api_client).open_start_partner_form(referrer=branch.value)
    promo_info = PromoInfo(
        api_client=api_client,
        fake_login=user.login,
        lang=lang,
        get_promo_function=get_registration_promo_info,
    )
    promo_info.check_visible_promo_block(visible_service=Service[branch.name])
    promo_block = promo_info.get_promo_info()
    promo_info.move_to_next_promo(current_promo_block=promo_block.data[0].id)
    api_client.base_url = conf.base_url
    Registration(api_client=api_client).open_start_partner_form(referrer=branch.value)
    api_client.base_url = conf.backend_url
    promo_info.check_visible_promo_block(visible_service=Service[branch.name])


@allure.id(163902)
@pytest.mark.skip(reason="Временно отключили функционал допродажи по веткам")
@allure.title(
    "Проверка отсутствия баннера для неподходящего типа клиентов c сервисом {promo_branch} и типом {form_type_id}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("promo_branch", "form_type_id"),
    [
        (ServiceSelfBranch.TAXI, FormType.INDIVIDUAL),
        (ServiceSelfBranch.GAMES, FormType.SELF_EMPLOYED),
        (ServiceSelfBranch.PREMIUM_360, FormType.INDIVIDUAL),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_check_invisible_registration_promo_block_for_non_legal_entity_services(
    get_user_with_specific_form_type, get_dev_client, promo_branch, lang, form_type_id
):
    login, api_client = get_user_with_specific_form_type, get_dev_client
    Registration(
        api_client=api_client, fake_login=login
    ).open_backend_start_partner_form(referrer=promo_branch.value)
    promo_info = PromoInfo(
        api_client=api_client,
        fake_login=login,
        lang=lang,
        get_promo_function=get_registration_promo_info,
    )
    promo_block = promo_info.get_promo_info()
    promo_info.check_promo_block_not_displayed(
        promo_service=Service[promo_branch.name], actual_structure=promo_block
    )
