import allure
import pytest

from common.common.base_enums import FormType
from common.onboarding.promo.helpers import PromoInfo
from common.places.helpers import Places
from common.places.models import PlaceStatusEnum
from common.programs.helpers import Programs
from common.registration.models import (
    ServiceSelfBranch,
    TypePlace,
)
from common.services.test_data import Service


@allure.id(163896)
@allure.title("Проверка отсутствия блока допродажи для сервиса {services} - {lang}")
@pytest.mark.smoke
@pytest.mark.parametrize("services", [[Service.MARKET_FOR_RETAILERS]])
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("promo_service", [Service.MARKET_FOR_STORES])
@pytest.mark.parametrize("form_type_id", [FormType.LEGAL_ENTITY])
def test_check_invisible_promo_block_for_special_services(
    get_dev_client,
    services,
    lang,
    get_user_for_check_promo,
    promo_service,
    form_type_id,
):
    login = get_user_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    promo_block = promo_info.get_promo_info()
    promo_info.check_empty_promo_block(structure=promo_block)


@allure.id(163889)
@allure.title(
    "Проверка отсутствия блока допродажи для такси при типе {form_type_id.name} - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "form_type_id"),
    [
        ([Service.MARKET, Service.TRAVEL], FormType.INDIVIDUAL),
        (
            [Service.MARKET, Service.TRAVEL],
            FormType.SELF_EMPLOYED,
        ),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("promo_service", [Service.TAXI])
def test_check_invisible_promo_block_for_taxi(
    get_dev_client,
    services,
    form_type_id,
    lang,
    get_user_for_check_promo,
    promo_service,
):
    login = get_user_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    promo_info.check_invisible_promo_block(invisible_service=promo_service)


@allure.id(163890)
@allure.title(
    "Проверка отсутствия блока допродажи для путешествий при сервисах {services} - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "form_type_id"),
    [
        ([Service.DESKTOP], FormType.INDIVIDUAL),
        (
            [Service.BUSINESS],
            FormType.LEGAL_ENTITY,
        ),
        (
            [Service.ADAPTER],
            FormType.LEGAL_ENTITY,
        ),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("promo_service", [Service.TRAVEL])
def test_check_invisible_promo_block_for_travel(
    get_dev_client,
    services,
    form_type_id,
    lang,
    get_user_for_check_promo,
    promo_service,
):
    login = get_user_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    promo_info.check_invisible_promo_block(invisible_service=promo_service)


@allure.id(163884)
@allure.title(
    "Проверка отсутствия блока допродажи для МДМ при сервисах {services} - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "form_type_id"),
    [
        ([Service.TAXI], FormType.LEGAL_ENTITY),
        (
            [Service.BUSINESS],
            FormType.LEGAL_ENTITY,
        ),
        (
            [Service.PREMIUM_360],
            FormType.LEGAL_ENTITY,
        ),
        (
            [Service.MARKET_B2B],
            FormType.LEGAL_ENTITY,
        ),
        (
            [Service.DESKTOP],
            FormType.INDIVIDUAL,
        ),
        ([Service.ADAPTER], FormType.LEGAL_ENTITY),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("promo_service", [Service.MARKET_FOR_STORES])
def test_check_invisible_promo_block_for_mdm(
    get_dev_client,
    services,
    form_type_id,
    lang,
    get_user_for_check_promo,
    promo_service,
):
    login = get_user_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    promo_info.check_invisible_promo_block(invisible_service=promo_service)


@allure.id(163900)
@allure.title(
    "Проверка отсутствия блока допродажи для ЯБро для организаций при типе {form_type_id.name} - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "form_type_id"),
    [
        ([Service.MARKET, Service.TRAVEL], FormType.INDIVIDUAL),
        (
            [Service.MARKET, Service.MARKET_B2B],
            FormType.SELF_EMPLOYED,
        ),
        (
            [Service.MARKET, Service.MARKET_FOR_STORES],
            FormType.LEGAL_ENTITY,
        ),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("promo_service", [Service.CORP_BROWSER])
def test_check_invisible_promo_block_for_corp_browser(
    get_dev_client,
    services,
    form_type_id,
    lang,
    get_user_for_check_promo,
    promo_service,
):
    login = get_user_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    promo_info.check_invisible_promo_block(invisible_service=promo_service)


@allure.id(163882)
@allure.title(
    "Проверка наличия блока допродажи для такси для сервиса {services} - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "form_type_id"),
    [
        ([Service.MARKET, Service.TRAVEL], FormType.LEGAL_ENTITY),
        ([Service.MARKET_FOR_STORES], FormType.LEGAL_ENTITY),
        ([Service.MAIL360], FormType.LEGAL_ENTITY),
        ([Service.PREMIUM_360], FormType.LEGAL_ENTITY),
        ([Service.BUSINESS], FormType.LEGAL_ENTITY),
        ([Service.GAMES], FormType.LEGAL_ENTITY),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("promo_service", [Service.TAXI])
def test_check_visible_promo_block_for_taxi(
    get_dev_client,
    services,
    form_type_id,
    lang,
    get_user_for_check_promo,
    promo_service,
):
    login = get_user_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    promo_info.check_visible_promo_block(visible_service=promo_service)


@allure.id(163895)
@allure.title(
    "Проверка наличия блока допродажи для МДМ для сервиса {services} - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "form_type_id"),
    [
        ([Service.MARKET], FormType.LEGAL_ENTITY),
        ([Service.MARKET, Service.MARKET_B2B], FormType.SELF_EMPLOYED),
        (
            [Service.MARKET, Service.TRAVEL],
            FormType.INDIVIDUAL,
        ),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("promo_service", [Service.MARKET_FOR_STORES])
def test_check_visible_promo_block_for_mdm(
    get_dev_client,
    services,
    form_type_id,
    lang,
    get_user_for_check_promo,
    promo_service,
):
    login = get_user_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    promo_info.check_visible_promo_block(visible_service=promo_service)


@allure.id(163901)
@allure.title(
    "Проверка наличия блока допродажи для Путешествий для сервиса {services} - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "form_type_id"),
    [
        ([Service.MARKET, Service.MARKET_FOR_STORES], FormType.LEGAL_ENTITY),
        ([Service.MARKET, Service.MARKET_B2B], FormType.SELF_EMPLOYED),
        (
            [Service.MARKET_B2B],
            FormType.INDIVIDUAL,
        ),
        (
            [Service.GAMES],
            FormType.LEGAL_ENTITY,
        ),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("promo_service", [Service.TRAVEL])
def test_check_visible_promo_block_for_travel(
    get_dev_client,
    services,
    form_type_id,
    lang,
    get_user_for_check_promo,
    promo_service,
):
    login = get_user_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    promo_info.check_visible_promo_block(visible_service=promo_service)


@allure.id(163893)
@allure.title(
    "Проверка наличия блока допродажи для ЯБро для организаций для сервиса {services} - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "form_type_id"),
    [
        ([Service.MAIL360], FormType.LEGAL_ENTITY),
        ([Service.DESKTOP], FormType.LEGAL_ENTITY),
        ([Service.DESKTOP], FormType.INDIVIDUAL),
        ([Service.BUSINESS], FormType.LEGAL_ENTITY),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("promo_service", [Service.CORP_BROWSER])
def test_check_visible_promo_block_for_corp_browser(
    get_dev_client,
    services,
    form_type_id,
    lang,
    get_user_for_check_promo,
    promo_service,
):
    login = get_user_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    promo_info.check_visible_promo_block(visible_service=promo_service)


@allure.id(163891)
@allure.title(
    "Проверка наличия блока допродажи для Путешествий для сервиса {services} с расторжением - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "form_type_id"),
    [
        ([Service.MARKET], FormType.LEGAL_ENTITY),
        ([Service.MARKET, Service.MARKET_B2B], FormType.SELF_EMPLOYED),
        (
            [Service.MARKET_B2B],
            FormType.INDIVIDUAL,
        ),
        (
            [Service.GAMES],
            FormType.LEGAL_ENTITY,
        ),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("promo_service", [Service.TRAVEL])
def test_check_visible_promo_block_for_travel_with_terminated_contract(
    get_dev_client,
    services,
    form_type_id,
    lang,
    get_user_with_terminated_contract_for_check_promo,
    promo_service,
):
    login = get_user_with_terminated_contract_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    promo_info.check_visible_promo_block(visible_service=promo_service)


@allure.id(163908)
@allure.title(
    "Проверка наличия блока допродажи для МДМ для сервиса {services} с расторжением - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "form_type_id"),
    [
        ([Service.MARKET], FormType.LEGAL_ENTITY),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("promo_service", [Service.MARKET_FOR_STORES])
def test_check_visible_promo_block_for_mdm_with_terminated_contract(
    get_dev_client,
    services,
    form_type_id,
    lang,
    get_user_with_terminated_contract_for_check_promo,
    promo_service,
):
    login = get_user_with_terminated_contract_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    promo_info.check_visible_promo_block(visible_service=promo_service)


@allure.id(163888)
@pytest.mark.xfail(reason="defect DI-7916")
@allure.title(
    "Проверка отсутствия блока допродажи для Ябро для организаций для сервиса {services} с расторжением - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "form_type_id"),
    [
        ([Service.MAIL360], FormType.LEGAL_ENTITY),
        ([Service.DESKTOP], FormType.LEGAL_ENTITY),
        ([Service.DESKTOP], FormType.INDIVIDUAL),
        ([Service.BUSINESS], FormType.LEGAL_ENTITY),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize("promo_service", [Service.CORP_BROWSER])
def test_check_invisible_promo_block_for_corp_browser_with_terminated_contract(
    get_dev_client,
    services,
    form_type_id,
    lang,
    get_user_with_terminated_contract_for_check_promo,
    promo_service,
):
    login = get_user_with_terminated_contract_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    promo_info.check_invisible_promo_block(invisible_service=promo_service)


@allure.id(163886)
@allure.title("Проверка порядка появления {services} - {lang}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    ("services", "form_type_id", "priority", "promo_service"),
    [
        (
            [Service.MARKET_FOR_STORES],
            FormType.LEGAL_ENTITY,
            [Service.MARKET, Service.TAXI],
            Service.MARKET,
        ),
        (
            [Service.MARKET],
            FormType.LEGAL_ENTITY,
            [Service.MARKET_FOR_STORES, Service.TRAVEL, Service.TAXI],
            Service.MARKET_FOR_STORES,
        ),
    ],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_check_service_priority(
    get_dev_client,
    services,
    form_type_id,
    lang,
    get_user_for_check_promo,
    promo_service,
    priority,
):
    login = get_user_for_check_promo
    promo_info = PromoInfo(api_client=get_dev_client, fake_login=login, lang=lang)
    for service in priority:
        promo_block = promo_info.get_promo_info()
        promo_info.check_promo_block(
            promo_service=service, actual_structure=promo_block
        )
        promo_info.move_to_next_promo(current_promo_block=promo_block.data[0].id)


@allure.id(163907)
@allure.title(
    "Проверка появления и подключения промо блока Маркета, после отклонения всех площадок - {lang}"
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    "additional_params",
    [dict(referrer=ServiceSelfBranch.PREMIUM_360.value, type_place=TypePlace.BANKS)],
)
@pytest.mark.parametrize("lang", ["ru", "en"])
def test_check_market_promo_while_all_rejected(
    get_registered_user, lang, additional_params
):
    api_client, user = get_registered_user
    places = Places(api_client=api_client, fake_login=user.login)
    programs = Programs(api_client=api_client, fake_login=user.login)
    places.confirm_place()
    places.check_all_programs_in_status(status=PlaceStatusEnum.REJECTED)
    with allure.step(f"Проверка наличия баннера маркета на {lang} языке"):
        promo_info = PromoInfo(
            api_client=api_client,
            fake_login=user.login,
            lang=lang,
        )
        promo_block = promo_info.get_promo_info()
        promo_info.check_promo_block(
            promo_service=Service.MARKET, actual_structure=promo_block
        )
    place_id = places.get_empty_places_info()[0].id
    programs.connect_to_programs(services=[Service.MARKET], place_id=place_id)
    with allure.step(
        f"Проверка отсутствия баннера маркета на {lang} языке после подачи сервиса"
    ):
        promo_info = PromoInfo(
            api_client=api_client,
            fake_login=user.login,
            lang=lang,
        )
        promo_info.check_invisible_promo_block(invisible_service=Service.MARKET)
