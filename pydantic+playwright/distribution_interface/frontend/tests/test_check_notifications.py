import allure
import pytest

from common.admin.notifications.constants import NotificationType
from common.admin.notifications.helpers import Notifications
from common.admin.notifications.test_data import NotificationsTestData
from common.contract.test_data import ContractsStatus
from common.frontend.pages.onboarding_page import OnboardingPage
from common.services.test_data import Service
from flaky import flaky

from distribution_interface.frontend.pages.contracts_page import ContractsPage
from distribution_interface.frontend.pages.statistics_page import StatisticsPage


@allure.id(829105)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("service", "status"), [(Service.MARKET, ContractsStatus.ACTIVE)],
)
@allure.title("[UI] [Уведомления] Проверка отображения промо уведомлений")
@flaky(max_runs=2)
def test_check_promo_notifications(
    get_user_with_contract,
    get_admin_client,
    page,
    lang,
    service,
    status,
):
    user, api_client = get_user_with_contract
    Notifications(api_client=api_client, fake_login=user).switch_read(notification_type=NotificationType.PROMO)
    expected_notification = Notifications(api_client=get_admin_client).create_notification(
        logins=[user], notification_type=NotificationType.PROMO
    )
    OnboardingPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_promo_notification(expected_notification=expected_notification)
    StatisticsPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_promo_notification(expected_notification=expected_notification)
    ContractsPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_promo_notification(expected_notification=expected_notification)


@allure.id(829110)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("service", "status"), [(Service.TRAVEL, ContractsStatus.ACTIVE)],
)
@allure.title("[UI] [Уведомления] Проверка отображения нескольких промо уведомлений")
@flaky(max_runs=2)
def test_check_several_promo_notifications(
    get_user_with_contract,
    get_admin_client,
    page,
    lang,
    service,
    status,
):
    user, api_client = get_user_with_contract
    Notifications(api_client=api_client, fake_login=user).switch_read(notification_type=NotificationType.PROMO)
    expected_notifications = Notifications(api_client=get_admin_client).create_notifications(
        logins=[user], notification_type=NotificationType.PROMO, count=2
    )
    OnboardingPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_promo_notification(expected_notification=expected_notifications[1]) \
        .close_promo_notification() \
        .check_promo_notification(expected_notification=expected_notifications[0])
    ContractsPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_promo_notification(expected_notification=expected_notifications[0]) \
        .close_promo_notification() \
        .check_no_promo_notification()


@allure.id(829107)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("service", "status"), [(Service.TRAVEL, ContractsStatus.ACTIVE)],
)
@allure.title("[UI] [Уведомления] Проверка ссылки в промо уведомлении")
@flaky(max_runs=2)
def test_check_link_in_promo_notifications(
    get_user_with_contract,
    get_admin_client,
    page,
    lang,
    service,
    status,
):
    user, api_client = get_user_with_contract
    Notifications(api_client=api_client, fake_login=user).switch_read(notification_type=NotificationType.PROMO)
    expected_notification = Notifications(api_client=get_admin_client).create_notification(
        logins=[user], notification_type=NotificationType.PROMO, with_link=True
    )
    OnboardingPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_promo_notification(expected_notification=expected_notification) \
        .check_link_in_promo_notification(expected_notification=expected_notification)


@allure.id(829102)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("service", "status"), [(Service.TRAVEL, ContractsStatus.ACTIVE)],
)
@allure.title("[UI] [Уведомления] Проверка отображения уведомлений в колокольчике")
@flaky(max_runs=2)
def test_check_ring_notifications(
    get_user_with_contract,
    get_admin_client,
    page,
    lang,
    service,
    status,
):
    user, api_client = get_user_with_contract
    Notifications(api_client=api_client, fake_login=user).switch_read(notification_type=NotificationType.PROMO)
    Notifications(api_client=api_client, fake_login=user).switch_read(notification_type=NotificationType.RING)
    expected_notifications = Notifications(api_client=get_admin_client).create_notifications(
        logins=[user], notification_type=NotificationType.RING, count=2
    )
    OnboardingPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_ring_notification(expected_notifications=expected_notifications)


@allure.id(829103)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("service", "status"), [(Service.TRAVEL, ContractsStatus.ACTIVE)],
)
@allure.title("[UI] [Уведомления] Проверка ссылки в уведомлении в колокольчике")
@flaky(max_runs=2)
def test_check_link_in_ring_notifications(
    get_user_with_contract,
    get_admin_client,
    page,
    lang,
    service,
    status,
):
    user, api_client = get_user_with_contract
    Notifications(api_client=api_client, fake_login=user).switch_read(notification_type=NotificationType.PROMO)
    Notifications(api_client=api_client, fake_login=user).switch_read(notification_type=NotificationType.RING)
    expected_notification = Notifications(api_client=get_admin_client).create_notification(
        logins=[user], notification_type=NotificationType.RING, with_link=True
    )
    OnboardingPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_ring_notification(expected_notifications=[expected_notification])


@allure.id(829104)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("service", "status"), [(Service.TRAVEL, ContractsStatus.ACTIVE)],
)
@allure.title("[UI] [Уведомления] Проверка скрытия прочитанных уведомлений в колокольчике")
@flaky(max_runs=2)
def test_check_hide_read_ring_notifications(
    get_user_with_contract,
    get_admin_client,
    page,
    lang,
    service,
    status,
):
    user, api_client = get_user_with_contract
    Notifications(api_client=api_client, fake_login=user).switch_read(notification_type=NotificationType.RING)
    expected_notification = Notifications(api_client=get_admin_client).create_notification(
        logins=[user], notification_type=NotificationType.RING
    )
    OnboardingPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_hide_read_ring_notifications(expected_notification=expected_notification)


@allure.id(829106)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("service", "status"), [(Service.TRAVEL, ContractsStatus.ACTIVE)],
)
@allure.title("[UI] [Уведомления] Проверка отметки всех уведомлений как прочитанных в колокольчике")
@flaky(max_runs=2)
def test_check_mark_all_read_ring_notifications(
    get_user_with_contract,
    get_admin_client,
    page,
    lang,
    service,
    status,
):
    user, api_client = get_user_with_contract
    Notifications(api_client=api_client, fake_login=user).switch_read(notification_type=NotificationType.RING)
    expected_notifications = Notifications(api_client=get_admin_client).create_notifications(
        logins=[user], notification_type=NotificationType.RING, count=2
    )
    OnboardingPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_mark_all_read_ring_notifications(expected_notifications=expected_notifications)


@allure.id(829108)
@pytest.mark.parametrize("lang", ["ru", "en"])
@pytest.mark.parametrize(
    ("service", "status"), [(Service.TRAVEL, ContractsStatus.ACTIVE)],
)
@allure.title("[UI] [Уведомления] Проверка отображения уведомлений над шапкой")
@flaky(max_runs=2)
def test_check_top_notifications(
    get_user_with_contract,
    get_admin_client,
    page,
    lang,
    service,
    status,
):
    user, api_client = get_user_with_contract
    Notifications(api_client=api_client, fake_login=user).switch_read(notification_type=NotificationType.RING)
    expected_notification = Notifications(api_client=get_admin_client).create_notification(
        logins=[user], notification_type=NotificationType.TOP
    )
    OnboardingPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_top_notification(expected_notification=expected_notification)
    StatisticsPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_top_notification(expected_notification=expected_notification)
    ContractsPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_top_notification(expected_notification=expected_notification)


@allure.id(829109)
@pytest.mark.parametrize("lang", ["ru"])
@pytest.mark.parametrize(
    ("service", "status"), [(Service.TRAVEL, ContractsStatus.ACTIVE)],
)
@allure.title("[UI] [Уведомления] Проверка отображения нескольких уведомлений над шапкой")
@flaky(max_runs=2)
def test_check_several_top_notifications(
    get_user_with_contract,
    get_admin_client,
    page,
    lang,
    service,
    status,
):
    user, api_client = get_user_with_contract
    Notifications(api_client=api_client, fake_login=user).switch_read(notification_type=NotificationType.RING)
    expected_notifications = Notifications(api_client=get_admin_client).create_notifications(
        logins=[user], notification_type=NotificationType.TOP, count=2
    )
    OnboardingPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_top_notification(expected_notification=expected_notifications[1]) \
        .close_top_notification()
    StatisticsPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_top_notification(expected_notification=expected_notifications[0])


@allure.id(830294)
@pytest.mark.parametrize(
    ("lang", "notification"), [
        ("ru", NotificationsTestData.DESKTOP_VIEW),
        ("en", NotificationsTestData.DESKTOP_VIEW_EN),
    ]
)
@pytest.mark.parametrize("additional_params", [dict()])
@allure.title("[UI] [Уведомления] Проверка отображения пользовательских промо уведомлений")
@flaky(max_runs=2)
def test_check_user_promo_notifications(
    get_authorize_user_with_added_place,
    page,
    lang,
    notification,
    additional_params,
):
    OnboardingPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_promo_notification(expected_notification=notification)


@allure.id(830295)
@pytest.mark.parametrize(("lang", "notifications"), [
    ("ru", [NotificationsTestData.START_MODERATION, NotificationsTestData.FINISH_MODERATION]),
    ("en", [NotificationsTestData.START_MODERATION_EN, NotificationsTestData.FINISH_MODERATION_EN]),
])
@pytest.mark.parametrize(
    ("service", "status"), [(Service.TRAVEL, ContractsStatus.ACTIVE)],
)
@allure.title("[UI] [Уведомления] Проверка отображения пользовательских уведомлений в колокольчике")
@flaky(max_runs=2)
def test_check_user_ring_notifications(
    get_user_with_contract,
    page,
    lang,
    service,
    status,
    notifications,
):
    OnboardingPage(page=page, lang=lang) \
        .open_page(without_side_messages=False) \
        .check_ring_notification(expected_notifications=notifications)
