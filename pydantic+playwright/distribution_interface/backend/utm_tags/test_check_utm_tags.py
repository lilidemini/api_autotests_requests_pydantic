import allure
import pytest

from common.common.utills import generate_random_string
from common.registration.helpers import Registration
from common.registration.models import ServiceSelfBranch
from common.utm_tags.helpers import UtmTags
from common.utm_tags.test_data import UtmTag


@allure.id(818186)
@allure.title("Проверка заполнения utm_service для ветки {branch.name}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "branch",
    ServiceSelfBranch.get_actual_services(),
)
def test_utm_service(get_client_with_new_user, branch):
    api_client, user = get_client_with_new_user
    Registration(api_client=api_client).open_start_partner_form(referrer=branch.value)
    utm_tags = UtmTags(fake_login=user.login)
    utm_tags.check_service_tag(branch=branch)
    utm_tags.check_empty_tags(utm_tags=UtmTag.get_custom_tags())


@allure.id(818185)
@allure.title("Проверка заполнения меток для ветки {branch.name}")
@pytest.mark.smoke
@pytest.mark.parametrize(
    "branch",
    ServiceSelfBranch.get_actual_services(),
)
def test_utm_tags(get_client_with_new_user, branch):
    api_client, user = get_client_with_new_user
    utm_tags = UtmTags(fake_login=user.login)
    generated_utm_tags = utm_tags.generate_tags()
    Registration(api_client=api_client).open_start_partner_form(
        referrer=branch.value,
        utm_tags=generated_utm_tags,
    )
    utm_tags.check_tags(utm_tags=generated_utm_tags)


@allure.id(818188)
@allure.title(
    "Проверка, что utm_service не перезаписывается, при получении кастомного значения"
)
@pytest.mark.smoke
@pytest.mark.parametrize("branch", [ServiceSelfBranch.NEW])
def test_utm_service_overwrite(get_client_with_new_user, branch):
    api_client, user = get_client_with_new_user
    Registration(api_client=api_client).open_start_partner_form(
        referrer=branch.value,
        utm_tags={UtmTag.SERVICE.value: generate_random_string()},
    )
    UtmTags(fake_login=user.login).check_service_tag(branch=branch)


@allure.id(818187)
@allure.title("Проверка обрезания лишних меток")
@pytest.mark.smoke
@pytest.mark.parametrize("branch", [ServiceSelfBranch.MARKET])
def test_extra_utm_tags_remove(get_client_with_new_user, branch):
    api_client, user = get_client_with_new_user
    utm_tags = UtmTags(fake_login=user.login)
    generated_utm_tags = utm_tags.generate_tags()
    Registration(api_client=api_client).open_start_partner_form(
        referrer=branch.value,
        utm_tags=generated_utm_tags | utm_tags.generate_extra_tags(),
    )
    utm_tags.check_service_tag(branch=branch)
    utm_tags.check_tags(utm_tags=generated_utm_tags)


@allure.id(818189)
@allure.title("Проверка обрезания лишних меток (передаются только они)")
@pytest.mark.smoke
@pytest.mark.parametrize("branch", [ServiceSelfBranch.MARKET])
def test_only_extra_utm_tags_remove(get_client_with_new_user, branch):
    api_client, user = get_client_with_new_user
    utm_tags = UtmTags(fake_login=user.login)
    Registration(api_client=api_client).open_start_partner_form(
        referrer=branch.value,
        utm_tags=utm_tags.generate_extra_tags(),
    )
    utm_tags.check_service_tag(branch=branch)
    utm_tags.check_empty_tags(utm_tags=UtmTag.get_custom_tags())
